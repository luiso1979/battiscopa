// giri con la fisica vera, una macchina sola: la guida automatica prova piu velocita di curva e tiene la migliore senza errori
import { apri } from './apri.mjs'; import { Game } from '../game/src/game.js'; import { H } from '../game/src/physics.js';
const cache = {};
export async function casa(id) { if (cache[id]) return cache[id]; const { W } = await apri(id); return cache[id] = new Game(W, 1); }
// ritorna { t: giro lanciato medio con l'ardire migliore, k: ardire usato, err: rimessi in pista, giro: il giro singolo piu veloce fra tutti }
export function vero(G, A, { ardire = [.92, 1.0, 1.08, 1.16], giri = 3, pw = 1, ramo = 0 } = {}) {
  let best = { t: 99, k: 0, err: 0 }, giro = 99; const all = []; for (const k of ardire) { G.setup(0, giri, 2, true, null, { umani: [A] }); G.props = []; const c = G.cars[0]; c.auto = true; c.skill = k; c.power = pw; c.base = 0; c.lane = 0; A.prova?.(c); G.T.rami.forEach(r => { r.prob0 ??= r.prob; r.prob = ramo; }); G.start(); let err = 0, n = 0; const mx = giri * G.T.L / 1.2 / H; while (!c.done && n++ < mx) { G.step(); for (const e of G.ev) if (e.t === 'respawn') err++; G.ev.length = 0; if (err > 2) break; }
    G.T.rami.forEach(r => { r.prob = r.prob0; }); const L = c.laps.slice(1); giro = Math.min(giro, ...L); if (!L.length) { all.push([k, NaN, err]); continue; } const t = L.reduce((a, b) => a + b, 0) / L.length + err * 3; all.push([k, +t.toFixed(2), err]); if (t < best.t) best = { t, k, err }; } best.all = all; best.giro = giro; return best;
}
