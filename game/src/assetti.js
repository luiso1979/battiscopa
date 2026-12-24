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
  interferenza: .40, durata: 2.6, // pila «Interferenza»: segnale di chi la subisce, e per quanti secondi. I comandi restano suoi
};
// giro: quanto il segnale gira attorno agli stipiti, in metri (le onde lunghe girano di piu)
export const FREQUENZE = {
  bassa: { n: '27 MHz', picco: .87, muri: .50, giro: .75 },
  media: { n: '868 MHz', picco: .95, muri: 1, giro: .42 },
  alta: { n: '2,4 GHz', picco: 1, muri: 1.80, giro: .20 },
  prototipo: { n: '5,8 GHz', picco: 1, muri: 3.2, giro: .10 },
};

// ---------------------------------------------------------------- macchina
// punta di velocita di una macchina di serie con segnale pieno, rispetto a TUNE.wmax (physics.js). La spinta in accelerazione e la stessa per tutte
export const PUNTA = .62;
// le gomme vedono quattro famiglie di suolo
export const FAMIGLIE = { liscio: ['legno', 'marmette', 'compensato', 'tavolino', 'cemento', 'lamiera', 'cartone', 'pietra', 'cotto', 'piastrelle', 'assito'], morbido: ['tappeto', 'moquette', 'cuscino', 'materasso'], sciolto: ['ghiaia', 'terra', 'paglia', 'massetto'], gelo: ['neve', 'ghiaccio'] };
// Un pezzo moltiplica le caratteristiche: vel punta, stab stabilita, raggio del segnale, presa per famiglia di suolo. Ognuno da qualcosa e toglie qualcosa
export const PEZZI = {
  motore: {
    serie: { n: 'Motore di serie', d: 'Piano, ma docile: perdona quasi tutto', stab: 1.18 },
    spinto: { n: 'Motore spinto', d: 'Il più veloce, ma scappa di mano e disturba la radio', vel: 1.48, stab: .62, raggio: .84, minimo: .92 },
    schermato: { n: 'Motore schermato', d: 'Più veloce, e la radio arriva lontano. Ma perdona meno', vel: 1.17, stab: .94, raggio: 1.28 },
  },
  telaio: {
    serie: { n: 'Telaio di serie', d: 'Né leggero né pesante' },
    zavorra: { n: 'Telaio zavorrato', d: 'Piombo in basso: doma anche il motore spinto, ma pesa', vel: .96, stab: 1.5 },
    forato: { n: 'Telaio alleggerito', d: 'Corre di più e balla di più', vel: 1.04, stab: .70 },
  },
  gomme: {
    serie: { n: 'Gomme miste', d: 'Vanno dappertutto, senza brillare' },
    lisce: { n: 'Gomme lisce', d: 'Incollate a parquet e piastrelle, perse su terra e neve', presa: { liscio: 1.04, morbido: .98, sciolto: .87, gelo: .85 } },
    tasselli: { n: 'Gomme tassellate', d: 'Mordono terra e tappeti, scivolano sul liscio', presa: { liscio: .94, morbido: 1.05, sciolto: 1.15, gelo: 1.09 } },
    chiodi: { n: 'Gomme chiodate', d: 'Tengono sul ghiaccio, pattinano sul resto', presa: { liscio: .91, morbido: .95, sciolto: 1.03, gelo: 1.28 } },
  },
  antenna: {
    serie: { n: 'Antenna di serie', d: 'Un filo nel suo tubetto' },
    lunga: { n: 'Antenna a frusta', d: 'Prende da lontano, ma tira di lato in curva', raggio: 1.12, stab: .82 },
    corta: { n: 'Antenna corta', d: 'Non dondola, ma sente meno', raggio: .88, stab: 1.28 },
  },
  radio: {
    media: { n: 'Radio 868 MHz', d: 'Un po’ di picco, un po’ di muri', freq: 'media' },
    bassa: { n: 'Radio 27 MHz', d: 'Passa i muri, ma non arriva mai al massimo', freq: 'bassa' },
    alta: { n: 'Radio 2,4 GHz', d: 'Al massimo in campo libero, i muri la fermano', freq: 'alta' },
  },
};
// come sono montate le macchinine degli avversari nelle gare normali. Il motore no: nel campionato lo decide il capitolo (campionato.js), nelle gare libere e lo stesso di chi gioca
export const RIVALI = [{ radio: 'bassa' }, { telaio: 'forato', antenna: 'corta' }, { radio: 'alta', antenna: 'corta' }, { telaio: 'zavorra', antenna: 'lunga' }, { telaio: 'zavorra' }];
export const piuPiano = L => L.reduce((a, b) => (PEZZI.motore[b].vel ?? 1) < (PEZZI.motore[a].vel ?? 1) ? b : a);
export const DI_SERIE = { motore: 'serie', telaio: 'serie', gomme: 'serie', antenna: 'serie', radio: 'media' };
// Le macchine. Quelle dei boss si vincono e tengono il pregio e il difetto del padrone, qualunque pezzo ci si monti
export const MACCHINE = {
  buggy: { n: 'Buggy', d: 'La macchinina di tutti: nessun pregio, nessun difetto' },
  treruote: { n: 'Treruote', di: 'Nonna Ines', pregio: 'Agile: gira in un fazzoletto', difetto: 'Punta bassa', sterzo: 1.35, vel: .95, presa: { liscio: 1.04, morbido: 1.04, sciolto: 1.04, gelo: 1.04 }, acc: [.62, .10, .07] },
  prototipo: { n: 'VX-0', di: 'Viktor', pregio: 'Velocissima vicino alla radio', difetto: 'A 5,8 GHz ogni muro è una condanna', vel: 1.12, freq: 'prototipo', acc: [.35, .75, .02] },
  dorata: { n: 'La Dorata', di: 'Gianfranco', pregio: 'Punta altissima', difetto: 'Balla a ogni gradino', vel: 1.09, stab: .60, acc: [.80, .52, .16] },
  mulo: { n: 'Il Mulo', di: 'Zio Armando', pregio: 'Sullo sterrato va come sui binari', difetto: 'Sul liscio pattina', presa: { sciolto: 1.22, liscio: .91 }, acc: [.16, .24, .11] },
  ruspa: { n: 'Ruspetta', di: 'Oscar', pregio: 'Non la sposta niente, e sposta tutto', difetto: 'Lenta', vel: .90, stab: 1.6, spinge: 5, acc: [.86, .44, .02] },
  slalom: { n: 'Slalom', di: 'Greta', pregio: 'Sul ghiaccio è a casa', difetto: 'Sui tappeti si pianta', presa: { gelo: 1.55, morbido: .84 }, acc: [.62, .025, .02] },
  carro: { n: 'Il Carro', di: 'il Custode', pregio: 'Va anche quando il segnale non c’è', difetto: 'Non dà mai tutto', minimo: .57, picco: .80, acc: [.42, .40, .36] },
};
// caratteristiche finali di una macchina con i suoi pezzi: tutto moltiplicato
export function scheda(macchina = 'buggy', pezzi = DI_SERIE) {
  const M = MACCHINE[macchina] ?? MACCHINE.buggy, s = { vel: 1, stab: 1, raggio: 1, presa: { liscio: 1, morbido: 1, sciolto: 1, gelo: 1 }, minimo: M.minimo ?? SEGNALE.minimo, picco: M.picco ?? 1, sterzo: M.sterzo ?? 1, spinge: M.spinge ?? 1 };
  for (const p of [M, ...Object.keys(PEZZI).map(k => PEZZI[k][pezzi[k]] ?? PEZZI[k][DI_SERIE[k]])]) { for (const k of ['vel', 'stab', 'raggio']) s[k] *= p[k] ?? 1; for (const f in p.presa ?? {}) s.presa[f] *= p.presa[f]; if (p.freq) s.freq = p.freq; if (p !== M) s.minimo *= p.minimo ?? 1; }
  if (M.freq) s.freq = M.freq; s.F = FREQUENZE[s.freq]; s.R = SEGNALE.raggio * s.raggio; s.suolo = Float32Array.from(SUOLI, q => { for (const f in FAMIGLIE) if (FAMIGLIE[f].includes(q.n)) return s.presa[f]; return 1; }); return s;
}
