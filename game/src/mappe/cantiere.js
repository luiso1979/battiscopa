// Casa in ristrutturazione: il caos. Si passa dai muri aperti a mazzate, e la roba leggera resta dove la spingi: ogni giro la traiettoria e un'altra.
const P = Math.PI, BIA = [.80, .79, .76], ROS = [.62, .06, .04], BLU = [.05, .20, .48], VER = [.10, .36, .16], GRI = [.42, .42, .41], GIA = [.80, .55, .06];
export default {
  id: 'cantiere', nome: 'Cantiere', detto: 'Muri sfondati, secchi e scatole: quello che urti resta in mezzo', dati: 'assets/mappe/cantiere/', peso: 27.5e6, cielo: 'cielo_cantiere.jpg',
  linea: [[2.7, 1.50], [3.6, 1.52], [4.8, 1.55], [6.06, 1.60], [7.3, 1.80], [8.45, 2.02], [9.6, 2.04], [10.75, 2.10], [11.6, 2.42], [12.05, 3.05], [12.20, 3.8], [12.21, 4.46], [12.20, 5.4], [12.14, 6.4], [11.86, 7.35], [11.2, 8.08], [10.2, 8.42], [9.2, 8.48], [8.14, 8.47], [7.45, 8.34], [7.05, 7.98], [6.95, 7.55], [6.95, 7.02, .115], [6.95, 6.5, .115], [6.94, 5.92], [6.72, 5.36], [5.95, 5.02], [5.1, 5.14], [4.62, 5.72], [4.54, 6.5], [4.44, 7.25], [4.10, 7.92], [3.54, 8.27], [2.7, 8.36], [1.86, 8.08], [1.36, 7.25], [1.22, 6.2], [1.17, 5.2], [1.17, 4.46], [1.17, 3.4], [1.25, 2.45], [1.72, 1.72]],
  via: 1.58,
  zone: [['Sala', 0], ['Cucina', 3.4], ['Camera', 11.2], ['Corridoio', 18.6], ['Bagno', 27.6], ['Sala', 33.6]],
  pile: [[5.8, [-.24, 0, .24]], [13.6, [-.2, 0, .2]], [21.0, [0]], [25.5, [-.18, 0, .18]], [31.4, [-.2, 0, .2]]],
  limiti: [[19.6, 21.9, 3.0]],
  stretti: [[19.9, 21.9, .17]],
  oggetti: [
    // sala: latte di vernice lungo il rettilineo, scatole vuote
    ['secchio', 2.66, .55, .13, .3], ['secchio', 5.52, 2.45, .13, 1.2], ['secchio', 5.56, .52, .13, 0], ['barattolo', 3.35, 2.42, .086, 0, BIA], ['barattolo', 3.55, 2.50, .086, 1, ROS], ['barattolo', 3.44, 2.46, .257, 2, GIA], ['barattolo', 4.62, .62, .086, .4, BLU], ['barattolo', 4.80, .56, .086, .4, BIA],
    ['scatolone', 4.75, 2.55, .135, .5], ['polistirolo', 3.9, .72, .02, .2], ['polistirolo', 3.92, .74, .06, .5], ['spugna', 5.3, 1.3, .02, .6], ['secchio', 5.36, 1.98, .13, .4],
    // cucina: laterizi forati dietro cui girare, scatole sotto le assi del trabattello
    ['mattone', 10.95, 3.05, .06, .9], ['mattone', 11.15, 2.98, .06, .7], ['mattone', 11.05, 3.02, .18, .8], ['secchio', 12.55, 1.35, .144, 0], ['scatolone', 9.55, 3.35, .135, -.4], ['scatolone', 9.72, 3.40, .405, .2], ['barattolo', 8.05, .95, .0965, 0, GRI], ['barattolo', 8.22, 1.02, .0965, 1, BIA], ['tubo', 7.55, 2.75, .057, .3, 0, 1], ['tubo', 7.60, 2.88, .057, .5, 0, 1], ['polistirolo', 7.35, 1.35, .0305, .7], ['spugna', 9.1, 2.42, .02, 0], ['assicella', 11.45, 1.9, .022, .5], ['scatolone', 9.7, 1.62, .1455, .15], ['barattolo', 10.2, 2.42, .0965, 0, ROS], ['barattolo', 10.36, 2.36, .0965, 1, GIA],
    // camera: un muro di scatoloni da sfondare al primo giro
    ['scatolone', 11.72, 6.42, .141, .04], ['scatolone', 12.06, 6.44, .141, -.05], ['scatolone', 12.40, 6.41, .141, .02], ['scatolone', 11.90, 6.43, .411, .06], ['scatolone', 12.24, 6.42, .411, -.04], ['scatolone', 12.62, 7.25, .141, -.2], ['polistirolo', 11.55, 5.35, .026, .4], ['polistirolo', 10.35, 8.05, .026, 1.4], ['scatolone', 9.6, 7.55, .141, 1.1], ['secchio', 8.95, 8.95, .136, 0], ['secchio', 9.35, 9.05, .136, 0], ['assicella', 9.7, 8.95, .017, .1],
    // corridoio: tubi, assi e secchi fra i sacchi di cemento
    ['tubo', 7.55, 6.0, .057, 1.4, 0, 1], ['tubo', 7.68, 6.1, .057, 1.5, 0, 1], ['secchio', 6.35, 8.75, .13, .5], ['secchio', 6.05, 8.85, .13, .9], ['assicella', 5.55, 5.35, .011, .2], ['mattone', 4.98, 7.85, .06, .2], ['mattone', 5.02, 7.86, .18, .5], ['barattolo', 4.20, 6.15, .086, .4, VER], ['barattolo', 4.22, 6.33, .086, .4, BIA], ['polistirolo', 6.1, 5.05, .02, .3], ['scatolone', 5.05, 4.86, .135, .3],
    // bagno: secchi e tubi in terra
    ['scatolone', 2.35, 9.05, .135, .1], ['tubo', 1.55, 6.75, .057, 2.8, 0, 1], ['tubo', 1.95, 5.2, .057, 1.2, 0, 1], ['secchio', .42, 7.5, .13, 0], ['secchio', 2.42, 7.86, .13, 0], ['spugna', 1.0, 7.0, .02, 1], ['barattolo', .45, 5.4, .086, 0, BLU], ['barattolo', .47, 5.6, .086, 1, BIA], ['assicella', 1.45, 8.95, .011, .4],
    // si rientra in sala
    ['secchio', 1.62, 3.42, .13, .2], ['scatolone', .62, 3.25, .135, .1], ['polistirolo', 1.0, 3.7, .02, .7], ['assicella', 1.85, 2.95, .011, .9]],
  // m massa, e rimbalzo, via: 1 = chi guida da solo ci passa in mezzo spingendo
  forme: { secchio: { cil: [.135, .130], m: .24, e: .30, via: 1 }, barattolo: { cil: [.078, .085], m: .20, e: .25, via: 1 }, scatolone: { h: [.153, .204, .134], m: .15, e: .12, via: 1 }, polistirolo: { h: [.25, .175, .02], m: .05, e: .15, via: 1 }, mattone: { h: [.125, .06, .06], m: 1.5, e: .10 }, assicella: { h: [.30, .045, .011], m: .22, e: .2, via: 1 }, tubo: { cil: [.0555, .25], m: .16, e: .3, via: 1 }, spugna: { h: [.055, .04, .02], m: .02, e: .2, via: 1 } },
  box: [5.05, 2.25, -.5, 0, 2.3],
  riprese: [
    { a: [3.2, 1.05, .14], b: [3.6, 1.12, .16], la: [6.6, 1.7, .32], lb: [7.0, 1.75, .30], f: 50, t: 10 },
    { a: [7.05, .75, .12], b: [7.3, .8, .13], la: [10.4, 2.4, .42], lb: [10.8, 2.5, .40], f: 56, t: 9 },
    { a: [10.2, 8.9, .20], b: [9.9, 8.85, .22], la: [12.3, 6.0, .30], lb: [12.3, 5.6, .30], f: 58, t: 9 },
    { a: [6.1, 8.25, .16], b: [6.2, 7.9, .18], la: [7.1, 5.9, .12], lb: [7.0, 5.4, .14], f: 58, t: 9 },
    { a: [.45, 8.75, .18], b: [.55, 8.55, .18], la: [1.9, 5.4, .25], lb: [1.6, 4.8, .3], f: 60, t: 9 }],
  giro0: ['Giro di casa', 'Tutte le stanze, una dopo l’altra'],
  // contro Oscar: mattoni sulle porte. Lui li sposta con la pala, gli altri li schivano
  boss: { ingombri: [['mattone', 12.33, 4.72, .06, .05], ['mattone', 12.32, 4.72, .18, .5], ['mattone', 8.00, 8.56, .06, 1.5], ['mattone', 8.00, 8.55, .18, 1.1], ['mattone', 3.78, 8.36, .06, 1.6], ['mattone', 3.77, 8.35, .18, 1.2], ['mattone', 1.26, 4.12, .06, -.05], ['mattone', 1.27, 4.12, .18, .4]] },
  // il buco nel muro di cemento e tappato da una lastra di cartongesso: nel giro «Il buco nel muro» la lastra non c'e
  chiusi: [['pannello', 7.02, 4.365, 0]],
  giri: [
    { id: 'b', nome: 'Il buco nel muro', detto: 'Giù il cartongesso: si taglia per il corridoio', via: 1.58, linea: [[2.70, 1.50], [3.32, 1.50], [3.94, 1.53], [4.56, 1.54], [5.17, 1.56], [5.79, 1.59], [6.39, 1.72], [6.83, 2.14], [7.00, 2.73], [7.02, 3.35], [7.02, 3.97], [7.01, 4.58], [6.96, 5.20], [6.94, 5.82], [6.93, 6.44], [6.95, 7.06], [6.80, 7.65], [6.45, 8.15], [5.89, 8.41], [5.27, 8.45], [4.66, 8.39], [4.05, 8.27], [3.44, 8.31], [2.82, 8.36], [2.21, 8.28], [1.68, 7.98], [1.40, 7.43], [1.27, 6.83], [1.22, 6.21], [1.19, 5.59], [1.18, 4.97], [1.17, 4.36], [1.16, 3.74], [1.18, 3.12], [1.30, 2.51], [1.59, 1.98], [2.10, 1.63]], buco: true,
      zone: [['Sala', 0], ['Cucina', 3.4], ['Il buco nel muro', 6.4], ['Corridoio', 8.2], ['Bagno', 14.2], ['Sala', 19.4]], pile: [[5.6, [-.16, .16]], [12.0, [-.2, 0, .2]], [16.4, [-.2, 0, .2]]],
      chiusi: [['transenna', 8.05, 1.9, 90], ['transenna', 7.55, 8.3, 90]], frecce: [[6.55, 1.7, 30], [7.0, 5.2, 90], [5.9, 8.42, 180], [1.5, 7.9, -120]] },
    { id: 'c', nome: 'Contromano', detto: 'Lo stesso giro, tutto all’indietro', fa: (M, rovescia) => rovescia(M, { limiti: [[15.6, 18.0, 3.2]], chiusi: M.chiusi, frecce: [[1.15, 3.4, 90], [1.7, 7.95, 30], [4.55, 6.2, -90], [6.9, 6.9, 90], [8.7, 8.5, 0], [12.15, 6.2, -90], [10.6, 1.98, 180]] }) }],
  muri: [['cemento', 0, 4.40, 13, 4.52, [[.50, 1.80], [11.70, 12.65]]], ['mattoni', 6.0, 0, 6.12, 4.40, [[.90, 2.30]]], ['mattoni', 8.08, 4.52, 8.20, 9.50, [[7.80, 9.05]]], ['cartongesso', 3.48, 4.52, 3.60, 9.50, [[7.62, 8.98]]]],
  // posti consigliati per il telecomando (il primo e quello di chi non sceglie): x, y, quota del pavimento
  posti: [[12.75, 4.75, 0.01], [7.75, 2.75, 0.01], [12.75, 2.75, 0], [7.25, 1.25, 0.01], [9.25, 2.75, 0], [4.75, 0.75, 0]],
  mura: [[0, 0, 6, 4.4], [6.12, 0, 6.88, 4.4], [8.2, 4.52, 4.8, 4.98], [3.6, 4.52, 4.48, 4.98], [0, 4.52, 3.48, 4.98]],
  eco: () => .95, stanza: 'scale', suoni: { martello: () => .35, citta: () => .45 }, radi: [['pneumatico', 14, 36, .4]],
  attesa: [[0, 'Alzo le tapparelle…'], [.2, 'Impasto il cemento…'], [.45, 'Stendo i teli…'], [.68, 'Buttiamo giù un muro…'], [.86, 'Carico le pile…']],
};
