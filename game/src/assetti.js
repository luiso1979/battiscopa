// Il banco dei numeri: segnale, frequenze, pezzi, macchine. Per cambiare il bilanciamento si tocca questo file e nessun altro;
// tools_dev/bilancio.mjs rifa i conti con questi stessi valori e dice se una scelta e diventata la migliore dappertutto.
import { SUOLI } from './suoli.js';

// ---------------------------------------------------------------- segnale
// velocita raggiungibile = punta della macchina x segnale
// segnale = picco della frequenza x (quanto resta dopo la distanza) x (quanto resta dopo i muri), mai sotto il minimo
export const SEGNALE = {
  minimo: .42,     // anche dietro tutta la casa la macchina va a due quinti della sua punta, e i comandi arrivano sempre tutti
  raggio: 9.5,     // metri a cui, senza muri, il segnale si dimezza (radio e antenna di serie)
  mano: 1.05,      // altezza del telecomando sopra il pavimento
  // muro di spessore normale (12 cm) preso di fronte alla frequenza media: ne passa e^-valore
  muri: { cartongesso: .13, legno: .22, mattoni: .58, cemento: 1.05 },
  spessore: .5,    // un muro spesso il quadruplo attenua 4^.5 = il doppio
  sbieco: .5,      // idem per chi lo attraversa di sbieco e ne trova di piu
  sbiecoMax: 3,
  interferenza: .20, durata: 2.8, // pila «Interferenza»: segnale di chi la subisce, e per quanti secondi. I comandi restano suoi
};
// giro: quanto il segnale gira attorno agli stipiti, in metri (le onde lunghe girano di piu)
export const FREQUENZE = {
  bassa: { n: '27 MHz', picco: .87, muri: .50, giro: .75 },
  media: { n: '868 MHz', picco: .95, muri: 1, giro: .42 },
  alta: { n: '2,4 GHz', picco: 1, muri: 2.0, giro: .20 },
  prototipo: { n: '5,8 GHz', picco: 1, muri: 3.2, giro: .10 },
};

// ---------------------------------------------------------------- macchina
// punta di velocita di una macchina di serie con segnale pieno, rispetto a TUNE.wmax (physics.js). La spinta in accelerazione e la stessa per tutte
export const PUNTA = .62;
// le gomme vedono quattro famiglie di suolo
export const FAMIGLIE = { liscio: ['legno', 'marmette', 'compensato', 'tavolino', 'cemento', 'lamiera', 'cartone', 'pietra', 'cotto', 'piastrelle', 'assito'], morbido: ['tappeto', 'moquette', 'cuscino', 'materasso'], sciolto: ['ghiaia', 'terra', 'paglia', 'massetto'], gelo: ['neve', 'ghiaccio'] };
// Un pezzo moltiplica le caratteristiche: vel punta, stab stabilita, raggio del segnale, presa per famiglia di suolo. Ognuno da qualcosa e toglie altrettanto: tools_dev/universali.mjs controlla che nessuna combinazione vada bene dappertutto
export const PEZZI = {
  motore: {
    serie: { n: 'Motore di serie', d: 'Piano, ma docile: perdona quasi tutto', stab: 1.18 },
    spinto: { n: 'Motore spinto', d: 'Il più veloce, ma scappa di mano e disturba la radio', vel: 1.45, stab: .60, raggio: .82, minimo: .92 },
    schermato: { n: 'Motore schermato', d: 'Più veloce, e la radio arriva lontano. Ma pesa dietro: in curva scoda', vel: 1.17, stab: .84, raggio: 1.18 },
  },
  telaio: {
    serie: { n: 'Telaio di serie', d: 'Né leggero né pesante' },
    zavorra: { n: 'Telaio zavorrato', d: 'Piombo in basso: calma la macchina, ma la frena, e sul morbido affonda', vel: .94, stab: 1.45, presa: { morbido: .95, sciolto: .95 } },
    forato: { n: 'Telaio alleggerito', d: 'Corre di più e balla di più', vel: 1.05, stab: .72 },
  },
  gomme: {
    serie: { n: 'Gomme miste', d: 'Vanno dappertutto, senza brillare' },
    lisce: { n: 'Gomme lisce', d: 'Incollate a parquet e piastrelle, perse su terra e neve', presa: { liscio: 1.06, morbido: .95, sciolto: .80, gelo: .75 } },
    tasselli: { n: 'Gomme tassellate', d: 'Mordono terra e tappeti, scivolano sul liscio', presa: { liscio: .92, morbido: 1.06, sciolto: 1.22, gelo: 1.06 } },
    chiodi: { n: 'Gomme chiodate', d: 'Tengono sul ghiaccio, pattinano sul resto', presa: { liscio: .90, morbido: .92, sciolto: 1.04, gelo: 1.45 } },
  },
  antenna: {
    serie: { n: 'Antenna di serie', d: 'Un filo nel suo tubetto' },
    lunga: { n: 'Antenna a frusta', d: 'Prende da lontano, ma tira di lato in curva', raggio: 1.18, stab: .80 },
    corta: { n: 'Antenna corta', d: 'Non dondola, ma sente meno', raggio: .86, stab: 1.26 },
  },
  radio: {
    media: { n: 'Radio 868 MHz', d: 'Un po’ di picco, un po’ di muri', freq: 'media' },
    bassa: { n: 'Radio 27 MHz', d: 'Passa i muri, ma non arriva mai al massimo', freq: 'bassa' },
    alta: { n: 'Radio 2,4 GHz', d: 'Al massimo in campo libero, i muri la fermano', freq: 'alta' },
  },
};
// come sono montate le macchinine degli avversari nelle gare normali. Motore e gomme no: nel campionato li decide la tappa (campionato.js), nelle gare libere il motore e lo stesso di chi gioca
export const RIVALI = [{ radio: 'bassa' }, { telaio: 'forato', antenna: 'corta' }, { radio: 'alta', antenna: 'corta' }, { telaio: 'zavorra', radio: 'alta' }, { antenna: 'lunga' }];
export const piuPiano = L => L.reduce((a, b) => (PEZZI.motore[b].vel ?? 1) < (PEZZI.motore[a].vel ?? 1) ? b : a);
export const DI_SERIE = { motore: 'serie', telaio: 'serie', gomme: 'serie', antenna: 'serie', radio: 'media' };
// Le macchine. Quelle dei boss si vincono e tengono il pregio e il difetto del padrone, qualunque pezzo ci si monti
export const MACCHINE = {
  buggy: { n: 'Buggy', d: 'La macchinina di tutti: nessun pregio, nessun difetto' },
  treruote: { n: 'Treruote', di: 'Nonna Ines', pregio: 'Agile: gira in un fazzoletto', difetto: 'In curva si corica, e non corre', sterzo: 1.35, vel: .97, stab: .90, presa: { liscio: 1.03, morbido: 1.03, sciolto: 1.03, gelo: 1.03 }, acc: [.62, .10, .07] },
  prototipo: { n: 'VX-0', di: 'Viktor', pregio: 'Velocissima vicino alla radio', difetto: 'Si spegne con la distanza, e ogni muro è una condanna', vel: 1.12, raggio: .68, freq: 'prototipo', acc: [.35, .75, .02] },
  dorata: { n: 'La Dorata', di: 'Gianfranco', pregio: 'Punta altissima', difetto: 'Balla a ogni gradino', vel: 1.09, stab: .60, acc: [.80, .52, .16] },
  mulo: { n: 'Il Mulo', di: 'Zio Armando', pregio: 'Sullo sterrato va come sui binari', difetto: 'Sul liscio pattina', stab: 1.10, presa: { sciolto: 1.32, liscio: .92 }, acc: [.16, .24, .11] },
  ruspa: { n: 'Ruspetta', di: 'Oscar', pregio: 'Sposta tutto, e sulle macerie si aggrappa', difetto: 'Lenta', vel: .94, stab: 1.6, raggio: 1.10, spinge: 5, presa: { sciolto: 1.18 }, acc: [.86, .44, .02] },
  slalom: { n: 'Slalom', di: 'Greta', pregio: 'Sul ghiaccio è a casa', difetto: 'Sui tappeti si pianta', presa: { gelo: 1.55, morbido: .84 }, acc: [.62, .025, .02] },
  carro: { n: 'Il Carro', di: 'il Custode', pregio: 'Va anche quando il segnale non c’è', difetto: 'Non dà mai tutto', minimo: .50, picco: .78, acc: [.42, .40, .36] },
};
// Un pregio non cancella il difetto opposto di un altro pezzo: la parte che si annullerebbe costa meta di se stessa. Zavorra e motore spinto, per esempio, non fanno una macchina docile e veloce, ma una meno nervosa e meno veloce
export const ATTRITO = { v: .5 };
const unisci = L => { let su = 0, giu = 0; for (const x of L) { const q = Math.log(x); if (q > 0) su += q; else giu -= q; } return Math.exp(su - giu - ATTRITO.v * Math.min(su, giu)); };
// caratteristiche finali di una macchina con i suoi pezzi
export function scheda(macchina = 'buggy', pezzi = DI_SERIE) {
  const M = MACCHINE[macchina] ?? MACCHINE.buggy, V = { vel: [], stab: [], raggio: [] }, s = { presa: {}, minimo: M.minimo ?? SEGNALE.minimo, picco: M.picco ?? 1, sterzo: M.sterzo ?? 1, spinge: M.spinge ?? 1 };
  for (const p of [M, ...Object.keys(PEZZI).map(k => PEZZI[k][pezzi[k]] ?? PEZZI[k][DI_SERIE[k]])]) { for (const k in V) V[k].push(p[k] ?? 1); for (const f in FAMIGLIE) (V[f] ??= []).push(p.presa?.[f] ?? 1); if (p.freq) s.freq = p.freq; if (p !== M) s.minimo *= p.minimo ?? 1; }
  for (const k in V) (k in FAMIGLIE ? s.presa : s)[k] = unisci(V[k]);
  if (M.freq) s.freq = M.freq; s.F = FREQUENZE[s.freq]; s.R = SEGNALE.raggio * s.raggio; s.suolo = Float32Array.from(SUOLI, q => { for (const f in FAMIGLIE) if (FAMIGLIE[f].includes(q.n)) return s.presa[f]; return 1; }); return s;
}
