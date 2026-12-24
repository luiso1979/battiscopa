// I boss: chi sono, che macchina hanno, dove stanno, che cosa dicono. Corrono con le stesse regole di chi gioca: stesso segnale, stessi muri, nessuna spinta nascosta.
// osa: quanto spesso prendono le scorciatoie (senza, come tutti). bravura: quanto guidano meglio degli avversari di quel livello (PACE in game.js), un numero o uno per livello. posto: x, y, quota, e verso in gradi (0 guarda a nord, positivo verso ovest). musica: un brano della gara diverso da quello dei boss. mano: tinta di manica e pelle (o guanto) quando posa la macchinina
export const BOSS = {
  ines: {
    n: 'Nonna Ines', casa: 'casa', macchina: 'treruote', pezzi: { motore: 'schermato', radio: 'bassa', telaio: 'zavorra' }, posto: [9.55, 4.86, 0, 170], bravura: .08, osa: 1, mano: [[1.1, .57, 1.2], [1.05, 1.08, 1.12]], chi: 'Sa a memoria ogni piastrella di questa casa', battere: 'La sua macchinina gira in un fazzoletto e prende le scorciatoie, ma sui dritti non corre: col motore che hai vinto è lì che la riprendi.',
    dice: { prima: 'Il pavimento l’ho lavato stamattina. Vedi di non farmi segni.', via: ['Permesso, permesso!', 'Largo ai giovani!'], passa: ['Con calma, gioia, che ti sciupi.', 'Di qui si fa prima. Te l’insegno?', 'E copriti, che fai corrente!'], passato: ['Eh, la gioventù.', 'Sotto il divano guarda se c’è il mio ditale.', 'Vai piano sul parquet!'], vince: 'Mangia qualcosa e riprova. Ho fatto le lasagne.', perde: 'Bravo. Tieni, è tua: a me hanno regalato la bicicletta.' },
  },
  viktor: {
    n: 'Viktor', casa: 'loft', macchina: 'prototipo', pezzi: { motore: 'schermato', antenna: 'corta', gomme: 'lisce' }, posto: [8.35, 7.0, 0, 130], bravura: .06, mano: [[2.4, 2.45, 2.5], [.08, .46, 2.1]], chi: 'Ingegnere. Ha misurato tutto, tranne i muri', battere: 'Vicino a lui la VX-0 non si prende. Oltre il setto di cemento la sua onda muore: è lì che lo passi.',
    dice: { prima: 'Ho simulato questa gara undicimila volte. Tu non arrivi mai primo.', via: ['Acquisizione segnale: cento per cento.', 'Procedo.'], passa: ['Come previsto.', 'Margine nella tolleranza.', 'La fisica è dalla mia parte.'], passato: ['Anomalia. Verifico.', 'Quel muro non era nel modello.', 'Attenuazione… inaccettabile.'], vince: 'Undicimila e uno.', perde: 'Interessante. Prendi il prototipo: io ho dei dati da rivedere.' },
  },
  gianfranco: {
    n: 'Gianfranco «Champagne»', casa: 'villetta', macchina: 'dorata', pezzi: { motore: 'spinto', gomme: 'lisce' }, posto: [8.6, 4.5, 0, 60], bravura: -.03, osa: .35, mano: [[.9, .07, .11], [.72, .64, .55]], chi: 'Rampollo, playboy, terzo in tutto ma con stile', battere: 'La Dorata è la più veloce sul piano, e la peggiore sugli scalini. Con una macchina stabile, è lì che la lasci indietro.',
    dice: { prima: 'Tesoro, quella macchinina costa come la tua casa. Non graffiarla.', via: ['Cin cin!', 'Guardate e imparate!'], passa: ['Ci vediamo al bar.', 'Scusa, ho un appuntamento.', 'Bella la tua. È di plastica?'], passato: ['Ehi! La carrozzeria!', 'Chi ha messo degli scalini nelle scale?', 'Non vale, ero al telefono.'], vince: 'Offro io da bere. Tu asciuga il pavimento.', perde: 'Tienila. Tanto stava male col divano.' },
  },
  armando: {
    n: 'Zio Armando', casa: 'casale', macchina: 'mulo', pezzi: { motore: 'schermato', gomme: 'tasselli', antenna: 'lunga' }, posto: [12.7, 7.2, 0, 215], bravura: .08, mano: [[1.4, .33, .17], [.72, .64, .55]], chi: 'Contadino. Il trattore lo guida da quando aveva sei anni', battere: 'Sullo sterrato è a casa sua, sul cotto pattina. Con le gomme giuste, in cucina lo riprendi.',
    dice: { prima: 'Qui l’asfalto non è mai arrivato. E si sta benissimo.', via: ['Su, bella, su!', 'Forza, che si mangia all’una!'], passa: ['La terra bisogna conoscerla.', 'Occhio alla pozza!', 'Con quelle gomme lì vai a ballare?'], passato: ['Ma che, voli?', 'Boia, il cotto è bagnato!', 'Te lo do io il liscio.'], vince: 'Torna in primavera, che il fango è più duro.', perde: 'Prendi il Mulo. Mangia poco e non si lamenta.' },
  },
  oscar: {
    n: 'Oscar', casa: 'cantiere', macchina: 'ruspa', pezzi: { motore: 'spinto', radio: 'bassa', antenna: 'lunga' }, posto: [5.65, 2.45, 0, 130], bravura: .13, mano: [[1, 1, 1], [.72, .82, .55]], chi: 'Capocantiere. Consegna sempre a settembre, non dice di quale anno', battere: 'Ha lasciato i mattoni sulle porte: lui li sposta, tu li schivi. Ma la ruspetta è lenta, e sui dritti la passi: basta che il cemento armato non ti spenga.',
    dice: { prima: 'Senza casco non si entra. E tu sei piccolo, ma le regole sono regole.', via: ['Attenzione, mezzi in manovra!', 'Si lavora!'], passa: ['Permesso, sto spostando.', 'Quello non era portante. Credo.', 'Lascia, faccio io.'], passato: ['Ehi, i limiti di cantiere!', 'Piano, che la gettata è fresca!', 'Vai, vai. Tanto poi c’è il muro.'], vince: 'Per oggi basta. Domani si demolisce.', perde: 'La Ruspetta è tua. Le bolle le firmo io.' },
  },
  greta: {
    n: 'Greta', casa: 'baita', macchina: 'slalom', pezzi: { motore: 'spinto', gomme: 'chiodi', radio: 'alta' }, posto: [11.2, 4.3, 0, 295], bravura: .12, mano: [[.75, .05, .05], [1.27, 2.1, 2.9]], chi: 'Ex sciatrice. Dodici ossa rotte, nessuna gara persa sul ghiaccio', battere: 'Fuori, sulla neve, è imprendibile. Dentro, fra tappeti e muri, la sua radio e le sue gomme la tradiscono.',
    dice: { prima: 'La neve non perdona. Io nemmeno.', via: ['Hop!', 'Peso avanti!'], passa: ['Troppo freno.', 'La curva comincia prima.', 'Linea pulita, vedi?'], passato: ['Bel passaggio. Non rifarlo.', 'Tappeti… odio i tappeti.', 'Fuori ti riprendo.'], vince: 'Torna quando sai cadere.', perde: 'Hai tenuto la linea. La Slalom è tua, trattala con la sciolina.' },
  },
  custode: {
    n: 'Il Custode', casa: 'villa', macchina: 'carro', pezzi: { motore: 'spinto', radio: 'bassa', antenna: 'lunga', telaio: 'zavorra' }, posto: [7.2, 4.7, 0, 200], bravura: .03, osa: 1, musica: 'villa', mano: [[.07, .07, .09], [1.27, 2.1, 2.9]], chi: 'Nessuno ricorda di averlo assunto', battere: 'Il Carro non ha difetti da sfruttare. In cantina il segnale quasi sparisce: ti serve un assetto completo e il posto giusto.',
    dice: { prima: 'Buonasera. La stavamo aspettando.', via: ['Prego. Dopo di lei.', 'Le candele durano poco.'], passa: ['Conosco una strada.', 'Attento al terzo gradino.', 'Non si volti.'], passato: ['Notevole.', 'La casa se ne ricorderà.', 'La cantina è lunga, signore.'], vince: 'Resti pure per la notte. Restano tutti.', perde: 'Le chiavi sono sue. Io… avevo finito.' },
  },
};
for (const id in BOSS) BOSS[id].id = id;
