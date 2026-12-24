// dove e perche il guidatore umano sbatte: traccia di un giro
import { apri } from './apri.mjs'; import { Game } from '../game/src/game.js'; import { H } from '../game/src/physics.js';
const { W } = await apri(process.argv[2] ?? 'casa'); const G = new Game(W, 1), T = G.T;
let o = ''; for (let s = 0; s < T.L; s += 1) { const i = T.idx(s); o += `${s}: larghezza ${(T.left[i] + T.right[i]).toFixed(2)} (sx ${T.left[i].toFixed(2)} dx ${T.right[i].toFixed(2)}) raggio ${(1 / Math.max(.01, Math.abs(T.k[i]))).toFixed(1)} v ${T.vt[i].toFixed(1)}\n`; } console.log(o);
