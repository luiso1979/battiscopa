// Legge i contenitori scritti da pipeline/packlib.py
export async function loadPack(url, get = fetch) {
  const r = await get(url); if (!r.ok) throw new Error('manca ' + url);
  const raw = new Uint8Array(await new Response(new Blob([await r.arrayBuffer()]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
  const n = new DataView(raw.buffer).getUint32(0, true), h = JSON.parse(new TextDecoder().decode(raw.subarray(4, 4 + n))), base = 4 + n;
  const get1 = name => {
    const e = h.b[name], a = raw.subarray(base + e.o, base + e.o + e.l); if (!e.e) { const T = { f4: Float32Array, f2: Uint16Array, u1: Uint8Array, i1: Int8Array, u2: Uint16Array, i2: Int16Array, u4: Uint32Array, i4: Int32Array }[e.t]; return new T(a.slice().buffer); }
    const nb = e.b >> 3, [A, B] = e.s, N = A * B, out = nb === 1 ? new Uint8Array(N) : nb === 2 ? new Uint16Array(N) : new Uint32Array(N);
    const val = i => { let v = a[i]; if (nb > 1) v |= a[N + i] << 8; if (nb > 2) v |= a[2 * N + i] << 16 | a[3 * N + i] << 24; return (v >>> 1) ^ -(v & 1); };
    if (e.e === 'd') for (let c = 0; c < B; c++) { let p = 0; for (let i = 0; i < A; i++) { p = (p + val(c * A + i)) | 0; out[i * B + c] = p; } }
    else for (let y = 0, i = 0; y < A; y++) for (let x = 0; x < B; x++, i++) { const p = y && x ? out[i - 1] + out[i - B] - out[i - B - 1] : x ? out[i - 1] : y ? out[i - B] : 0; out[i] = p + val(i); }
    return out;
  };
  return { meta: h.meta, get: get1, has: k => k in h.b };
}
export function rgb9e5(r, g, b) { const m = Math.max(r, g, b, 1e-12); let e = Math.max(-16, Math.floor(Math.log2(m))) + 16, d = 2 ** (e - 24); if (Math.floor(m / d + .5) === 512) { e++; d *= 2; } return (Math.min(511, Math.floor(r / d + .5)) | Math.min(511, Math.floor(g / d + .5)) << 9 | Math.min(511, Math.floor(b / d + .5)) << 18 | e << 27) >>> 0; }
