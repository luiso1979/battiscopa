// Poche funzioni attorno a WebGPU: dispositivo, buffer, immagini, catene di dimezzamenti.
export let device, features = {};
export async function initGPU() {
  if (!navigator.gpu) throw new Error('webgpu');
  const ad = await navigator.gpu.requestAdapter({ powerPreference: 'high-performance' });
  if (!ad) throw new Error('webgpu');
  const want = ['float32-filterable', 'timestamp-query', 'rg11b10ufloat-renderable', 'texture-compression-bc'].filter(f => ad.features.has(f)), L = ad.limits;
  device = await ad.requestDevice({ requiredFeatures: want, requiredLimits: { maxTextureDimension2D: Math.min(8192, L.maxTextureDimension2D), maxStorageBufferBindingSize: Math.min(L.maxStorageBufferBindingSize, 256 << 20), maxBufferSize: Math.min(L.maxBufferSize, 512 << 20), maxColorAttachmentBytesPerSample: Math.min(64, L.maxColorAttachmentBytesPerSample) } });
  for (const f of want) features[f] = true;
  const i = ad.info || {}; features.name = [i.vendor, i.architecture, i.description].filter(Boolean).join(' ');
  device.addEventListener('uncapturederror', e => { console.error('GPU: ' + e.error.message); (window.__gpuErrors ||= []).push(e.error.message); });
  return device;
}
export const TU = { copy: 1, cdst: 2, tex: 4, sto: 8, rt: 16 };
export function buffer(data, usage, label) { const n = typeof data === 'number' ? data : data.byteLength, b = device.createBuffer({ size: (n + 3) & ~3, usage: usage | GPUBufferUsage.COPY_DST, label }); if (typeof data !== 'number') device.queue.writeBuffer(b, 0, data.buffer ?? data, data.byteOffset ?? 0, data.byteLength); return b; }
export function texture(w, h, format, usage, o = {}) { return device.createTexture({ size: [w, h, o.layers ?? 1], format, usage, mipLevelCount: o.mips ?? 1, dimension: o.dim ?? '2d', label: o.label }); }
const mods = new Map();
export function shader(code, label) { let m = mods.get(code); if (!m) { m = device.createShaderModule({ code, label }); mods.set(code, m); if (window.__checkShaders) m.getCompilationInfo().then(i => i.messages.forEach(x => { if (x.type !== 'info') { const l = code.split('\n')[x.lineNum - 1] || ''; console[x.type === 'error' ? 'error' : 'log'](`WGSL ${label} ${x.type} r${x.lineNum}:${x.linePos} ${x.message}\n   ${l.trim().slice(Math.max(0, x.linePos - 90), x.linePos + 90)}`); } })); } return m; }
export const FULL = `struct FO{@builtin(position) p:vec4f,@location(0) u:vec2f}
@vertex fn vsFull(@builtin(vertex_index) i:u32)->FO{ let q=vec2f(f32((i<<1u)&2u),f32(i&2u)); return FO(vec4f(q*2-1,0,1),vec2f(q.x,1-q.y)); }
`;
export function fullPass(code, targets, layout = 'auto', label = 'schermo', entry = 'fs') { const m = shader(FULL + code, label); return device.createRenderPipeline({ label, layout, vertex: { module: m, entryPoint: 'vsFull' }, fragment: { module: m, entryPoint: entry, targets: targets.map(f => typeof f === 'string' ? { format: f } : f) }, primitive: { topology: 'triangle-list' } }); }
export function group(pipe, idx, entries) { return device.createBindGroup({ layout: pipe.getBindGroupLayout ? pipe.getBindGroupLayout(idx) : pipe, entries: entries.map((e, i) => e === null ? null : ({ binding: i, resource: e instanceof GPUBuffer ? { buffer: e } : e })).filter(Boolean) }); }
// ---- dimezzamenti: media 2x2 in luce lineare; per le normali si tiene la lunghezza persa come ruvidita
const mipPipes = {}; let mipSamp;
export function mipmaps(tex, enc0, kind = 'c', only = -1) {
  const f = tex.format, key = f + kind; mipSamp ||= device.createSampler({ minFilter: 'linear', magFilter: 'linear' });
  mipPipes[key] ||= fullPass(`@group(0) @binding(0) var t:texture_2d<f32>; @group(0) @binding(1) var s:sampler; @fragment fn fs(i:FO)->@location(0) vec4f{ ${kind === 'n' ? `
   let e=.5/vec2f(textureDimensions(t)); var n=vec3f(0); var r=0.; var m=0.; for(var k=0;k<4;k++){ let q=textureSampleLevel(t,s,i.u+e*vec2f(f32(k&1)*2-1,f32(k>>1)*2-1),0); let xy=q.xy*2-1; n+=vec3f(xy,sqrt(max(0.,1-dot(xy,xy)))); let b=select(q.z/.46,(q.z-.54)/.46,q.z>.5); r+=b*b*b*b; m+=select(0.,1.,q.z>.5); }
   n/=4; let l=clamp(length(n),.2,1.); n/=l; let v=min((1-l)/l,.18); let a=clamp(pow(clamp(r/4+v*.5,0.,1.),.25),0.,1.); return vec4f(n.xy*.5+.5,select(.46*a,.54+.46*a,m>2.),1);` : 'return textureSampleLevel(t,s,i.u,0);'} }`, [f], 'auto', 'mip');
  const enc = enc0 ?? device.createCommandEncoder(), layers = tex.depthOrArrayLayers, p = mipPipes[key];
  for (let l = 0; l < layers; l++) if (only < 0 || only === l) for (let m = 1; m < tex.mipLevelCount; m++) {
    const g = device.createBindGroup({ layout: p.getBindGroupLayout(0), entries: [{ binding: 0, resource: tex.createView({ dimension: '2d', baseMipLevel: m - 1, mipLevelCount: 1, baseArrayLayer: l, arrayLayerCount: 1 }) }, { binding: 1, resource: mipSamp }] });
    const r = enc.beginRenderPass({ label: 'mip', colorAttachments: [{ view: tex.createView({ dimension: '2d', baseMipLevel: m, mipLevelCount: 1, baseArrayLayer: l, arrayLayerCount: 1 }), loadOp: 'clear', storeOp: 'store' }] }); r.setPipeline(p); r.setBindGroup(0, g); r.draw(3); r.end();
  }
  if (!enc0) device.queue.submit([enc.finish()]);
}
// la stessa catena in una passata di calcolo sola (rgba16float): sulle schede a tessere ogni passata di disegno in piu costa
let mipC; const mipG = new WeakMap();
export const compute = (code, label, constants) => device.createComputePipeline({ label, layout: 'auto', compute: { module: shader(code, label), entryPoint: 'cs', constants } });
export function halve(tex, enc, layer = 0) {
  mipC ||= compute(`@group(0) @binding(0) var t:texture_2d<f32>; @group(0) @binding(1) var s:sampler; @group(0) @binding(2) var o:texture_storage_2d<rgba16float,write>; @compute @workgroup_size(8,8) fn cs(@builtin(global_invocation_id) g:vec3u){ let d=textureDimensions(o); if(any(g.xy>=d)){ return; } textureStore(o,g.xy,textureSampleLevel(t,s,(vec2f(g.xy)+.5)/vec2f(d),0)); }`, 'mip');
  mipSamp ||= device.createSampler({ minFilter: 'linear', magFilter: 'linear' }); let G = mipG.get(tex); if (!G) mipG.set(tex, G = {}); const c = enc.beginComputePass({ label: 'mip' }), v = m => tex.createView({ dimension: '2d', baseMipLevel: m, mipLevelCount: 1, baseArrayLayer: layer, arrayLayerCount: 1 }); c.setPipeline(mipC);
  for (let m = 1; m < tex.mipLevelCount; m++) { c.setBindGroup(0, G[layer * 16 + m] ??= group(mipC, 0, [v(m - 1), mipSamp, v(m)])); c.dispatchWorkgroups(Math.ceil(Math.max(1, tex.width >> m) / 8), Math.ceil(Math.max(1, tex.height >> m) / 8)); } c.end();
}
export const opts = { half: false }; // telefoni: foto dei materiali a meta lato, un quarto della memoria
export async function image(url, srgb, kind, get = fetch) {
  const b = await (await get(url)).blob(); let bm = await createImageBitmap(b, { colorSpaceConversion: 'none', premultiplyAlpha: 'none', imageOrientation: 'flipY' }); if (opts.half && bm.width > 256) { const q = await createImageBitmap(bm, { resizeWidth: bm.width >> 1, resizeHeight: bm.height >> 1, resizeQuality: 'medium' }); bm.close(); bm = q; } const n = Math.floor(Math.log2(Math.max(bm.width, bm.height))) + 1;
  const t = texture(bm.width, bm.height, srgb ? 'rgba8unorm-srgb' : 'rgba8unorm', TU.tex | TU.cdst | TU.rt, { mips: n, label: url });
  device.queue.copyExternalImageToTexture({ source: bm }, { texture: t }, [bm.width, bm.height]); bm.close(); mipmaps(t, null, kind); return t;
}
