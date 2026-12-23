// Il mondo solido: distanza dagli oggetti fermi, pavimento con tappeti, rampa e tavolino.
import { RAMP, TABLE, RUGS } from './track.js';
export class World {
  constructor(d, m) { this.d = d; [this.nx, this.ny, this.nz] = m.n; this.o = m.o; this.s = m.s; this.g = new Float64Array(4); this.puddles = []; }
  static from(pack) { const q = pack.get('d'), [nx, ny, nz] = pack.meta.n, d = new Int8Array(q.length); for (let i = 0; i < q.length; i += nx) { let p = 0; for (let x = 0; x < nx; x++) { p = (p + q[i + x] - 128) << 24 >> 24; d[i + x] = p; } } return new World(d, pack.meta); }
  // distanza (m) e gradiente in g[1..3]
  sdf(x, y, z) {
    const s = this.s, nx = this.nx, ny = this.ny, nz = this.nz, g = this.g; let u = (x - this.o[0]) / s, v = (y - this.o[1]) / s, w = (z - this.o[2]) / s; if (u < 0) u = 0; else if (u > nx - 1.001) u = nx - 1.001; if (v < 0) v = 0; else if (v > ny - 1.001) v = ny - 1.001; if (w < 0) w = 0; else if (w > nz - 1.001) w = nz - 1.001;
    const i = u | 0, j = v | 0, k = w | 0, a = u - i, b = v - j, c = w - k, D = this.d, p = (k * ny + j) * nx + i, q = nx * ny; const d0 = D[p], d1 = D[p + 1], d2 = D[p + nx], d3 = D[p + nx + 1], d4 = D[p + q], d5 = D[p + q + 1], d6 = D[p + q + nx], d7 = D[p + q + nx + 1];
    const e0 = d0 + (d1 - d0) * a, e1 = d2 + (d3 - d2) * a, e2 = d4 + (d5 - d4) * a, e3 = d6 + (d7 - d6) * a, f0 = e0 + (e1 - e0) * b, f1 = e2 + (e3 - e2) * b; let gx = ((d1 - d0) * (1 - b) + (d3 - d2) * b) * (1 - c) + ((d5 - d4) * (1 - b) + (d7 - d6) * b) * c, gy = (e1 - e0) * (1 - c) + (e3 - e2) * c, gz = f1 - f0; const l = Math.sqrt(gx * gx + gy * gy + gz * gz) || 1; g[1] = gx / l; g[2] = gy / l; g[3] = gz / l; return g[0] = (f0 + (f1 - f0) * c) * .001;
  }
  rug(x, y) { for (const r of RUGS) { if (r.r) { const q = r.r - Math.hypot(x - r.cx, y - r.cy); if (q > 0) return [Math.min(1, q / .012) * r.h, r.k]; } else { const q = Math.min(x - r.x0, r.x1 - x, y - r.y0, r.y1 - y); if (q > 0) return [Math.min(1, q / .012) * r.h, r.k]; } } return null; }
  // superficie percorribile sotto un punto: quota, normale, tipo (0 legno, 1 marmette, 2 tappeto, 3 compensato, 4 tavolino)
  ground(x, y, z, out) {
    out.z = 0; out.nx = 0; out.ny = 0; out.nz = 1; out.k = x > 6.96 && y > 5.26 ? 1 : 0; const r = this.rug(x, y); if (r) { out.z = r[0]; out.k = 2; }
    if (x > RAMP.x0 && x < RAMP.x1 + .02 && y > RAMP.y0 && y < RAMP.y1) { const t = RAMP.z1 / (RAMP.x1 - RAMP.x0), h = Math.min((x - RAMP.x0) * t, RAMP.z1); if (z > h - .035 && h > out.z) { const l = Math.hypot(t, 1); out.z = h; out.nx = -t / l; out.nz = 1 / l; out.k = 3; } }
    if (x > TABLE.x0 && x < TABLE.x1 && y > TABLE.y0 && y < TABLE.y1 && z > TABLE.z - .035 && TABLE.z > out.z) { out.z = TABLE.z; out.nx = out.ny = 0; out.nz = 1; out.k = 4; }
    return out;
  }
  // presa del terreno: 1 = gomma su parquet
  grip(x, y, k, z) { let m = [1, .90, .92, 1.02, .95][k]; if (z < .03) for (const p of this.puddles) { const d = Math.hypot(x - p.x, y - p.y); if (d < p.r) m *= p.g; } return m; }
}
