// modello veloce di un giro: velocita possibile in ogni punto (curve, suolo, segnale), poi frenate e riprese. Millesimi di secondo invece di secondi: serve a provare migliaia di assetti
import { SUOLI } from '../game/src/suoli.js'; import { PUNTA, SEGNALE, FAMIGLIE } from '../game/src/assetti.js'; import { TUNE, WR } from '../game/src/physics.js';
const GELO = new Set(SUOLI.map((s, k) => FAMIGLIE.gelo.includes(s.n) ? k : -1)), V0 = TUNE.wmax * WR, A0 = TUNE.torque / WR / .52;
export const TARA = { lat: 8.4, fren: 7.6, stab: 1.05, piu: .2, tetto: .035, gomme: 1.8, gelo: 2.6, sotto: .10, ondeggia: .25 }; // tarato sui giri con la fisica vera (vero.mjs)
// ciò che non dipende dall'assetto: curvatura, suolo, dislivelli
export function prepara(G, T = G.T) { const n = T.n, g = {}, k = new Uint8Array(n), kr = new Float32Array(n), lim = new Float32Array(n).fill(99), br = new Float32Array(n), W = G.W, gz = new Float32Array(n); for (let i = 0; i < n; i++) { const q = W.ground(T.x[i], T.y[i], T.z[i] + .3, g); k[i] = q.k; gz[i] = q.z; const L = G.M.limiti?.find(q => i * T.step >= q[0] && i * T.step < q[1]); if (L && T === G.T) lim[i] = L[2] * 1.12; else if (T.vmax) lim[i] = T.vmax * 1.12; }
  // chi guida bene taglia: la curvatura che conta e quella media su 35 cm, un po' ridotta dove c'e spazio
  const w = Math.round(.18 / T.step); for (let i = 0; i < n; i++) { let s = 0; for (let d = -w; d <= w; d++) s += T.k[(i + d + n) % n]; const sp = Math.min(T.left[i], T.right[i], .3); kr[i] = Math.abs(s / (2 * w + 1)) * (1 - .55 * Math.max(0, sp - .06)); }
  // asperita: quanto il pavimento si muove sotto le ruote (scalini, bordi, tavole)
  for (let i = 0; i < n; i++) { const a = gz[(i + n - 2) % n], b = gz[i], c = gz[(i + 2) % n]; br[i] = Math.min(1, Math.abs(a - 2 * b + c) / .012); } const m = Math.round(.4 / T.step), as = new Float32Array(n); for (let i = 0; i < n; i++) { let q = 0; for (let d = -m; d <= m; d++) q = Math.max(q, br[(i + d + n) % n] * (1 - Math.abs(d) / (m + 1))); as[i] = Math.max(q, SUOLI[k[i]].vib * 1.6); }
  return { T, n, k, kr, lim, as, step: T.step, rap: G.M.rapporto ?? 1 }; }
export function campi(G, P, q, f) { const S = new Float32Array(P.n), T = P.T, p = [0, 0, 0]; for (let i = 0; i < P.n; i++) { p[0] = T.x[i]; p[1] = T.y[i]; p[2] = T.z[i] + .04; S[i] = i & 1 && i > 1 ? 0 : G.campo.a(q, f, p); } for (let i = 1; i < P.n; i += 2) if (i > 1) S[i] = (S[i - 1] + S[(i + 1) % P.n]) / 2; return S; }
const tmp = new Float32Array(4096);
export function giro(P, q, S, pw = 1) {
  const { n, step } = P, v = tmp, v0 = V0 * pw * P.rap, mu = q.presaV ??= Float32Array.from(q.suolo, (v, k) => v ** (GELO.has(k) ? TARA.gelo : TARA.gomme)), st = q.stab < 1 ? 1 - TARA.stab * (1 - q.stab) ** 2 : 1 + Math.min(TARA.tetto, TARA.piu * (q.stab - 1)), ist = Math.max(0, 1 - q.stab), sic = Math.max(0, q.stab - 1);
  for (let i = 0; i < n; i++) { const k = P.k[i], g = Math.min(1.02, SUOLI[k].mu) * mu[k], a = TARA.lat * g * Math.max(.5, Math.min(1.10, st)) * (1 - P.as[i] * (TARA.sotto + TARA.ondeggia * ist - .10 * Math.min(1, sic))); v[i] = Math.min(P.lim[i], v0 * PUNTA * q.vel * S[i] * .985, Math.sqrt(a / Math.max(.04, P.kr[i]))); }
  for (let r = 0; r < 2; r++) { for (let i = n - 1; i >= 0; i--) { const j = (i + 1) % n, k = P.k[i], g = Math.min(1.02, SUOLI[k].mu) * mu[k], m = v[j] * v[j] + 2 * TARA.fren * g * step; if (v[i] * v[i] > m) v[i] = Math.sqrt(m); }
    for (let i = 0; i < n; i++) { const j = (i + n - 1) % n, u = v[j], k = P.k[i], g = Math.min(1.02, SUOLI[k].mu) * mu[k], wm = v0 * PUNTA * q.vel * S[i], wk = .8 * Math.min(v0, wm), f = u < wk ? 1 - u / v0 : (1 - wk / v0) * (wm - u) / (wm - wk), a = Math.min(A0 * pw * f, 9.3 * g) - SUOLI[k].rr * 9.8 - .0125 * u * u - SUOLI[k].fr * u, m = u * u + 2 * Math.max(-2.5, a) * step; if (v[i] * v[i] > m) v[i] = Math.sqrt(Math.max(.25, m)); } }
  let t = 0; for (let i = 0; i < n; i++) t += step / Math.max(.3, (v[i] + v[(i + 1) % n]) / 2); return t;
}
