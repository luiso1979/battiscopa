// prova tutti gli assetti in tutti i posti di tutte le piste col modello veloce. node bilancio.mjs [case] [--json file]
// Per ogni pista: migliori strategie, quanto conta il posto, quanto conta la frequenza. In fondo: quanto perde fuori casa ogni assetto.
import { casa } from './vero.mjs'; import { prepara, campi, giro } from './rapido.mjs'; import { Posti, piani } from '../game/src/posti.js'; import { scheda, DI_SERIE, PEZZI, SEGNALE } from '../game/src/assetti.js'; import { MAPPE } from '../game/src/mappe.js'; import fs from 'fs';
export const K = Object.keys(PEZZI), TUTTI = K.reduce((L, k) => L.flatMap(p => Object.keys(PEZZI[k]).map(v => ({ ...p, [k]: v }))), [{}]);
export const nome = p => K.map(k => p[k] === DI_SERIE[k] && k !== 'radio' ? '' : p[k]).filter(Boolean).join('+');
export function luoghi(G, passo = .5) { const Q = new Posti(G), L = []; Q.P.forEach((A, p) => { for (let y = G.M.dim[1] + passo / 2; y < G.M.dim[1] + G.M.dim[3]; y += passo) for (let x = G.M.dim[0] + passo / 2; x < G.M.dim[0] + G.M.dim[2]; x += passo) { const z = Q.si(x, y, p); if (z !== null) L.push([+x.toFixed(2), +y.toFixed(2), +z.toFixed(2)]); } }); return L; }
// tempi di tutti gli assetti in un posto; T[k] = tempo dell'assetto k
export function tabella(G, P, f, macchina = 'buggy', kit = TUTTI) { const F = {}, out = new Float32Array(kit.length); kit.forEach((p, i) => { const q = scheda(macchina, p), c = q.freq + q.R.toFixed(3) + q.minimo, S = F[c] ??= campi(G, P, q, [f[0], f[1], f[2] + SEGNALE.mano]); out[i] = giro(P, q, S); }); return out; }
export function studia(G, P, L, macchina, kit = TUTTI) { const T = L.map(f => tabella(G, P, f, macchina, kit)), best = kit.map((_, k) => { let b = 99, j = 0; T.forEach((t, i) => { if (t[k] < b) { b = t[k]; j = i; } }); return { k, t: b, posto: L[j] }; }); return { T, best }; }
if (process.argv[1].endsWith('bilancio.mjs')) {
  const ids = process.argv[2] && !process.argv[2].startsWith('--') ? process.argv[2].split(',') : MAPPE.map(m => m.id), R = {};
  for (const id of ids) {
    const t0 = Date.now(), G = await casa(id), P = prepara(G), L = luoghi(G, +(process.env.PASSO ?? .5)), { T, best } = studia(G, P, L); const O = [...best].sort((a, b) => a.t - b.t), b0 = O[0].t, ks = TUTTI.findIndex(p => K.every(k => p[k] === DI_SERIE[k])); R[id] = { best: best.map(b => b.t), posti: best.map(b => b.posto) };
    const perPosto = T.map((t, i) => [Math.min(...t), L[i]]).sort((a, b) => a[0] - b[0]), med = perPosto[perPosto.length >> 1][0], peg = perPosto.at(-1)[0], sr = T.map(t => t[ks]).sort((a, b) => a - b);
    console.log(`\n== ${id}: ${L.length} posti, ${((Date.now() - t0) / 1000).toFixed(1)} s. Migliore ${b0.toFixed(2)}; posto mediano +${((med / b0 - 1) * 100).toFixed(1)}%, peggiore +${((peg / b0 - 1) * 100).toFixed(1)}%; di serie: migliore ${sr[0].toFixed(2)}, mediano +${((sr[sr.length >> 1] / sr[0] - 1) * 100).toFixed(1)}%, peggiore +${((sr.at(-1) / sr[0] - 1) * 100).toFixed(1)}%`);
    for (const o of O.slice(0, 6)) console.log('  ', o.t.toFixed(2), `+${((o.t / b0 - 1) * 100).toFixed(1)}%`, nome(TUTTI[o.k]).padEnd(46), o.posto.join(' '));
    for (const k of K) console.log('   ' + k.padEnd(8), Object.keys(PEZZI[k]).map(v => { const o = O.find(o => TUTTI[o.k][k] === v); return `${v} +${((o.t / b0 - 1) * 100).toFixed(1)}% (${o.posto[0]},${o.posto[1]}${o.posto[2] ? ',' + o.posto[2] : ''})`; }).join('  '));
  }
  if (ids.length > 1) { const per = TUTTI.map((p, k) => { const d = ids.map(i => R[i].best[k] / Math.min(...R[i].best) - 1); return { k, d, m: Math.max(...d), a: d.reduce((x, y) => x + y) / d.length }; }); per.sort((a, b) => a.a - b.a); console.log('\n== gli assetti piu universali: perdita per casa', ids.join(' ')); for (const q of per.slice(0, 6)) console.log('  ', nome(TUTTI[q.k]).padEnd(46), 'media', (q.a * 100).toFixed(1) + '%', 'peggio', (q.m * 100).toFixed(1) + '%', q.d.map(x => (x * 100).toFixed(1)).join(' ')); }
  const j = process.argv.indexOf('--json'); if (j > 0) fs.writeFileSync(process.argv[j + 1], JSON.stringify(R));
}
