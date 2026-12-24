// Il campionato: un capitolo per casa, quattro tappe l'uno. Qui ordine, premi e sfide, senza niente da disegnare, cosi si prova anche da node.
// I numeri di pezzi e macchine stanno in assetti.js, chi sono i boss in boss.js, i percorsi in mappe/<casa>.js.
import { BOSS } from './boss.js';
import { PEZZI, MACCHINE } from './assetti.js';
import { TEAMS } from './carpose.js';
import { nomi } from './giri.js';
// rivali: il motore degli avversari nelle due gare del capitolo. premi: giro di casa, secondo giro, sfida. sfida: il posto non lo sceglie chi gioca; tempo: secondi da battere ai tre livelli (tools_dev/sfide.mjs li ricalcola)
export const CAPITOLI = [
  { casa: 'casa', boss: 'ines', rivali: 'serie', premi: ['motore:schermato', 'vernice:6', 'telaio:zavorra'], sfida: { posto: [9.5, 5.5, 0], dove: 'in cucina', tempo: [27, 19.9, 16] } },
  { casa: 'loft', boss: 'viktor', rivali: 'schermato', premi: ['radio:bassa', 'antenna:lunga', 'radio:alta'], sfida: { posto: [1.5, 7.5, 0], dove: 'al banco degli attrezzi', tempo: [15.7, 11.8, 9.4] } },
  { casa: 'villetta', boss: 'gianfranco', rivali: 'schermato', premi: ['motore:spinto', 'antenna:corta', 'vernice:7'], sfida: { posto: [9.5, 2.5, 2.8], dove: 'in camera da letto', tempo: [51.5, 41.2, 33.2] } },
  { casa: 'casale', boss: 'armando', rivali: 'spinto', premi: ['gomme:tasselli', 'gomme:lisce', 'vernice:8'], sfida: { posto: [5.5, 4.5, 0], dove: 'in cucina, vicino alla finestra', tempo: [31.1, 23.6, 18.8] } },
  { casa: 'cantiere', boss: 'oscar', rivali: 'spinto', premi: ['telaio:forato', 'vernice:9', 'vernice:10'], sfida: { posto: [8.5, 6.5, 0], dove: 'sul massetto fresco', tempo: [21.6, 16.4, 12.9] } },
  { casa: 'baita', boss: 'greta', rivali: 'spinto', premi: ['gomme:chiodi', 'vernice:11', 'vernice:12'], sfida: { posto: [7.5, 1.5, 0], dove: 'fuori, nella neve', tempo: [23.3, 18.6, 14.3] } },
  { casa: 'villa', boss: 'custode', rivali: 'spinto', premi: ['vernice:13', 'vernice:14', 'vernice:15'], sfida: { posto: [0.5, 10.5, -1.9], dove: 'in fondo alla cantina', tempo: [33.5, 26.1, 20.6] } },
];
// le quattro tappe di un capitolo. M: modulo della casa
export function tappe(C, M) {
  const [a, b, c] = nomi(M), id = C.casa + ':', B = BOSS[C.boss]; return [
    { id: id, tipo: 'gara', giro: '', giri: 3, motore: C.rivali, nome: a.nome, detto: 'Arriva fra i primi tre', premio: C.premi[0] },
    { id: id + 'b', tipo: 'gara', giro: 'b', giri: 3, motore: C.rivali, nome: b.nome, detto: b.detto + '. Fra i primi tre', premio: C.premi[1] },
    { id: id + 'c', tipo: 'sfida', giro: 'c', giri: 5, nome: c.nome, detto: `Prova a tempo, e il posto è deciso: stai ${C.sfida.dove}`, premio: C.premi[2], ...C.sfida },
    { id: id + 'boss', tipo: 'boss', giro: 'boss', giri: 3, nome: B.n, detto: B.chi, premio: 'auto:' + B.macchina, boss: C.boss },
  ];
}
export const fatta = (o, id) => o.fatte.includes(id);
// un capitolo si apre battendo il boss di quello prima; una tappa finendo quella prima
export const aperto = (o, i) => i === 0 || fatta(o, CAPITOLI[i - 1].casa + ':boss');
export const fatte = (o, C) => ['', 'b', 'c', 'boss'].filter(t => fatta(o, C.casa + ':' + t)).length;
// una gara e superata: posizione, tempo o testa a testa
export const superata = (t, G, level) => { const c = G.cars[0]; return t.tipo === 'sfida' ? Math.min(...c.laps, Infinity) <= t.tempo[level] : !!c.done && c.pos <= (t.tipo === 'boss' ? 1 : 3); };
// segna la tappa e consegna il premio, una volta sola
export function vinci(o, t) { if (!o.fatte.includes(t.id)) o.fatte.push(t.id); const nuovo = !o.vinti.includes(t.premio); if (nuovo) o.vinti.push(t.premio); return nuovo; }
// se cambia l'ordine dei premi, chi ha gia finito una tappa trova anche quello nuovo
export function riscuoti(o) { CAPITOLI.forEach(C => { for (const [i, t] of ['', 'b', 'c', 'boss'].entries()) if (fatta(o, C.casa + ':' + t)) { const p = C.premi[i] ?? 'auto:' + BOSS[C.boss].macchina; if (!o.vinti.includes(p)) o.vinti.push(p); } }); }
// un premio in parole, con la sua foto dal banco da lavoro
export function premio(p) { const [k, v] = p.split(':'); if (k === 'auto') return { k, n: MACCHINE[v].n, d: MACCHINE[v].pregio + '. ' + MACCHINE[v].difetto, img: v }; if (k === 'vernice') return { k, n: 'Livrea ' + TEAMS[v].n, d: 'Per il Buggy. Bella, e basta', img: 'buggy_' + v }; return { k, n: PEZZI[k][v].n, d: PEZZI[k][v].d, img: k + '_' + v }; }
// dove si vince un pezzo che manca: «Loft, Giro di casa»
export function doveSiVince(p, MAPPE) { for (const C of CAPITOLI) { const M = MAPPE.find(m => m.id === C.casa), t = tappe(C, M).find(t => t.premio === p); if (t) return `${M.nome}, ${t.tipo === 'boss' ? 'contro ' + t.nome : t.nome}`; } return ''; }
