// Dove puo stare in piedi una persona col telecomando: pavimento libero, lontano dalla pista. Lo usano la schermata di scelta e le prove di bilanciamento.
const PASSO = .1, GIRO = Array.from({ length: 8 }, (_, i) => [Math.cos(i * .785398), Math.sin(i * .785398)]);
export const LARGO = .50; // distanza minima fra i piedi e la linea ideale
// piani della casa: quota del pavimento di ognuno
export const piani = M => M.quotePiani ?? [0];
export class Posti {
  constructor(G) { this.G = G; const [x0, y0, w, h] = G.M.dim; this.nx = Math.round(w / PASSO); this.ny = Math.round(h / PASSO); this.o = [x0 + PASSO / 2, y0 + PASSO / 2]; this.C = []; this.P = piani(G.M).map(z => this.mappa(z)); }
  // per ogni quadretto: quota del pavimento, o NaN se non ci si sta; in C il perche: 1 muro o mobile, 2 pista, 3 niente pavimento
  mappa(z0) {
    const { G, nx, ny } = this, W = G.W, g = {}, A = new Float32Array(nx * ny).fill(NaN), C = new Uint8Array(nx * ny).fill(3), libero = (x, y, z) => { for (const a of [.12, .30, .55, .85, 1.15]) { if (W.sdf(x, y, z + a) < .10) return false; for (const [c, s] of GIRO) if (W.sdf(x + c * .13, y + s * .13, z + a) < .05) return false; } return true; };
    for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const x = this.o[0] + i * PASSO, y = this.o[1] + j * PASSO, q = W.ground(x, y, z0 + .35, g); if (G.M.vietato?.some(r => x > r[0] && y > r[1] && x < r[2] && y < r[3])) continue; if (q.z < z0 - .45 || q.z > z0 + .2 || q.nz < .97) continue; const z = q.z, k = j * nx + i; if (!libero(x, y, z)) { C[k] = 1; continue; } A[k] = z; C[k] = 0; }
    for (const T of [G.T, ...G.T.rami.map(r => r.T)]) for (let i = 0; i < T.n; i++) { const dz = T.z[i] - z0; if (dz < -.5 || dz > 1.7) continue; const a = Math.max(0, Math.floor((T.x[i] - LARGO - this.o[0]) / PASSO)), b = Math.min(nx - 1, Math.ceil((T.x[i] + LARGO - this.o[0]) / PASSO)), c = Math.max(0, Math.floor((T.y[i] - LARGO - this.o[1]) / PASSO)), d = Math.min(ny - 1, Math.ceil((T.y[i] + LARGO - this.o[1]) / PASSO)); for (let v = c; v <= d; v++) for (let u = a; u <= b; u++) if (Math.hypot(this.o[0] + u * PASSO - T.x[i], this.o[1] + v * PASSO - T.y[i]) < LARGO) { const k = v * nx + u; if (!C[k]) C[k] = 2; A[k] = NaN; } }
    this.C.push(C); return A;
  }
  // chi sta gia in casa (occ: [[x, y, quota]...]): non ci si mette sui suoi piedi
  preso(x, y, z) { return !!this.occ?.some(q => Math.hypot(q[0] - x, q[1] - y) < .65 && Math.abs((q[2] ?? 0) - z) < 1); }
  // quota del pavimento se in (x, y) del piano p ci si puo mettere, altrimenti null
  si(x, y, p) { const i = Math.round((x - this.o[0]) / PASSO), j = Math.round((y - this.o[1]) / PASSO); if (i < 0 || j < 0 || i >= this.nx || j >= this.ny) return null; const z = this.P[p][j * this.nx + i]; return z === z && !this.preso(x, y, z) ? z : null; }
  // perche li non ci si puo stare
  perche(x, y, p) { const i = Math.round((x - this.o[0]) / PASSO), j = Math.round((y - this.o[1]) / PASSO); return i < 0 || j < 0 || i >= this.nx || j >= this.ny ? 'vuoto' : ['altri', 'muro', 'pista', 'vuoto'][this.C[p][j * this.nx + i]]; }
  // il posto buono piu vicino
  vicino(x, y, p, r = 99) { const A = this.P[p]; let b = null, bd = r * r; for (let j = 0; j < this.ny; j++) for (let i = 0; i < this.nx; i++) { const z = A[j * this.nx + i]; if (z !== z) continue; const u = this.o[0] + i * PASSO, v = this.o[1] + j * PASSO, d = (u - x) ** 2 + (v - y) ** 2; if (d < bd && !this.preso(u, v, z)) { bd = d; b = [u, v, z]; } } return b; }
}
