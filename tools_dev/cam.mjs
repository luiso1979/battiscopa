// dove la camera viene schiacciata contro qualcosa: un giro guidato dal computer, distanza camera-macchinina ogni metro. node cam.mjs <casa> [ramo]
import { apri } from './apri.mjs'; import { Game } from '../game/src/game.js'; import { Camera } from '../game/src/camera.js';
const { W } = await apri(process.argv[2] ?? 'casa'), G = new Game(W, 3), C = new Camera(W); G.setup(0, 2, 1, true); const c = G.cars[0]; c.auto = true; c.skill = .85; G.start(); const R = {}; const ramo = process.argv[3];
while (G.time < 120 && c.lap < 2) { G.update(1 / 60); if (ramo !== undefined && !c.via) c.pensa = +ramo + 1; const q = C.chase(c, 1 / 60); const k = (c.via ? 'r' : '') + c.s.toFixed(0), d = Math.hypot(q.pos[0] - c.p[0], q.pos[1] - c.p[1], q.pos[2] - c.p[2]); if (G.state === 'race') R[k] = Math.min(R[k] ?? 9, d); }
console.log(Object.entries(R).filter(q => q[1] < .36).map(([k, v]) => `${k}:${v.toFixed(2)}`).join(' ') || 'mai schiacciata', '| giri', c.laps.map(v => v.toFixed(1)).join(' '));
