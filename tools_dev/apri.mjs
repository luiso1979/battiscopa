// apre una casa senza browser, per le prove. const { W, M } = await apri('casa')
import { readFileSync } from 'fs'; import { loadPack } from '../game/src/pack.js'; import { World } from '../game/src/world.js'; import { MAPPE, unisci } from '../game/src/mappe.js';
const G = new URL('../game/', import.meta.url);
export async function apri(id = 'casa') { const M0 = MAPPE.find(m => m.id === id); if (!M0) throw new Error('case: ' + MAPPE.map(m => m.id).join(' ')); const J = JSON.parse(readFileSync(new URL(M0.dati + 'casa.json', G), 'utf8')), M = unisci(M0, J), P = await loadPack(new URL(M.dati + 'urti.bin.json', G), async u => new Response(Buffer.from(JSON.parse(readFileSync(u, 'utf8')), 'base64'))); return { M, W: World.from(P, M) }; }
// un pavimento liscio senza fine, per provare la fisica da sola
export function piano() { const W = new World({ dim: [-60, -60, 120, 120], superfici: [{ x0: -90, x1: 90, y0: -90, y1: 90, z: 0, k: 0, sotto: .5 }] }); W.sdf = () => { W.g[1] = W.g[2] = 0; W.g[3] = 1; return W.g[0] = .127; }; return W; }
