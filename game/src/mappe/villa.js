// Villa stregata la notte di Halloween: il buio. Solo candele, zucche e luna; all'ultimo giro le candele si spengono e restano i fari e quello che ricordi della pista.
const clamp = (x, a, b) => x < a ? a : x > b ? b : x;
// la libreria girevole: chiusa, un quarto di giro, aperta (si passa di fianco), un altro quarto. Ritorna angolo e velocita
const CHIUSA = 1.6, APRE = 1.2, APERTA = 2.2, CHIUDE = 1.4, PER = CHIUSA + APRE + APERTA + CHIUDE, Q = Math.PI / 2, quarto = (u, T) => { const k = clamp(u / T, 0, 1); return [k * k * (3 - 2 * k) * Q, u > 0 && u < T ? Q * 6 * k * (1 - k) / T : 0]; };
const libreria = t => { const n = Math.floor(t / PER), u = t - n * PER, [a, w] = quarto(u - CHIUSA, APRE), [b, z] = quarto(u - CHIUSA - APRE - APERTA, CHIUDE); return [Math.PI * n + a + b, w + z]; };
// il topo attraversa la cantina di corsa, poi sparisce nel muro
const TANA = [[9.98, 4.85], [9.2, 4.5], [8.5, 4.62], [7.62, 5.62]], topo = t => { const u = (t % 7.5) / 1.9, k = Math.min(u, 1) * 3, i = Math.min(2, k | 0), f = k - i, a = TANA[i], b = TANA[i + 1], dx = b[0] - a[0], dy = b[1] - a[1]; return [a[0] + dx * f, a[1] + dy * f, Math.atan2(-dx, dy), u < 1]; };
export default {
  id: 'villa', nome: 'Villa stregata', detto: 'Candele, lenzuoli e cantina: all’ultimo giro si spegne tutto', dati: 'assets/mappe/villa/', peso: 51.5e6, cielo: 'cielo_villa.jpg',
  linea: [[1.75, 5.55], [1.86, 4.7], [2.02, 3.7], [2.20, 2.9], [2.68, 2.25], [3.45, 1.98], [4.57, 1.95], [5.55, 2.05], [6.45, 2.62], [7.05, 3.55], [7.95, 4.22], [8.85, 4.12], [9.35, 3.35], [9.62, 2.45], [10.1, 1.82], [10.9, 1.62], [11.8, 1.58], [12.75, 1.66], [13.42, 2.25], [13.60, 3.2], [13.52, 4.3], [13.38, 5.3], [13.35, 6.2], [13.42, 7.2], [13.50, 8.2], [13.46, 8.95], [13.12, 9.42], [12.5, 9.53], [11.2, 9.54], [10.25, 9.85], [9.4, 10.26], [8.5, 10.38], [7.4, 10.38, -.20], [6.0, 10.38, -.71], [4.6, 10.38, -1.23], [3.3, 10.38, -1.70], [2.45, 10.30, -1.9], [1.72, 9.88, -1.9], [1.32, 9.1, -1.9], [1.25, 8.1, -1.9], [1.38, 7.0, -1.9], [1.85, 5.9, -1.9], [2.75, 4.95, -1.9], [3.95, 4.35, -1.9], [5.3, 4.12, -1.9], [6.7, 4.2, -1.9], [7.95, 4.62, -1.9], [8.85, 5.35, -1.9], [9.25, 6.25, -1.9], [9.12, 7.08, -1.9], [8.55, 7.52, -1.9], [7.6, 7.55, -1.79], [6.4, 7.55, -1.33], [5.0, 7.55, -.79], [3.6, 7.55, -.26], [2.75, 7.52, 0], [2.18, 7.32, 0], [1.82, 6.85, 0], [1.74, 6.2, 0]],
  quotePiani: [-1.9, 0], via: 1.0,
  zone: [['Ingresso', 0], ['Salone', 5.6], ['Biblioteca', 14.2], ['Cucina', 22.6], ['Scivolo delle botti', 30.6], ['Cantina', 36.6], ['Rampa di pietra', 51.2], ['Ingresso', 57.4]],
  pile: [[3.0, [-.18, 0, .18]], [11.6, [-.22, 0, .22]], [19.6, [-.2, 0, .2]], [28.4, [-.2, 0, .2]], [40.6, [-.2, 0, .2]], [47.8, [-.2, 0, .2]]],
  rami: [{ da: 13.65, a: 28.15, prob: .75, vmax: 3.4, nome: 'La libreria girevole', linea: [[10.35, 1.72], [10.95, 1.86], [11.40, 2.45], [11.62, 3.3], [11.80, 4.4], [11.90, 5.4], [11.90, 6.2], [11.84, 6.95], [11.46, 7.8], [10.80, 8.65], [10.05, 9.45], [9.35, 10.1]], stretti: [[4.0, 6.0, .16]],
    // chi guida da solo ci prova solo se conta di trovarla aperta
    libera: (G, u, v) => { const t = G.t + (Math.max(0, u) + 4.3) / clamp(v, 1.8, 2.7); return Math.abs(Math.sin(libreria(t)[0])) > .75 && Math.abs(Math.sin(libreria(t + .5)[0])) > .85; } }],
  limiti: [[30.8, 33.4, 3.4], [33.4, 37.6, 3.0]],
  oggetti: [
    ['zucchetta', 1.18, 2.35, .045, 0], ['zucchetta', 3.05, 1.28, .045, 1], ['zucca', 2.95, 3.02, .074, .6], ['libro_a', 3.02, 5.35, .0235, .4], ['candelotto', 1.22, 5.05, .0175, .6, 0, 1],
    ['libro_a', 6.05, 1.45, .0235, .8], ['libro_a', 9.95, 4.75, .0235, 2.0], ['libro_a', 7.35, 5.25, .0235, 1.2], ['candelotto', 5.92, 3.35, .0175, 1.2, 0, 1], ['candelotto', 9.05, 5.05, .0175, .2, 0, 1], ['ossa', 7.25, 2.35, .011, .5], ['ossa', 9.05, 2.15, .011, 1.9], ['zucchetta', 6.35, 3.95, .045, 0], ['zucca', 8.85, 1.55, .074, 1.3],
    ['libro_a', 11.62, 2.05, .0235, .3], ['libro_a', 11.20, 4.15, .0235, 1.0], ['libro_a', 11.75, 5.15, .0235, 2.2], ['libro_a', 13.95, 3.28, .0235, .7], ['libro_a', 13.0, 5.05, .0235, 1.7], ['libro_a', 13.05, 5.02, .0705, .9], ['libro_a', 12.05, 1.12, .0235, .1], ['candelotto', 13.95, 5.75, .0175, .9, 0, 1],
    ['zucchetta', 12.85, 7.35, .045, 0], ['zucchetta', 13.95, 8.45, .045, 1], ['zucca', 12.65, 8.05, .074, .2], ['ossa', 11.75, 9.35, .011, .3], ['ossa', 11.45, 9.72, .011, 1.6], ['bottiglia', 10.45, 9.35, .0375, .5, 0, 1], ['bottiglia', 10.05, 10.55, .0375, 1.9, 0, 1], ['zucchetta', 10.75, 7.45, .045, 0], ['mela', 12.25, 8.65, .046, 0], ['mela', 11.95, 7.35, .046, 0],
    ['ossa', 2.15, 9.55, -1.889, .4], ['ossa', 1.72, 8.35, -1.889, 1.4], ['ossa', 4.65, 4.85, -1.889, 2.1], ['bottiglia', 2.25, 4.65, -1.862, .7, 0, 1], ['bottiglia', 5.95, 4.62, -1.862, 1.4, 0, 1], ['bottiglia', 6.25, 3.72, -1.862, .2, 0, 1], ['bottiglia', 8.25, 4.35, -1.862, 2.4, 0, 1], ['candelotto', 3.35, 4.25, -1.8825, .8, 0, 1], ['candelotto', 9.55, 7.15, -1.8825, .1, 0, 1], ['zucchetta', 3.05, 3.95, -1.855, 0], ['zucca', 7.45, 3.65, -1.826, .4], ['ossa', 9.72, 6.35, -1.889, .9]],
  forme: { zucca: { r: .083, m: .55, e: .15 }, zucchetta: { r: .049, m: .13, e: .2, via: 1 }, libro_a: { h: [.083, .118, .0235], m: .34, e: .05, via: 1 }, bottiglia: { cil: [.0375, .142], m: .30, e: .25 }, ossa: { h: [.019, .088, .011], m: .05, e: .25, via: 1 }, candelotto: { cil: [.0175, .055], m: .05, e: .15 } },
  ragnatele: [{ x: 5.98, y: 2.92, z: .02, a: .75, r: .30 }, { x: 13.78, y: 4.35, z: .02, a: .1, r: .30 }, { x: 11.02, y: 9.30, z: .02, a: 1.57, r: .30 }, { x: 1.72, y: 7.35, z: -1.88, a: .15, r: .34 }, { x: 6.45, y: 4.62, z: -1.88, a: 1.45, r: .34 }, { x: 8.95, y: 6.55, z: -1.88, a: -.1, r: .34 }],
  mobili: [{ nodo: 'libreria', p: [11.50, 6.175, .985], h: [.57, .165, .98], moto: (m, G) => { const [a, w] = G.M.libreria === 'aperta' ? [Math.PI / 2, 0] : G.M.libreria ? [0, 0] : libreria(G.t); if (w > 0 && !m.va) G.ev.push({ t: 'suono', k: 'cigolio', p: [11.50, 6.175, .4], v: .9 }); m.va = w > 0; m.gira(11.50, 6.175, .985, a, w); } },
    { nodo: 'topo', p: [9.98, 4.85, -1.9], h: [.03, .11, .03], passa: 1, moto: (m, G) => { const [x, y, a, su] = topo(G.t); m.gira(x, y, su ? -1.899 + .006 * Math.abs(Math.sin(G.t * 34)) : -2.3, a, 0); } }],
  // ultimo giro: un colpo di vento, e si resta al buio
  vita: (G, H, run) => { const k = G.memo; if (run && !k.buio && !G.solo && G.laps < 50 && G.cars.some(c => c.human && !c.done && c.lap === G.laps - 1)) { k.buio = 1; G.ev.push({ t: 'buio' }); } if (k.buio && G.luceB > 0) G.luceB = Math.max(0, G.luceB - H / 1.6); },
  tremola: .05,
  box: [2.55, 4.15, 2.6, 0, 1.6],
  riprese: [
    { a: [1.45, 5.5, .28], b: [1.5, 5.1, .32], la: [2.9, 1.6, .85], lb: [3.0, 1.5, .9], f: 60, t: 10 },
    { a: [5.05, 2.75, .20], b: [5.35, 2.6, .22], la: [8.6, 4.4, .75], lb: [8.9, 4.5, .8], f: 60, t: 10 },
    { a: [11.2, .95, .30], b: [11.5, 1.0, .34], la: [13.4, 4.2, .8], lb: [13.2, 4.6, .8], f: 62, t: 9 },
    { a: [13.9, 7.9, .30], b: [13.7, 8.1, .32], la: [11.4, 10.3, .75], lb: [11.0, 10.2, .75], f: 60, t: 9 },
    { a: [2.2, 6.4, -1.62], b: [2.45, 6.1, -1.60], la: [6.2, 3.6, -1.45], lb: [6.6, 3.5, -1.42], f: 62, t: 10 }],
  // muri vecchi di mattoni; sotto, la volta della cantina
  giro0: ['Giro di casa', 'Libreria, scivolo delle botti e cantina'],
  giri: [
    { id: 'b', nome: 'Passaggio segreto', detto: 'La libreria resta aperta: si passa solo di lì', fa: M => ({ ...M, libreria: 'aperta', via: 1.0, rami: [], limiti: [], rientri: [], linea: [...M.linea.slice(0, 15), ...M.rami[0].linea.slice(1), ...M.linea.slice(31)], stretti: [[17.4, 19.6, .16]],
      zone: [['Ingresso', 0], ['Salone', 5.6], ['Passaggio segreto', 14.4], ['Cucina', 20.0], ['Scivolo delle botti', 24.4], ['Cantina', 30.0], ['Rampa di pietra', 44.8], ['Ingresso', 51.0]], pile: [[3.0, [-.18, 0, .18]], [11.6, [-.22, 0, .22]], [21.6, [-.2, 0, .2]], [34.0, [-.2, 0, .2]], [41.4, [-.2, 0, .2]]],
      chiusi: [['cancello', 13.35, 6.02, 0]], frecce: [[11.3, 2.3, 65], [11.2, 8.1, 125], [9.5, 9.95, 135]] }) },
    { id: 'c', nome: 'Contromano', detto: 'Giù per la rampa di pietra, su per lo scivolo', fa: (M, rovescia) => rovescia(M, { libreria: 'chiusa', limiti: [[1.6, 8.2, 3.4]], frecce: [[1.9, 6.9, 120], [2.6, 5.2, -50], [13.45, 8.4, -90], [13.4, 2.4, -120], [7.2, 3.7, -140]] }) }],
  muri: [['mattoni', 4.50, .30, 4.65, 6.10, [[1.20, 2.70]], -.3, 3], ['mattoni', 10.40, .30, 10.55, 6.10, [[.95, 2.40]], -.3, 3], ['mattoni', .30, 6.10, 14.70, 6.25, [[1.05, 2.45], [10.86, 12.14], [12.70, 14.0]], -.3, 3], ['mattoni', 8.20, 6.25, 8.35, 11.20, [[9.72, 11.02]], -.3, 3], ['mattoni', .30, .30, 10.40, 6.25, null, -.80, -.20], ['mattoni', 8.20, 6.25, 10.40, 8.60, null, -.80, -.20], ['mattoni', 10.40, .30, 10.90, 8.60, null, -2.2, -.3], ['mattoni', 8.35, 8.60, 10.40, 9.0, null, -2.2, -.3]],
  // posti consigliati per il telecomando (il primo e quello di chi non sceglie): x, y, quota del pavimento
  posti: [[5.75, 9.25, -1.9], [4.25, 9.25, -1.9], [2.75, 9.25, -1.9], [7.25, 8.75, -1.9], [7.75, 4.75, 0.01], [5.25, 6.25, -1.9]],
  mura: [[.3, .3, 4.2, 5.8], [4.65, .3, 5.75, 5.8], [10.55, .3, 4.15, 5.8], [8.35, 6.25, 6.35, 4.95], [.3, 6.25, 7.9, 4.95]],
  eco: (x, y, z) => z < -.6 ? 1 : .55, stanza: 'chiesa', suoni: { vento: (x, y, z) => z < -.6 ? .25 : .8, grotta: (x, y, z) => z < -.6 ? 1.1 : .06, fuoco: { p: [11.9, 10.8, .05], r: .8, g: .7 } }, radi: [['civetta', 14, 40, (x, y, z) => z < -.6 ? .1 : .6], ['legni', 6, 17, .5], ['tic', 1, 1, (x, y, z) => 1.4 / (1 + (Math.hypot(x - .56, y - 1.05, z - .8) / 1.1) ** 2)]],
  attesa: [[0, 'Accendo le candele…'], [.2, 'Stendo i lenzuoli…'], [.45, 'Do da mangiare ai ragni…'], [.68, 'Olio la libreria…'], [.86, 'Carico le pile…']],
};
