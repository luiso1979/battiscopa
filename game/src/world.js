// Il mondo solido di una mappa: distanza dagli oggetti fermi, e superfici su cui si corre (pavimenti, rampe, scale, terreni).
import { SUOLI } from './suoli.js';
const CELLA = .5;
// Una superficie: k tipo di suolo e
//  rettangolo  { x0, x1, y0, y1, z, sx, sy }           z = z + sx (x - x0) + sy (y - y0)
//  girato      { cx, cy, a, hx, hy, z, s }             z al centro, pendenza s lungo il lato lungo hx
//  tondo       { cx, cy, r, z }      terreno { x0, x1, y0, y1, campo }   quote da una griglia
// orlo: larghezza del bordo che sale piano (tappeti); alto: spessore da salire sull'orlo; sotto: quanto puo essere sprofondato chi la tocca ancora (pavimenti: mezzo metro)
export class World {
  constructor(M) { this.M = M; this.g = new Float64Array(4); this.puddles = []; this.S = M.superfici; this.fondo = (M.quote?.[0] ?? 0) - .3; this.tetto = 99; this.grid(); }
  // pack: distanze (urti.bin); M: descrizione della mappa
  static from(pack, M) {
    const W = new World(M), m = pack.meta; [W.nx, W.ny, W.nz] = m.n; W.o = m.o; W.s = m.s; if (m.campi) W.campi = m.campi.map((c, i) => ({ ...c, h: pack.get('h' + i) }));
    if (m.bric) { W.ix = pack.get('ix'); W.bx = m.bric[0]; W.by = m.bric[1]; W.bz = m.bric[2]; const q = pack.get('d'), d = W.d = new Int8Array(q.length); for (let i = 0; i < q.length; i += 9) { let p = 0; for (let x = 0; x < 9; x++) { p = (p + q[i + x] - 128) << 24 >> 24; d[i + x] = p; } } W.sdf = W.sdfB; }
    else { W.tetto = .74; const q = pack.get('d'), d = W.d = new Int8Array(q.length), nx = W.nx; for (let i = 0; i < q.length; i += nx) { let p = 0; for (let x = 0; x < nx; x++) { p = (p + q[i + x] - 128) << 24 >> 24; d[i + x] = p; } } } return W;
  }
  // superfici per cella, cosi ogni ruota ne guarda poche
  grid() {
    const [x0, y0, w, h] = this.M.dim, L = this.S; this.gx = x0 - 1; this.gy = y0 - 1; this.gn = Math.ceil((w + 2) / CELLA); this.gm = Math.ceil((h + 2) / CELLA); this.cells = Array.from({ length: this.gn * this.gm }, () => []);
    for (const q of L) {
      const gir = q.a !== undefined, c = gir ? Math.cos(q.a) : 1, n = gir ? Math.sin(q.a) : 0, ex = gir ? Math.abs(q.hx * c) + Math.abs(q.hy * n) : q.r ?? 0, ey = gir ? Math.abs(q.hx * n) + Math.abs(q.hy * c) : q.r ?? 0, px = gir ? (q.s ?? 0) * c : q.sx ?? 0, py = gir ? (q.s ?? 0) * n : q.sy ?? 0, l = Math.hypot(px, py, 1);
      const s = { t: q.campo !== undefined ? 1 : gir ? 3 : q.r !== undefined ? 2 : 0, x0: q.x0 ?? q.cx - ex, x1: q.x1 ?? q.cx + ex, y0: q.y0 ?? q.cy - ey, y1: q.y1 ?? q.cy + ey, z: q.z ?? 0, sx: q.sx ?? 0, sy: q.sy ?? 0, cx: q.cx ?? 0, cy: q.cy ?? 0, r: q.r ?? 0, c, n, hx: q.hx ?? 0, hy: q.hy ?? 0, s: q.s ?? 0, k: q.k, nx: -px / l, ny: -py / l, nz: 1 / l, orlo: q.orlo ?? 0, alto: q.alto ?? 0, sotto: q.sotto ?? .035, campo: q.campo ?? 0 };
      const u = (v, o) => Math.floor((v - o) / CELLA); for (let j = Math.max(0, u(s.y0, this.gy)); j <= Math.min(this.gm - 1, u(s.y1, this.gy)); j++) for (let i = Math.max(0, u(s.x0, this.gx)); i <= Math.min(this.gn - 1, u(s.x1, this.gx)); i++) this.cells[j * this.gn + i].push(s);
    }
  }
  // distanza (m) e gradiente in g[1..3]
  sdf(x, y, z) {
    const s = this.s, nx = this.nx, ny = this.ny, nz = this.nz, g = this.g; let u = (x - this.o[0]) / s, v = (y - this.o[1]) / s, w = (z - this.o[2]) / s; if (u < 0) u = 0; else if (u > nx - 1.001) u = nx - 1.001; if (v < 0) v = 0; else if (v > ny - 1.001) v = ny - 1.001; if (w < 0) w = 0; else if (w > nz - 1.001) w = nz - 1.001;
    const i = u | 0, j = v | 0, k = w | 0, D = this.d, p = (k * ny + j) * nx + i, q = nx * ny; return this.tri(D, p, nx, q, u - i, v - j, w - k);
  }
  // la stessa cosa con i dati a mattoncini di 8 passi: dove non c'e niente vicino il mattoncino manca
  sdfB(x, y, z) {
    const s = this.s, g = this.g; let u = (x - this.o[0]) / s, v = (y - this.o[1]) / s, w = (z - this.o[2]) / s; const nx = this.bx * 8, ny = this.by * 8, nz = this.bz * 8; if (u < 0) u = 0; else if (u > nx - .001) u = nx - .001; if (v < 0) v = 0; else if (v > ny - .001) v = ny - .001; if (w < 0 || w > nz - .001) { g[1] = g[2] = 0; g[3] = 1; return g[0] = .127; }
    const i = u | 0, j = v | 0, k = w | 0, b = this.ix[((k >> 3) * this.by + (j >> 3)) * this.bx + (i >> 3)]; if (b < 2) { g[1] = g[2] = 0; g[3] = 1; return g[0] = b ? -.127 : .127; } return this.tri(this.d, (b - 2) * 729 + ((k & 7) * 9 + (j & 7)) * 9 + (i & 7), 9, 81, u - i, v - j, w - k);
  }
  tri(D, p, nx, q, a, b, c) {
    const g = this.g, d0 = D[p], d1 = D[p + 1], d2 = D[p + nx], d3 = D[p + nx + 1], d4 = D[p + q], d5 = D[p + q + 1], d6 = D[p + q + nx], d7 = D[p + q + nx + 1];
    const e0 = d0 + (d1 - d0) * a, e1 = d2 + (d3 - d2) * a, e2 = d4 + (d5 - d4) * a, e3 = d6 + (d7 - d6) * a, f0 = e0 + (e1 - e0) * b, f1 = e2 + (e3 - e2) * b; let gx = ((d1 - d0) * (1 - b) + (d3 - d2) * b) * (1 - c) + ((d5 - d4) * (1 - b) + (d7 - d6) * b) * c, gy = (e1 - e0) * (1 - c) + (e3 - e2) * c, gz = f1 - f0; const l = Math.sqrt(gx * gx + gy * gy + gz * gz) || 1; g[1] = gx / l; g[2] = gy / l; g[3] = gz / l; return g[0] = (f0 + (f1 - f0) * c) * .001;
  }
  // superficie sotto un punto: la piu alta fra quelle che stanno sotto z. Quota, normale, tipo di suolo
  ground(x, y, z, out) {
    out.z = -9; out.nx = 0; out.ny = 0; out.nz = 1; out.k = 0; const i = (x - this.gx) / CELLA | 0, j = (y - this.gy) / CELLA | 0; if (i < 0 || j < 0 || i >= this.gn || j >= this.gm) return out; const C = this.cells[j * this.gn + i];
    for (let n = 0; n < C.length; n++) {
      const s = C[n]; if (x < s.x0 || x > s.x1 || y < s.y0 || y > s.y1) continue; let h, q = 9, nx = s.nx, ny = s.ny, nz = s.nz;
      if (s.t === 0) { h = s.z + s.sx * (x - s.x0) + s.sy * (y - s.y0); if (s.orlo) q = Math.min(x - s.x0, s.x1 - x, y - s.y0, s.y1 - y); }
      else if (s.t === 1) { const c = this.campi[s.campo], u = Math.min(c.n[0] - 1.001, Math.max(0, (x - c.o[0]) / c.s)), v = Math.min(c.n[1] - 1.001, Math.max(0, (y - c.o[1]) / c.s)), a = u | 0, b = v | 0, p = b * c.n[0] + a, fx = u - a, fy = v - b, H = c.h, k = c.q, h0 = H[p] * k, h1 = H[p + 1] * k, h2 = H[p + c.n[0]] * k, h3 = H[p + c.n[0] + 1] * k; h = c.z + (h0 + (h1 - h0) * fx) * (1 - fy) + (h2 + (h3 - h2) * fx) * fy; const gx = ((h1 - h0) * (1 - fy) + (h3 - h2) * fy) / c.s, gy = ((h2 - h0) * (1 - fx) + (h3 - h1) * fx) / c.s, l = Math.sqrt(gx * gx + gy * gy + 1); nx = -gx / l; ny = -gy / l; nz = 1 / l; }
      else if (s.t === 2) { q = s.r - Math.hypot(x - s.cx, y - s.cy); if (q < 0) continue; h = s.z; }
      else { const dx = x - s.cx, dy = y - s.cy, u = dx * s.c + dy * s.n, v = -dx * s.n + dy * s.c; q = Math.min(s.hx - Math.abs(u), s.hy - Math.abs(v)); if (q < 0) continue; h = s.z + s.s * u; }
      if (q < s.orlo) h -= (1 - q / s.orlo) * s.alto; if (z > h - s.sotto && h >= out.z) { out.z = h; out.nx = nx; out.ny = ny; out.nz = nz; out.k = s.k; }
    }
    return out;
  }
  // presa del terreno: 1 = gomma su parquet
  grip(x, y, k, z) { let m = SUOLI[k].mu; for (const p of this.puddles) { if (Math.abs(z - (p.z ?? 0)) > .03) continue; const d = Math.hypot(x - p.x, y - p.y); if (d < p.r) { m *= p.g; if (p.life !== undefined) this.latte = 1; } } return m; } // latte: le gomme restano bagnate anche dopo (physics.js)
}
