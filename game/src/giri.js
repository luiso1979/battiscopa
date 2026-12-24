// I giri di una casa: quello di base sta nel modulo della casa, gli altri aprono o chiudono passaggi, o lo rifanno al contrario.
import { Track } from './track.js';
// il giro di base percorso all'indietro. m: { linea: punti che sostituiscono quelli fra due indici, limiti, ... }
export function rovescia(M, m = {}) {
  const T = new Track(M), L = T.L, [vx, vy] = T.at(M.via), P = M.linea.map((p, i) => ({ p, i })), via = m.salta ?? []; let Q = P.filter(({ i }) => !via.some(([a, b]) => a <= b ? i >= a && i <= b : i >= a || i <= b)).reverse(); const out = []; for (const { p, i } of Q) { out.push(p); const s = via.find(([a, b]) => i === (b + 1) % P.length); if (s) out.push(...s[2]); }
  // il primo punto e poco prima della riga di partenza, nel nuovo verso
  const s0 = i => T.nearest(out[i][0], out[i][1], out[i][2] ?? 0), dopo = out.map((_, i) => [((s0(i) - M.via) % L + L) % L, i]).filter(q => q[0] > 1.2).sort((a, b) => a[0] - b[0])[0][1], linea = [...out.slice(dopo), ...out.slice(0, dopo)], N = new Track({ linea }), base = s => { const [x, y] = T.at(s); return N.nearest(x, y, T.zat(s)); };
  const zone = M.zone.map(([n, s], i) => [n, base((M.zone[i + 1]?.[1] ?? L) - .05)]).sort((a, b) => a[1] - b[1]); if (zone[0][1] > .05) zone.unshift([zone.at(-1)[0], 0]);
  return { linea, via: N.nearest(vx, vy, T.zat(M.via)), zone, pile: M.pile.filter(q => q[2] == null && !(m.via_pile ?? []).includes(q[0])).map(([s, d]) => [base(s), d.map(v => -v)]), rami: [], limiti: [], stretti: (M.stretti ?? []).map(([a, b, w]) => [base(b), base(a), w]).filter(q => q[0] < q[1]), rientri: (M.rientri ?? []).map(([a, b]) => [base(b) - .1, base(a), base(b) - .6]).filter(q => q[0] < q[1]), verso: -1, ...m };
}
// solo i nomi, senza costruire i percorsi
export const nomi = M => [{ id: '', nome: M.giro0?.[0] ?? 'Giro di casa', detto: M.giro0?.[1] ?? '' }, ...(M.giri ?? []).map(({ id, nome, detto }) => ({ id, nome, detto }))];
// il percorso del boss: quello di base con le sue scorciatoie e i suoi ingombri (M.boss)
const delBoss = M => ({ id: 'boss', nome: 'Boss', detto: '', giro: M.boss ? { ...M.boss, id2: 'boss', nome2: 'Boss' } : null });
// tutti i giri di una casa: [{ id, nome, detto, giro }]; giro null = quello di base
export function giri(M) { return [{ id: '', nome: M.giro0?.[0] ?? 'Giro di casa', detto: M.giro0?.[1] ?? '', giro: null }, ...(M.giri ?? []).map(g => ({ id: g.id, nome: g.nome, detto: g.detto, giro: typeof g.fa === 'function' ? (g._ ??= { ...g.fa(M, rovescia), id2: g.id, nome2: g.nome }) : (g._ ??= { rami: [], limiti: [], stretti: [], rientri: [], ...g, id2: g.id, nome2: g.nome }) }))]; }
// cio che sbarra un passaggio: mezze misure della scatola solida. Il modello poggia a terra (pipeline/chiusure.py)
export const CHIUSURE = { cancelletto: [.43, .020, .275], transenna: [.50, .035, .19], pannello: [.735, .010, .83], casse: [.38, .16, .16], balla: [.45, .21, .18], staccionata: [.66, .030, .235], cancello: [.66, .014, .42], porta_b: [.022, .598, 1.015] };
export const giro = (M, id) => id === 'boss' ? delBoss(M) : giri(M).find(g => g.id === (id ?? '')) ?? giri(M)[0];
