// Quanto segnale arriva dal telecomando alla macchinina: distanza e muri attraversati. Numeri in assetti.js, muri in mappe/<casa>.js.
import { SEGNALE } from './assetti.js';
const Q = SEGNALE, sst = x => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x);
// M.muri: [materiale, x0, y0, x1, y1, aperture, z0, z1]; aperture [[da, a]...] lungo il lato lungo. Il lato piu corto (altezza compresa) e lo spessore
export function compila(muri = []) {
  const L = []; for (const [mat, x0, y0, x1, y1, buchi, z0 = -9, z1 = 9] of muri) {
    const d = [x1 - x0, y1 - y0, z1 - z0], a = d.indexOf(Math.min(...d)), u = a === 0 ? 1 : 0, v = a === 2 ? 1 : 2, A = [x0, y0, z0], B = [x1, y1, z1], k = Q.muri[mat] * (d[a] / .12) ** Q.spessore; if (!(k > 0)) throw new Error('muro di materiale sconosciuto: ' + mat);
    let da = A[u]; for (const [p, q] of [...(buchi ?? [])].sort((m, n) => m[0] - n[0]).concat([[B[u], B[u]]])) { if (p > da) L.push({ a, u, v, c: (A[a] + B[a]) / 2, t: Math.max(.05, d[a] / 2), u0: da <= A[u] ? A[u] : da, u1: p, v0: A[v], v1: B[v], k, mat }); da = Math.max(da, q); }
  } return L;
}
export class Segnale {
  constructor(M) { this.L = compila(M.muri); this.f = [0, 0, 0]; this.p = [0, 0, 0]; }
  // somma di cio che i muri tolgono sul tragitto, alla frequenza media; w: quanto le onde girano attorno ai bordi (m)
  muri(f, p, w) {
    let E = 0; const dx = p[0] - f[0], dy = p[1] - f[1], dz = p[2] - f[2], D = Math.sqrt(dx * dx + dy * dy + dz * dz) + 1e-6;
    for (const m of this.L) {
      const a = f[m.a] - m.c, b = p[m.a] - m.c, sa = a > m.t ? 1 : a < -m.t ? -1 : a / m.t, sb = b > m.t ? 1 : b < -m.t ? -1 : b / m.t, x = Math.abs(sa - sb) * .5; if (x < 1e-4) continue;
      const d = a - b, t = Math.abs(d) < 1e-6 ? .5 : Math.min(1, Math.max(0, a / d)), u = f[m.u] + (p[m.u] - f[m.u]) * t, v = f[m.v] + (p[m.v] - f[m.v]) * t, c = (sst((u - m.u0) / w + .5) - sst((u - m.u1) / w + .5)) * (sst((v - m.v0) / w + .5) - sst((v - m.v1) / w + .5)); if (c < 1e-4) continue;
      E += m.k * x * c * Math.min(Q.sbiecoMax, D / Math.max(Math.abs(d), 2 * m.t)) ** Q.sbieco;
    } return E;
  }
  // segnale (minimo..1) per la scheda q (assetti.js) dal telecomando in f alla macchinina in p
  a(q, f, p) { const E = this.muri(f, p, q.F.giro), dx = p[0] - f[0], dy = p[1] - f[1], dz = p[2] - f[2], d2 = (dx * dx + dy * dy + dz * dz) / (q.R * q.R), s = q.F.picco * q.picco * Math.exp(-E * q.F.muri) / (1 + d2), m = q.minimo; return Math.min(1, (s ** 8 + m ** 8) ** .125); }
}
// colore di un segnale fra il minimo e il pieno: dal rosso cupo al bianco, sempre piu chiaro (si legge anche senza distinguere rosso e verde)
const SCALA = [[0, 132, 20, 18], [.30, 214, 66, 24], [.62, 242, 184, 30], [1, 255, 250, 226]];
export const forza = (s, m = Q.minimo) => Math.min(1, Math.max(0, (s - m) / (1 - m)));
// la spia sulla macchinina: stesso colore, e lampeggia quando il segnale e agli sgoccioli
export function spia(s, t) { const u = forza(s), c = u > .62 ? [1, .95, .7] : u > .3 ? [1, .55, .05] : [1, .10, .03]; return [...c, (u < .12 && (t * 5) % 1 > .5 ? .2 : 3.6)]; }
export function tinta(s, m) { const u = forza(s, m); let i = 0; while (i < SCALA.length - 2 && u > SCALA[i + 1][0]) i++; const a = SCALA[i], b = SCALA[i + 1], t = (u - a[0]) / (b[0] - a[0]); return `rgb(${[1, 2, 3].map(k => Math.round(a[k] + (b[k] - a[k]) * t)).join(',')})`; }
// il segnale lungo una pista, un valore ogni passo metri
export function lungo(campo, q, f, T, passo = .25) { const n = Math.ceil(T.L / passo), L = []; for (let i = 0; i <= n; i++) { const s = Math.min(T.L - 1e-3, i * passo), [x, y] = T.at(s); L.push([x, y, campo.a(q, f, [x, y, T.zat(s) + .04]), T.zat(s)]); } return L; }
