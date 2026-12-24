// Cose piccole che fanno credere al resto: pelo dei tappeti, pulviscolo nel sole, segni delle gomme, polvere, luce nell'aria.
import { device, TU, buffer, texture, shader, image, mipmaps, FULL } from './gpu.js';
import { FRAME } from './wgsl_common.js';
const HDR = 'rgba16float', BU = GPUBufferUsage;
const depth = (w, c = 'greater') => ({ format: 'depth32float', depthWriteEnabled: w, depthCompare: c });
// ---------------------------------------------------------------- tappeti a gusci
const FUR = FRAME + `
struct Rug{ box:vec4f, h:vec4f, m0:vec4f, m1:vec4f }; // rettangolo; base, altezza del pelo, passo dei fili, tipo; trasformazione verso la mappa della luce
@group(1) @binding(0) var<uniform> R:Rug; @group(1) @binding(1) var tP:texture_2d<f32>;
struct VO{ @builtin(position) c:vec4f, @location(0) w:vec3f, @location(1) @interpolate(flat) k:f32 };
@vertex fn vs(@builtin(vertex_index) v:u32,@builtin(instance_index) i:u32)->VO{ let q=array<vec2f,6>(vec2f(0,0),vec2f(1,0),vec2f(0,1),vec2f(0,1),vec2f(1,0),vec2f(1,1))[v]; var o:VO; o.k=1-f32(i)/f32(N_); let z=R.h.x+R.h.y*o.k; o.w=vec3f(mix(R.box.xy,R.box.zw,q),z); o.c=F.vp*vec4f(o.w,1); return o; }
struct FO2{ @location(0) c:vec4f, @location(1) v:vec2f };
const N_=NLAY;
fn sunRug(w:vec3f,rot:f32)->f32{ let q=F.sunM*vec4f(w,1); let uv=vec2f(q.x*.5+.5,.5-q.y*.5); if(any(uv<=vec2f(.001))||any(uv>=vec2f(.999))){ return 0.; } let k=.5/F.sunS.xy; let c=cos(rot*6.2831853); let s=sin(rot*6.2831853); var t=0.; for(var i=0;i<5;i++){ let o=PD[i*3]; t+=textureSampleCompareLevel(tSun,sCmp,uv+vec2f(o.x*c-o.y*s,o.x*s+o.y*c)*.011*k,q.z-.0009); } return t*.2*mix(.22,1.,textureSampleCompareLevel(tVeil,sCmp,uv,q.z-.0008)); }
@fragment fn fs(i:VO)->FO2{
  let w=i.w; let sz=R.box.zw-R.box.xy; let uv=(w.xy-R.box.xy)/sz; let ty=i32(R.h.w); if(ty==4&&length(uv-.5)>.4975){ discard; }
  let sp=R.h.z; let foot=length(fwidth(w.xy))*.7; let trk=textureSampleLevel(tTrk,sLin,trkUV(w),0); let press=trk.b; let lean=(vec2f(vn(w.xy*31),vn(w.xy*31+9.7))-.5)*.9+(vec2f(vn(w.xy*5.),vn(w.xy*5.+3.3))-.5)*.8; let k=i.k; let hh=k/(1-.62*press);
  if(k>0&&hh>1){ discard; }
  let p=w.xy-lean*R.h.y*k*k*(1+press*1.4); let c=floor(p/sp); let r=h22(c); let q=(p/sp-c-.5-(r-.5)*.55); let rad=mix(.62,.25,k*k)*(.8+.4*r.x); let d=length(q); let far=smoothstep(.55,1.3,foot/sp);
  let top=1-.30*r.y; if(k>0){ if(k/(1-.62*press)>top&&far<.98){ discard; } if(d>rad&&noise(i.c.xy)>far*.9){ discard; } if(far>.98&&k<.93){ discard; } }
  let pu=((c+.5)*sp-R.box.xy)/sz; var a=textureSampleLevel(tP,sLin,vec2f(pu.x,pu.y),clamp(log2(foot/sp*1.2),0.,6.)).rgb*(.80+.42*r.x);
  let lm=vec2f(dot(R.m0.xyz,vec3f(w.xy,1)),dot(R.m1.xyz,vec3f(w.xy,1))); var B=lightmap(lm); let n=normalize(vec3f(lean*1.1+q*.75*(1-far),1)); let sh=volume(w+vec3f(0,0,.03)); let dom=shDir(sh); B*=clamp(lum(shB(sh,n))/max(lum(shB(sh,vec3f(0,0,1))),1e-5),.5,1.6); let mv=moving(w,vec3f(0,0,1),dom);
  let occ=mix(.26,1.08,mix(pow(k,.8),.78,far)); let rot=noise(i.c.xy); var s=vec3f(0); if(F.sunD.w>0){ var v=sunRug(w+vec3f(0,0,.002),rot); if(v>0){ v*=sunMoving(w,rot); } s=F.sunE.rgb/PI*v*mix(max(dot(n,F.sunD.xyz),0.)*.6+.25,F.sunD.z,far)*mix(.45,1.1,mix(k,.8,far)); }
  let V=normalize(F.cam.xyz-w); let nv=max(dot(n,V),0.); a=mix(a,vec3f(.78,.76,.72),trk.g*.75); let T=nastro(vec3f(w.xy,R.h.x)); a=mix(a,T.rgb,T.a*.92); var col=a*(B*mv*occ+s)+a*(B*mv+s*.5)*pow(1-nv,3.)*.45*occ+headlights(w,n,V,a*occ,.9);
  let a0=F.vpn*vec4f(w,1); return FO2(vec4f(col,1),vec2f(0)); }
`;
// ---------------------------------------------------------------- pulviscolo e sbuffi
const DUST = FRAME + `
struct VO{ @builtin(position) c:vec4f, @location(0) u:vec2f, @location(1) k:vec3f };
fn rnd(i:f32)->vec4f{ return fract(sin(vec4f(i*12.9898,i*78.233,i*37.719,i*93.989))*43758.5453); }
@vertex fn vs(@builtin(vertex_index) v:u32,@builtin(instance_index) i:u32)->VO{ let r=rnd(f32(i)+1.7); let t=F.cam.w; let B=vec3f(3.2,3.2,1.5); var p=r.xyz*B+vec3f(sin(t*.11+r.w*40)*.10+t*.010*(r.x-.5),cos(t*.09+r.z*50)*.10,sin(t*.13+r.y*60)*.06+t*.004*(r.w-.4)); let c=F.cam.xyz; p=p-B*floor((p-c+B*.5)/B); let q=vec2f(f32(v&1u)*2-1,f32((v>>1u)&1u)*2-1); var o:VO; o.c=vec4f(2,2,2,1); if(p.z<F.foc.z-.2||p.z>F.foc.z+2.4){ return o; }
  let s=sunHard(p); let d=length(p-c); let vd=normalize(p-c); let ph=.35+2.6*pow(max(dot(vd,F.sunD.xyz),0.),6.); let B0=lum(shB(volume(p),-vd)); let tw=.6+.4*sin(t*(1.+3.*r.y)+r.x*90); let L=(F.sunE.rgb*s*ph*tw*.55+B0*.10); if(L.x+L.y<.02||d<.05){ return o; }
  let e=F.vp*vec4f(p,1); let px=max((.00022+.00042*r.w*r.w)*F.par.z/e.w,.62); let coc=clamp(F.camp.x*abs(e.w-F.camp.y)/e.w,0.,9.)*F.res.y/1080.; let sz=px+coc; o.c=e+vec4f(q*sz*2*F.res.zw*e.w,0,0); o.u=q; o.k=L*sq(px/sz)*sat((3.1-d*2.)/1.)*min(px*px*.9,1.)*1.4; return o; }
@fragment fn fs(i:VO)->@location(0) vec4f{ let r=length(i.u); return vec4f(i.k*(1-smoothstep(.55,1.,r)),0); }
`;
const PUFF = FRAME + `
struct P{ p:vec4f, c:vec4f }; // posizione+raggio; colore+opacita
@group(1) @binding(0) var<storage,read> Q:array<P>;
struct VO{ @builtin(position) c:vec4f, @location(0) u:vec2f, @location(1) @interpolate(flat) k:vec4f, @location(2) @interpolate(flat) s:f32 };
@vertex fn vs(@builtin(vertex_index) v:u32,@builtin(instance_index) i:u32)->VO{ let a=Q[i]; let q=vec2f(f32(v&1u)*2-1,f32((v>>1u)&1u)*2-1); let e=F.vp*vec4f(a.p.xyz,1); var o:VO; let r=max(a.p.w*F.par.z/e.w,.7); o.c=e+vec4f(q*r*2*F.res.zw*e.w,0,0); o.u=q; let B=shB(volume(a.p.xyz),vec3f(0,0,1)); let s=sunHard(a.p.xyz+F.sunD.xyz*.01); o.k=vec4f(a.c.rgb*(B+F.sunE.rgb/PI*s*.6),a.c.a); o.s=f32(i); return o; }
@fragment fn fs(i:VO)->@location(0) vec4f{ let r=length(i.u); var a=i.k.a; if(a>1.){ a=1-smoothstep(.75,1.,r); } else { a*=pow(max(1-r*r,0.),1.6)*(.55+.9*fbm(i.u*1.7+i.s*3.7)); } return vec4f(i.k.rgb*a,a); }
`;
// ---------------------------------------------------------------- neve che cade: solo all'aperto, si accende nei fari
const NEVE = FRAME + `
struct VO{ @builtin(position) c:vec4f, @location(0) u:vec2f, @location(1) @interpolate(flat) k:vec3f, @location(2) @interpolate(flat) v:vec2f };
fn rnd(i:f32)->vec4f{ return fract(sin(vec4f(i*12.9898,i*78.233,i*37.719,i*93.989))*43758.5453); }
fn dove(r:vec4f,B:vec3f,t:f32)->vec3f{ return r.xyz*B+vec3f(sin(t*.7+r.w*40.)*.10+t*.16,cos(t*.6+r.z*50.)*.10+t*.05,-t*(.50+.45*r.w)); }
@vertex fn vs(@builtin(vertex_index) v:u32,@builtin(instance_index) i:u32)->VO{ let r=rnd(f32(i)+2.3); let B=select(vec3f(5.,5.,3.2),vec3f(15.,15.,7.),i%5u>2u); let c=F.cam.xyz; let a=dove(r,B,F.cam.w); let g=B*floor((a-c+B*.5)/B); let p=a-g; let q=vec2f(f32(v&1u)*2-1,f32((v>>1u)&1u)*2-1); var o:VO; o.c=vec4f(2,2,2,1); if((p.x>F.m3.x&&p.x<F.m3.z&&p.y>F.m3.y&&p.y<F.m3.w)||p.z<F.m1.x){ return o; }
  let e=F.vp*vec4f(p,1); if(e.w<.09){ return o; } let px=(.0011+.0017*r.w*r.w)*F.par.z/e.w; let s=max(px,.72); o.c=e+vec4f(q*s*2*F.res.zw*e.w,0,0); o.u=q; let vd=normalize(p-c); var L=shB(volume(p),-vd)+F.sunE.rgb*F.sunD.w*.30*sunHard(p);
  for(var j=0;j<i32(F.camp.w);j++){ let H=lamps[j]; let d=H.p.xyz-p; let r2=dot(d,d); let l=d/sqrt(r2); L+=H.c.rgb*smoothstep(H.d.w,mix(H.d.w,1.,.55),-dot(l,H.d.xyz))*sq(sat(1-r2/(H.p.w*H.p.w)))/(r2+.03)*.5; }
  o.k=L*1.7*min(1.,sq(px/s)*1.3); let w=F.vpn*vec4f(p,1); let b=F.vpp*vec4f(dove(r,B,F.cam.w-F.fog.y)-g,1); o.v=(w.xy/w.w-b.xy/b.w)*vec2f(.5,-.5); return o; }
struct FO2{ @location(0) c:vec4f, @location(1) v:vec2f };
@fragment fn fs(i:VO)->FO2{ if(dot(i.u,i.u)>1){ discard; } return FO2(vec4f(i.k,0),i.v); }
`;
// ---------------------------------------------------------------- fiamme: candele e fuoco
const FIAMMA = FRAME + `
struct Q{ p:vec4f, k:vec4f }; // base e altezza; tipo (0 candela, 1 fuoco), seme
@group(1) @binding(0) var<storage,read> L:array<Q>;
struct VO{ @builtin(position) c:vec4f, @location(0) u:vec2f, @location(1) @interpolate(flat) k:vec4f };
@vertex fn vs(@builtin(vertex_index) v:u32,@builtin(instance_index) i:u32)->VO{ let a=L[i]; let q=vec2f(f32(v&1u)*2-1,f32((v>>1u)&1u)*1.3-.15); let d=F.cam.xyz-a.p.xyz; let r=normalize(vec3f(-d.y,d.x,1e-4)); var o:VO; o.c=F.vp*vec4f(a.p.xyz+r*(q.x*a.p.w*select(.55,.60,a.k.x>.5))+vec3f(0,0,q.y*a.p.w)+normalize(d)*a.p.w*.15,1); o.u=q; o.k=a.k; return o; }
@fragment fn fs(i:VO)->@location(0) vec4f{ let t=F.cam.w; let s=i.k.y*17.31; let v=i.u.y; let x=i.u.x; var c=vec3f(0);
  if(i.k.x<.5){ let y=v/(.92+.07*sin(t*11.3+s)+.05*sin(t*23.1+s*2)); let w=x-(sin(t*3.1+s)+.5*sin(t*7.7+s*1.7))*.07*y*y; let r=.72*sqrt(max(y,0.))*pow(max(1-y,0.),.8)*.42; let d=abs(w)/max(r*2.,1e-3); let b=smoothstep(1.,.55,d)*step(0.,y)*step(y,1.); c=mix(vec3f(9,3.1,.45),vec3f(24,16,7),smoothstep(.85,.15,d)*smoothstep(.05,.35,y))*b*mix(vec3f(.12,.22,.9),vec3f(1),smoothstep(.02,.26,y)); c+=vec3f(1.,.48,.14)*exp(-(w*w*3.2+sq(v-.42)*3.6)*2.4)*.55*(1-smoothstep(.8,1.,abs(x))); }
  else { let n=fbm(vec2f(x*1.7+s,v*1.6-t*1.5+s)); let m=fbm(vec2f(x*4.3-s,v*3.4-t*2.7)); let e=1.02-v*1.02-abs(x)*(.72+.95*v)+(n-.47)*1.5+(m-.47)*.55; let b=clamp(e*1.6,0.,1.)*smoothstep(-.12,.08,v)*(1-smoothstep(.95,1.12,v)); c=mix(vec3f(3.6,.42,.03),vec3f(12.5,4.6,.75),b)*b*b+vec3f(7,5,2.4)*pow(b,7.); c+=vec3f(1.,.36,.08)*exp(-(x*x*2.4+sq(v-.30)*2.6)*1.6)*.35*(1-smoothstep(.75,1.,abs(x)))*(1-smoothstep(.9,1.14,v)); c*=F.fog.z; }
  return vec4f(c*F.m2.y,0); }
`;
// ---------------------------------------------------------------- raggi di sole nell'aria
const SHAFT = FRAME + `
struct FO{@builtin(position) p:vec4f,@location(0) u:vec2f}
@group(1) @binding(0) var tZ:texture_depth_2d;
@vertex fn vs(@builtin(vertex_index) i:u32)->FO{ let q=vec2f(f32((i<<1u)&2u),f32(i&2u)); return FO(vec4f(q*2-1,1,1),vec2f(q.x,1-q.y)); }
@fragment fn fs(i:FO)->@location(0) vec4f{ let z=textureLoad(tZ,vec2i(i.p.xy),0); let n=vec2f(i.u.x*2-1,1-i.u.y*2); let a=F.ivp*vec4f(n,max(z,.0016),1); let e=a.xyz/a.w; let d=e-F.cam.xyz; let L=min(length(d),7.); let v=normalize(d); let j=noise(i.p.xy); var s=0.; const K=12; for(var k=0;k<K;k++){ let t=(f32(k)+j)/f32(K); let p=F.cam.xyz+v*L*t*t; s+=sunHard(p)*(2*t)*step(F.m4.x,p.x)*step(F.m4.y,p.y)*step(p.x,F.m4.z)*step(p.y,F.m4.w); } let g=.55; let c=dot(v,F.sunD.xyz); let ph=(1-g*g)/pow(1+g*g-2*g*c,1.5)*.0796; return vec4f(F.sunE.rgb*s/f32(K)*L*ph*F.fog.x,0); }
`;
// ---------------------------------------------------------------- segni sul pavimento: r gomma, g latte, b pelo schiacciato
const MARK = `
struct M{ @location(0) p:vec2f, @location(1) k:vec4f, @location(2) u:f32 };
struct VO{ @builtin(position) c:vec4f, @location(0) k:vec4f, @location(1) u:f32 };
@vertex fn vs(m:M)->VO{ return VO(vec4f(m.p,0,1),m.k,m.u); }
@fragment fn fs(i:VO)->@location(0) vec4f{ return i.k*(1-smoothstep(.6,1.,abs(i.u))); }
@vertex fn vsF(@builtin(vertex_index) i:u32)->@builtin(position) vec4f{ return vec4f(vec2f(f32((i<<1u)&2u),f32(i&2u))*2-1,0,1); }
@fragment fn fsF()->@location(0) vec4f{ return vec4f(.004,.012,.05,.004); }
`;
export class Effects {
  async load(R) {
    this.R = R; this.NL = 15; const S = GPUShaderStage, bgR = this.bgR = device.createBindGroupLayout({ entries: [{ binding: 0, visibility: S.VERTEX | S.FRAGMENT, buffer: {} }, { binding: 1, visibility: S.FRAGMENT, texture: {} }] }); this.rugs = [];
    const mf = shader(FUR.replace('NLAY', this.NL + '.'), 'pelo'); this.pFur = device.createRenderPipeline({ label: 'pelo', layout: device.createPipelineLayout({ bindGroupLayouts: [R.bgl0, bgR] }), vertex: { module: mf, entryPoint: 'vs' }, fragment: { module: mf, entryPoint: 'fs', targets: [{ format: HDR }, { format: 'rg16float' }] }, primitive: { topology: 'triangle-list' }, depthStencil: depth(true) });
    const add = { color: { srcFactor: 'one', dstFactor: 'one' }, alpha: { srcFactor: 'zero', dstFactor: 'one' } }, over = { color: { srcFactor: 'one', dstFactor: 'one-minus-src-alpha' }, alpha: { srcFactor: 'zero', dstFactor: 'one' } }, md = shader(DUST, 'pulviscolo'); this.pDust = device.createRenderPipeline({ layout: R.pl0, vertex: { module: md, entryPoint: 'vs' }, fragment: { module: md, entryPoint: 'fs', targets: [{ format: HDR, blend: add }] }, primitive: { topology: 'triangle-strip' }, depthStencil: depth(false) });
    const bq = device.createBindGroupLayout({ entries: [{ binding: 0, visibility: S.VERTEX, buffer: { type: 'read-only-storage' } }] }), mp = shader(PUFF, 'sbuffi'); this.pPuff = device.createRenderPipeline({ layout: device.createPipelineLayout({ bindGroupLayouts: [R.bgl0, bq] }), vertex: { module: mp, entryPoint: 'vs' }, fragment: { module: mp, entryPoint: 'fs', targets: [{ format: HDR, blend: over }] }, primitive: { topology: 'triangle-strip' }, depthStencil: depth(false) }); this.NP = 260; this.pb = device.createBuffer({ size: this.NP * 32, usage: BU.STORAGE | BU.COPY_DST }); this.gP = device.createBindGroup({ layout: bq, entries: [{ binding: 0, resource: { buffer: this.pb } }] }); this.ps = [];
    this.bF = bq; { const m = shader(FIAMMA, 'fiamme'); this.pFi = device.createRenderPipeline({ layout: device.createPipelineLayout({ bindGroupLayouts: [R.bgl0, bq] }), vertex: { module: m, entryPoint: 'vs' }, fragment: { module: m, entryPoint: 'fs', targets: [{ format: HDR, blend: add }] }, primitive: { topology: 'triangle-strip' }, depthStencil: depth(false) }); }
    { const m = shader(NEVE, 'neve'); this.pNeve = device.createRenderPipeline({ layout: R.pl0, vertex: { module: m, entryPoint: 'vs' }, fragment: { module: m, entryPoint: 'fs', targets: [{ format: HDR }, { format: 'rg16float' }] }, primitive: { topology: 'triangle-strip' }, depthStencil: depth(true) }); }
    const bz = this.bz = device.createBindGroupLayout({ entries: [{ binding: 0, visibility: S.FRAGMENT, texture: { sampleType: 'depth' } }] }), ms = shader(SHAFT, 'raggi'); this.pShaft = device.createRenderPipeline({ layout: device.createPipelineLayout({ bindGroupLayouts: [R.bgl0, bz] }), vertex: { module: ms, entryPoint: 'vs' }, fragment: { module: ms, entryPoint: 'fs', targets: [{ format: HDR, blend: add }] }, primitive: { topology: 'triangle-list' }, depthStencil: depth(false, 'always') });
    const mk = shader(MARK, 'segni'), sat = { color: { srcFactor: 'one', dstFactor: 'one', operation: 'max' }, alpha: { srcFactor: 'one', dstFactor: 'one', operation: 'max' } }, sub = { color: { srcFactor: 'one', dstFactor: 'one', operation: 'reverse-subtract' }, alpha: { srcFactor: 'one', dstFactor: 'one', operation: 'reverse-subtract' } }; this.pMark = device.createRenderPipeline({ layout: 'auto', vertex: { module: mk, entryPoint: 'vs', buffers: [{ arrayStride: 28, attributes: [{ shaderLocation: 0, offset: 0, format: 'float32x2' }, { shaderLocation: 1, offset: 8, format: 'float32x4' }, { shaderLocation: 2, offset: 24, format: 'float32' }] }] }, fragment: { module: mk, entryPoint: 'fs', targets: [{ format: 'rgba8unorm', blend: sat }] }, primitive: { topology: 'triangle-list' } }); this.pFade = device.createRenderPipeline({ layout: 'auto', vertex: { module: mk, entryPoint: 'vsF' }, fragment: { module: mk, entryPoint: 'fsF', targets: [{ format: 'rgba8unorm', blend: sub }] }, primitive: { topology: 'triangle-list' } }); this.NM = 1200; this.mb = device.createBuffer({ size: this.NM * 28, usage: BU.VERTEX | BU.COPY_DST }); this.md = new Float32Array(this.NM * 7); this.mn = 0; this.fadeT = 0; this.wipe = true; this.dust = 900; return this;
  }
  // tappeti e foglio dei segni di una casa. M.tappeti: quota della base, altezza del pelo, passo dei fili
  async mappa(M, get = fetch) {
    const { R } = this; for (const g of this.rugs) { g.u.destroy(); g.t.destroy(); } this.rugs = await Promise.all(R.J.rugs.map(async g => { const [z, h, s, foto = `tappeto_${g.k}.jpg`, tondo = g.k === 4] = M.tappeti[g.k], t = await image('assets/tex/' + foto, true, 'c', get), u = buffer(new Float32Array([g.lo[0], g.lo[1], g.hi[0], g.hi[1], z, h, s, tondo ? 4 : 1, ...g.m[0], 0, ...g.m[1], 0]), BU.UNIFORM); return { u, t, g: device.createBindGroup({ layout: this.bgR, entries: [{ binding: 0, resource: { buffer: u } }, { binding: 1, resource: t.createView() }] }), lo: g.lo, hi: g.hi, z }; }));
    this.fb?.destroy(); this.fb = null; const L = this.fi = M.fiamme ?? []; if (L.length) { const d = new Float32Array(L.length * 8); L.forEach(([x, y, z, s, k], i) => d.set([x, y, z, s * (k ? .36 : .046), k, i * .37 % 5, 0, 0], i * 8)); this.fb = buffer(d, BU.STORAGE, 'fiamme'); this.gF = device.createBindGroup({ layout: this.bF, entries: [{ binding: 0, resource: { buffer: this.fb } }] }); }
    this.tv = R.tTrk.createView(); this.D = M.dim; this.soglia = M.piani[1]; this.due = R.nbande > 1; this.wipe = true; this.ps = []; this.mn = 0; this.neve = M.neve ?? 0; this.raggi = M.raggi !== 0;
  }
  // striscia da a a b larga w; k: gomma, latte, pelo
  mark(a, b, w, k) { if (this.mn + 6 > this.NM) return; const D = this.D, su = this.due && a[2] > this.soglia ? 0 : 1; const dx = b[0] - a[0], dy = b[1] - a[1], l = Math.hypot(dx, dy); if (l < 1e-4 || l > .25) return; const e = .0025 / l, nx = -dy / l * w / 2, ny = dx / l * w / 2, A = [a[0] - dx * e, a[1] - dy * e], B = [b[0] + dx * e, b[1] + dy * e], v = [[A[0] + nx, A[1] + ny, 1], [A[0] - nx, A[1] - ny, -1], [B[0] + nx, B[1] + ny, 1], [B[0] + nx, B[1] + ny, 1], [A[0] - nx, A[1] - ny, -1], [B[0] - nx, B[1] - ny, -1]]; for (const q of v) { let y = (q[1] - D[1]) / D[3] * 2 - 1; if (this.due) y = y * .5 + (su ? .5 : -.5); this.md.set([(q[0] - D[0]) / D[2] * 2 - 1, y, k[0], k[1], k[2], k[3] ?? 0, q[2]], this.mn * 7); this.mn++; } }
  puff(p, v, r, life, c, a, grow = 1.5, g = 0, z = 0) { if (this.ps.length >= this.NP) this.ps.shift(); this.ps.push({ p: [...p], v: [...v], r, life, t: 0, c, a, grow, g, z }); }
  // una volta per fotogramma, qualunque sia il numero di viste
  tick(dt) {
    for (const q of this.ps) { q.t += dt; q.v[2] -= q.g * dt; const k = q.g ? 1 : Math.exp(-dt * 3.2); for (let i = 0; i < 3; i++) { q.v[i] *= k; q.p[i] += q.v[i] * dt; } if (q.g && q.p[2] < (q.z ?? 0) + .002) { q.t = 9; } } this.ps = this.ps.filter(q => q.t < q.life); const d = new Float32Array(Math.max(1, this.ps.length) * 8); this.ps.forEach((q, i) => { const u = q.t / q.life, a = q.a > 1 ? 2 : q.a * Math.min(1, u * 8) * (1 - u) ** 1.4; d.set([...q.p, q.r * (1 + q.grow * u), ...q.c, a], i * 8); }); if (this.ps.length) device.queue.writeBuffer(this.pb, 0, d); if (this.mn) device.queue.writeBuffer(this.mb, 0, this.md, 0, this.mn * 7); this.fadeT += dt;
  }
  prepare(R) { this.gz ??= new WeakMap(); let g = this.gz.get(R.tZ); if (!g) this.gz.set(R.tZ, g = device.createBindGroup({ layout: this.bz, entries: [{ binding: 0, resource: R.tZ.createView() }] })); this.gZ = g; }
  shadow(R, e) { if (!this.mn && this.fadeT < .25 && !this.wipe) return; const r = e.beginRenderPass({ label: 'segni', colorAttachments: [{ view: this.tv, loadOp: this.wipe ? 'clear' : 'load', clearValue: [0, 0, 0, 0], storeOp: 'store' }] }); this.wipe = false; if (this.fadeT >= .25) { this.fadeT = 0; r.setPipeline(this.pFade); r.draw(3); } if (this.mn) { r.setPipeline(this.pMark); r.setVertexBuffer(0, this.mb); r.draw(this.mn); } r.end(); this.mn = 0; }
  draw(R, r) { const p = R.eye; r.setPipeline(this.pFur); for (const g of this.rugs) { const dx = Math.max(g.lo[0] - p[0], 0, p[0] - g.hi[0]), dy = Math.max(g.lo[1] - p[1], 0, p[1] - g.hi[1]), d = Math.hypot(dx, dy, p[2] - g.z); if (d > 7) continue; r.setBindGroup(1, g.g); const n = d < 2.6 ? this.NL + 1 : 2; r.draw(6, n > 2 ? n : 1); } if (this.neve) { r.setPipeline(this.pNeve); r.draw(4, Math.round(this.dust * 3.2 * this.neve)); } }
  mirror(R, r) { this.fuochi(r); }
  fuochi(r) { if (!this.fb || !(this.R.luceB > .01)) return; r.setPipeline(this.pFi); r.setBindGroup(1, this.gF); r.draw(4, this.fi.length); }
  blend(R, r, g0) { this.fuochi(r); if (R.sunOn && this.raggi && R.opt.shafts !== false) { r.setPipeline(this.pShaft); r.setBindGroup(1, this.gZ); r.draw(3); } if (this.ps.length) { r.setPipeline(this.pPuff); r.setBindGroup(1, this.gP); r.draw(4, this.ps.length); } if (this.dust) { r.setPipeline(this.pDust); r.draw(4, this.dust); } }
}
