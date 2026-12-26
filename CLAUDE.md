# Battiscopa, Gran Premio di casa

Gioco di corse nel browser: macchinine radiocomandate dentro case vere, una mappa per casa. WebGPU scritto a mano, fisica propria, suoni registrati, nessuna dipendenza. `game/` è già il gioco, non c'è un build. `desktop/` è la cornice Electron che lo chiude in un programma per Windows, Mac e Linux. Comandi del giocatore e panoramica dei file sono in `README.md`.

## Regole

- In `game/` niente librerie, framework, TypeScript, bundler o minificazione: moduli ES serviti così come sono.
- `npm` e dipendenze stanno solo in `desktop/`. Il gioco capisce di essere nel programma da `window.programma` (`versione`, `esci()`, `pieno()`, `aggiorna()`, `copia(testo)`, `novita(f)`): nel sito non c'è, e tutto deve funzionare anche senza.
- Il gioco non chiama altri siti. Solo file propri con percorsi relativi: online sta sotto `/battiscopa/`, quindi un percorso che inizia con `/` si rompe. Immagini solo JPEG, PNG o WebP, suoni solo MP3.
- Interfaccia, commenti e messaggi in italiano. Nei commenti del codice niente accenti, nei testi a schermo sì.
- Il codice è denso, con righe fino a 1.400 caratteri. Fai modifiche mirate, non riformattare i file.
- Solo risorse CC0, marchi e squadre inventati. Ogni risorsa nuova va in `CREDITS.md`.

## Comandi

| Cosa | Comando |
|---|---|
| Avviare il gioco | `cd game && python3 -m http.server 8000`, poi http://localhost:8000 |
| Controllare la sintassi | `sh tools_dev/check.sh` |
| Correre una gara senza grafica (2-5 s) | `node tools_dev/race.mjs <casa> <livello 0-2> <giri> <seme>` |
| Misurare quanto è guidabile (circa 25 s) | `node tools_dev/human.mjs <casa> [pezzi, es. motore:spinto,telaio:zavorra] [breve o nuovo]` (`breve`: i tre livelli; `nuovo`: idem, ma chi gioca per la prima volta) |
| Cercare i punti in cui la telecamera resta schiacciata | `node tools_dev/cam.mjs <casa> [scorciatoia]` |
| Controllare fisica e derapata | `node tools_dev/phys.mjs`, `node tools_dev/drift.mjs` |
| Controllare che la pista non tocchi i mobili | `node tools_dev/line.mjs <casa>` |
| Correre tutti i giri di una casa, anche i secondi e i contromano | `node tools_dev/giri.mjs [case] [livelli] [motore di tutti]` |
| Misurare le salite: quanto ci mette chi riparte da fermo (10 s) | `node tools_dev/salite.mjs [case]` |
| Vedere dove e perché le macchine vengono rimesse in pista | `node tools_dev/rimessi.mjs <casa[:giro]> [livello] [gare] [motore] [tutto]` |
| Provare ogni assetto in ogni posto (modello veloce, 5-10 s a casa) | `node tools_dev/bilancio.mjs [case]` |
| Controllare che nessuna combinazione di macchina e pezzi vada bene dappertutto (20 s) | `node tools_dev/universali.mjs [passo] [prove.json]` |
| Correre tutta la storia con un guidatore simulato: quante volte si passa ogni tappa (10 min) | `node tools_dev/storia.mjs <livello> <gare> [case]` |
| Vedere quanto sono battibili i boss | `node tools_dev/duelli.mjs tutti <livello> <gare>`, uno solo con `duello.mjs` |
| Ricalcolare i tempi delle sfide | `node tools_dev/sfide.mjs [case]`, poi copiarli in `campionato.js` |
| Guardare una persona senza aprire il gioco | `cd pipeline && python3 provagente.py foto.jpg <nome> tutta,terra,piedi,testa 14` |
| Abbozzare un giro nuovo e lisciarlo | `python3 tools_dev/linea.py <casa> <quota> foto.png "x,y x,y ..."` |
| Giocare e fotografare il gioco vero | `python3 tools_dev/play.py /tmp/x_ 960 540 casa:loft act:gara act:mappa=loft act:via sim:8 foto:uno:6` |
| Fotografare un punto qualsiasi di una casa | `python3 tools_dev/play.py /tmp/x_ 960 540 casa:loft giro:x,y,z,verso x,y,z,campo:nome:3` |
| Suonare una gara in un file e misurarla (15 s) | `python3 tools_dev/audio.py <casa> <secondi> [rumori] [musica]` → `work/gara_<casa>.wav` |
| Simulare i controller | `python3 tools_dev/play.py /tmp/x_ 1280 720 file:tools_dev/pad_test.js` |
| Controllare che ogni schermata si usi col solo controller (un minuto) | `python3 tools_dev/play.py /tmp/x_ 1280 720 file:tools_dev/menu_test.js`: deve finire con «tutto a posto» |
| Aprire il programma desktop | `cd desktop && npm install && npm start` (in finestra: `npm start -- --finestra`) |
| Controllarlo senza scheda grafica (un minuto, foto e `prova.json` nella cartella) | `cd desktop && npx electron . --prova=/tmp/prova`, su Linux senza schermo con `xvfb-run -a` davanti |
| Costruire i pacchetti del proprio sistema in `desktop/dist/` | `cd desktop && npm run pacchetti` |

`play.py`, `shot.py` e `audio.py` vogliono `playwright` e Chrome. Senza scheda grafica un fotogramma a 960×540 costa 5-20 secondi: usa pochi fotogrammi. `CHROME=percorso` sceglie il browser, `SCHEDA=1` usa la scheda vera. Su macOS non sono mai stati provati.

Nel gioco: T (o Opzioni, «Sviluppatore») apre il pannello con fotogrammi, tempi, scatti ed errori, «Copia la diagnosi» lo mette in un testo. G fa guidare il computer, M spegne l'audio.

## Un fotogramma

`tick()` in `main.js`:

1. `input.js` unisce tastiera, controller e dita e dà i comandi di ogni giocatore (`read(dt, p)`); `assist.js` corregge lo sterzo.
2. `Game.update(dt)` avanza la fisica a passi di 1/240 s e accoda gli eventi in `G.ev`.
3. `events()` in `main.js` e `event()` in `sound.js` li consumano. Un evento nuovo va gestito in entrambi.
4. `Stage.update()` ed `Effects.tick()` fanno una volta sola ciò che riguarda tutti: posizioni interpolate, segni, sbuffi.
5. `ripresa()` sceglie l'inquadratura di ogni giocatore. `draw()` ripete per ogni vista `Stage.scena(v)` (pezzi, ombre di contatto, fari) e `Renderer.frame()`. Gli effetti si agganciano con `prepare`, `shadow`, `mirror`, `first`, `draw`, `blend` in `R.parts`.

Dove si regola:

- **segnale, muri, frequenze, pezzi, macchine: solo `assetti.js`**. Dopo una modifica rilancia `universali.mjs`: nessun assetto deve restare entro il 6% dal migliore in tutte le case. Ogni pezzo ha un pregio e un difetto di peso simile, e in `scheda()` due effetti opposti non si annullano (`ATTRITO`)
- poteri delle pile: quanto fanno male in `POTERI` (`game.js`), il testacoda in `physics.js` (`testa`), quando li usano gli avversari in `conviene()`; `interferenza` sta in `assetti.js`
- difficoltà della storia: `grinta` va da 0 a 1 dal primo all'ultimo capitolo e regola bravura (`cresce`), attese (`fretta`), astuzia e quanti avversari hanno l'assetto migliore per quella casa (`forti` in `PACE`, l'assetto è il terzo dei `rivali`). Si controlla con `storia.mjs`: con l'assetto giusto si passa quasi sempre all'inizio e poco più di metà delle volte alla fine, con uno docile sempre meno
- chi sono i boss, dove stanno, quanto sono bravi, che pezzi montano, qual è il loro potere preferito, che cosa dicono, di che colore hanno manica e guanto quando posano la macchinina: `boss.js`; quanto si addolciscono ai livelli bassi: `boss` in `PACE`
- vestiti di chi gioca, primo e secondo giocatore: `TINTE` in `stage.js`
- ordine delle case, premi, sfide e tempi da battere: `campionato.js`
- velocità, avversari e aiuto per livello: `PACE` in `game.js`
- motore e gomme degli avversari: `rivali` di ogni capitolo in `campionato.js`, uno per gara; nelle gare libere il motore è quello di chi gioca. Gli altri loro pezzi: `RIVALI` in `assetti.js`
- strada segnata per terra, curve, cartelli: `strada.js` per dove e quanto, `nastro()` in `wgsl_common.js` per come si vede
- scorciatoie dei menu: in `index.html` `data-t` dà un tasto a un bottone, o alla legenda di un gruppo da scorrere (`b`, `x`, `y`, `start`, `l1`, `r1`), e `data-lr` dà a un gruppo i dorsali (`1`) o i grilletti (`2`). Lo stile le disegna, `tasto()` in `main.js` le esegue: non c'è altro da scrivere. ○ è sempre «indietro», □ il banco da lavoro dove c'è
- vibrazione: i colpi sono gli `shock()` in `main.js`, la forza sta in `shake()` di `input.js`
- motore, gomme, sospensioni: `TUNE` in `physics.js`
- presa, freno, rumore (`rot`, `str`, `tic`), polvere e segni di ogni pavimento: `SUOLI` in `suoli.js`
- volume di motori, urti, fondo, eco e musica: `FORZA` in `sound.js`; che suono fa ogni oggetto: `TOCCO`, lì accanto
- percorso, zone, pile, scorciatoie, oggetti sparsi, riprese del menu: `mappe/<casa>.js`
- livelli di dettaglio: `LEVELS` in `main.js`
- visuali di chi guida: `VIEWS` in `camera.js`
- forma, mobili, materiali e luce di una casa: `pipeline/case/<casa>.py`; pezzi comuni in `stanze.py`, `kit.py`, `furn.py`

## Le case

`mappe.js` elenca i moduli di `mappe/` nell'ordine del menu. `unisci()` mette insieme il modulo scritto a mano e il blocco `info` di `casa.json`, scritto dalla pipeline: se un campo c'è in tutti e due vince il modulo. I campi:

- `linea`: punti `[x, y, z]` del percorso. `limiti`, `stretti`, `rientri`, `zone`, `pile` si danno in metri dalla partenza: li stampa `line.mjs`.
- `rami`: scorciatoie dichiarate, da `da` ad `a`; `prob` è quanto spesso le prende il computer, `vmax` a che velocità, `stretti` come sopra ma in metri dall'inizio del ramo. `da` e `a` devono essere i punti della pista più vicini ai due capi del ramo, altrimenti chi lo imbocca viene rimesso subito sulla pista.
- `muri`: quelli che fermano il segnale, `[materiale, x0, y0, x1, y1, [[da, a] aperture], z0, z1]`. Il lato corto è lo spessore. Materiali: `cartongesso`, `legno`, `mattoni`, `cemento`.
- `posti`: sei posti buoni per il telecomando `[x, y, quota]`, i primi due di chi gioca. `vietato`: rettangoli dove non si sta in piedi. `quotePiani`: i pavimenti su cui si può stare, uno per pianta.
- `giri`: gli altri percorsi. Hanno `linea` o `fa: (M, rovescia) => ...`, e `chiusi: [[modello, x, y, gradi, quota]]` per ciò che sbarra un passaggio (misure in `CHIUSURE`, `giri.js`). `salta` in `rovescia()` cambia un pezzo di giro che al contrario non si passa. `boss`: scorciatoie (`rami`) e oggetti in più (`ingombri`) che esistono solo contro il padrone di casa.
- In `rami`, `serve` è la velocità minima per farcela: il computer la confronta con il segnale che ha lì.
- `oggetti` e `forme`: roba che si muove. `via: 1` vuol dire che il computer ci passa in mezzo spingendo, l'ultimo `1` di un oggetto che è coricato.
- `piani: [bassa, soglia, alta]`: con due piani la luce nell'aria e il foglio dei segni sono doppi, e la soglia decide quale vale.
- `sonde`: stanze per i riflessi. Vale la prima che contiene il punto.
- `notte`, `fiamme`, `palla`, `mobili`, `vita`: fari con ombre, candele e camini, palla a specchi, cose che si muovono da sole, e ciò che succede durante la gara.
- `poggia: true`: le quote degli oggetti partono dal terreno e non da zero.
- `pozze` con `acqua: 1`: schizzi e niente impronte di latte. Lo specchio dell'acqua è un materiale con `specchio=1` alla quota `specchio`.
- `neve: 1` fa nevicare fuori dal rettangolo `sole.fuori`. `raggi: 0` toglie i raggi di sole nell'aria. `vampa`: forza delle fiamme del camino.
- In `mobili`, `passa: 1` è una cosa che si attraversa. In `rami`, `libera(G, u, v)` dice al computer se la scorciatoia è aperta quando ci arriva. `ragnatele`: rallentano e si strappano.
- `notte: { faro, altri }`: forza dei fari di chi gioca e degli altri.
- `suoni`: rumori di fondo, `nome: (x, y, z, G) => quanto` oppure `{ p, r, g }` se escono da un punto. `radi`: `[nome, ogni quanto min, max, quanto]`. I nomi sono quelli di `suoni.py`. `stanza`: eco (`salotto`, `scale`, `chiesa`, `aperto`), quanta lo dice `eco`. `musica`: brano, se diverso dal nome della casa.
- `espo: [min, max]` e `occhio`: fin dove si apre l'occhio e quanto in fretta. `tremola`: quanto balla la luce del secondo lotto.

Aggiungere una casa: modulo in `pipeline/case/`, modulo in `game/src/mappe/`, riga in `mappe.js`, voci in `elenchi.py`, miniatura 480×270 in `game/assets/mappe/<casa>.jpg`.

## Convenzioni

- Metri. X verso est, Y verso nord, Z in alto. Con `yaw` 0 la macchinina guarda verso +Y e la sua destra è +X.
- Lo scarto laterale `d` è positivo a destra. Ruote: davanti destra, davanti sinistra, dietro destra, dietro sinistra.
- Il tipo di pavimento (`ground().k`) è l'indice nella tabella `SUOLI`. La pipeline legge i nomi da quel file: i nuovi vanno in fondo.
- La luce salvata è irradianza diviso π. Il sole diretto non c'è dentro: lo calcola il gioco.
- Profondità invertita: vicino .012, lontano infinito, confronto `greater`, pulizia a 0. Le mappe del sole usano invece `less`.
- Chi si muove scrive alpha 0 e la propria velocità nel secondo target. Senza, l'accumulo nel tempo lascia scie.

## Trappole

- `node --check` non legge i moduli ES e non segnala niente. Vale solo `check.sh`.
- Un `//` a metà di una riga lunga commenta tutto il resto: il gioco si è già bloccato al caricamento per questo.
- L'oggetto `Car` è condiviso fra `physics.js`, `game.js` e `stage.js`. Prima di aggiungere un campo cercane il nome in tutto `src/`: un doppio `dr` aveva falsato la fisica.
- In due ci sono due viste. Ciò che dipende da chi guarda (bersagli, storia, esposizione, sfera di riflessi) sta nell'elenco in fondo a `renderer.js`; un campo nuovo di quel tipo va aggiunto lì.
- I giocatori sono `G.cars[0]` e, in due, `G.cars[1]`: usa `c.human`, non l'indice 0.
- `FRAME` (176 float) si scrive in `frameData()` di `renderer.js` e si legge in `wgsl_common.js`. Vanno cambiati insieme.
- Oltre questi limiti gli elementi spariscono senza errore: 520 copie di oggetti, 48 ombre di contatto, 8 fari, 260 sbuffi.
- Il gioco legge i `.bin.json`, non i `.bin`.
- I millisecondi della scheda non dicono quanto margine resta, perché a basso carico la scheda rallenta da sola. `adapt()` si basa sui fotogrammi in ritardo.
- I record (`best[giro][livello]`, dove giro è `casa` o `casa:b`) contano solo se guida una persona. Se cambi il formato salvato, cambia `KEY` in `main.js`. Se cambi le velocità tanto che i vecchi record non si possono più battere, aumenta `REGOLE`: si azzerano i record e la macchinina torna con i pezzi di serie; quelli vinti restano sul banco.
- Se sposti un premio, `riscuoti()` in `campionato.js` lo dà a chi ha già finito quella tappa.
- Un comando può arrivare dal controller dentro `tick()` e cambiare gara e scena a metà fotogramma: dopo `menu()` si rileggono `this.G` e `this.S`. Un errore nel disegno finisce nella diagnosi e non ferma più il gioco.
- `W.M` è la casa, `G.M` è la casa con il percorso scelto: in gara vale `G.M`.
- Il segnale non deve mai toccare i comandi: cambia solo la punta di velocità, dentro `physics.js`. La curva di spinta è la stessa per tutte le macchine.
- Una macchinina vinta o una livrea vinta va chiesta a `D.auto([...])` prima di mostrarla; finché non è arrivata si vede il Buggy. I posti per le loro foto sono tre.
- La tavolozza dei materiali è un uniform da 256 posti: 0-63 oggetti comuni e casa, 64-127 le macchinine (`TAV`), 128-159 il boss, 160-191 chi gioca. Le stoffe hanno sette strati di foto: quattro del boss, tre di chi gioca (`GENTE`).
- Chi tiene il telecomando sta in `G.gente`: una persona per giocatore, più il boss. I piedi sono solidi, il resto no. Nei menu è vuoto. `Posti` (`posti.js`) tiene chi gioca ad almeno mezzo metro dalla pista e lontano dai piedi degli altri.
- Chi rifà dei bottoni già a schermo passa da `ui.tieni()`: altrimenti chi gioca col controller perde il bottone che aveva scelto. Un'etichetta di tasto è un `::after`, quindi cambiare il testo del bottone non la cancella.
- `navigator.getGamepads()` può lanciare un'eccezione dentro un riquadro: sempre in `try/catch`.
- Nell'appartamento rampa, tavolino e tappeti sono descritti due volte: `mappe/casa.js` per la fisica, `furn.py` per il disegno. Se cambi la pianta aggiorna anche `arch_boxes.py` (urti), `sonde` e `mura`. Nelle altre case ci pensa la pipeline, tranne `mura`.
- Un muro senza spessore lascia passare una riga di sole lungo gli spigoli: chiudi ogni casa con `involucro()`.
- La mappa della luce è una sola pagina 2048×2048: se `export` si ferma, abbassa `lm`, o `LMK` per tutta la casa insieme.
- Con due piani serve `SOLAIO` (la quota a cui comincia quello di sopra): senza, le cose del piano di sopra lasciano urti invisibili in quello di sotto.
- Le cose costruite con `bmesh` a volte escono rovesciate e diventano nere: controlla da che parte guardano le facce.
- `tappeti` vuole la quota vera, anche al piano di sopra.
- Ogni MP3 comincia con un colpetto a 0,05 s: `leggi()` in `sound.js` lo cerca, perché ogni browser sposta l'inizio di qualche millesimo. Un file senza colpetto suona sfasato.
- Per far sentire un suono da una casa o dalla gara: `G.ev.push({ t: 'suono', k: nome, p: [x, y, z], v: forza })`.
- In un modulo di `pipeline/case/` non usare i nomi di `BASE` in `caso.py` (`LUCE`, `RES`, `BUIO`...) per altro: li sostituisci senza volerlo.

## Programma desktop (`desktop/`)

- `main.js` serve `game/` da `app://battiscopa/` e dice lui i tipi dei file (`TIPI`): un'estensione nuova in `game/` va aggiunta lì, altrimenti su Windows può non caricarsi.
- Nei pacchetti entra tutto `game/`, tranne i `.bin`.
- Oltre i 1920×1080 la finestra ingrandisce la pagina in proporzione: le misure dell'interfaccia si decidono a 1920×1080.
- I pacchetti li costruisce GitHub (`.github/workflows/desktop.yml`) con un'etichetta `v0.3.0` o a mano dal sito. Il numero di versione viene da lì: quello in `package.json` resta `0.0.0`, che vuol dire pacchetto di prova e spegne gli aggiornamenti. Ciò che si legge accanto ai file è `versione.md`: prima di pubblicare riscrivi le novità in cima.
- `identity: "-"` nel `package.json` è la firma locale per Mac: senza, macOS dice che il programma è rovinato e non offre «Apri comunque».
- Dopo una modifica `--prova` deve dire `"bene": true` e la foto deve mostrare il menu con la casa dietro. Usa un profilo a parte: i progressi di chi gioca non si toccano.
- Il programma parla solo con GitHub, per gli aggiornamenti (`host-resolver-rules`): Chromium di suo contatta altri siti.
- Si aggiorna con `electron-updater`, che legge i `latest*.yml` pubblicati accanto ai pacchetti: se mancano, nessuno si aggiorna più. Mac e copia dello `.zip` avvisano soltanto. Com'è andato l'ultimo controllo è in `aggiornamenti.txt`, nella cartella dei progressi.
- Dopo la pubblicazione il lavoro «Aggiornamento» installa su Windows e Linux la versione di prima e aspetta che passi da sola a quella nuova. Se diventa rosso, chi gioca è fermo alla vecchia.
- `Battiscopa.exe --esci` chiude il gioco aperto; `--finestra` lo apre in finestra.
- Una versione pubblicata non si cambia: chi ce l'ha già non riscaricherebbe niente. Si pubblica il numero dopo.
- Versioni di Electron bloccate: per aggiornarlo cambia il numero, `npm install`, poi `--prova`. Una versione nuova di Electron è un Chromium nuovo, quindi WebGPU va riprovato.

## Rifare i dati (`pipeline/`)

Serve prima `assets_src/`, che non è nel repository: `fetch.py` scarica circa 650 MB, `fetch.py <case>` altri 2,5 GB in tutto. Anche `build/`, `tools/`, `work/` e i `.bin` restano fuori da git. L'ambiente è descritto in `README.md`.

Ogni passo prende il nome della casa: `bash pipeline/run.sh <casa> <passi>`. Vuole `bash`, non `sh`.

| Hai cambiato | Rilancia, in ordine |
|---|---|
| casa, mobili, materiali | `house export textures "bake 48 2" pack collide`, poi `impacchetta.py` e `crediti.py` |
| oggetti mobili di una casa (`cose()`) | `cose`, poi `impacchetta.py` |
| percorso | niente; nell'appartamento, per spostare frecce e croci di nastro, `node tools_dev/dump_line.mjs casa` e poi come sopra |
| tappeti e cielo di una casa | `disegni.py <casa>` |
| macchinina (`car.py`) | `car`, `packdyn`, `impacchetta` |
| macchinine dei boss, gomme, antenne | `packauto.py [comune o nomi]`, le livree con `vernici.py` |
| livree che si vincono | `livree_premio.py [numeri]`, poi `banco.py tutto buggy_<n>` |
| banco da lavoro | `banco.py tutto [nomi]` |
| persone: corpo, vestiti, scarpe, colori delle stoffe | `persone.py <nome>`, poi `packgente.py <nome>`. La mano gigante è `persone.py mano`, poi `packgente.py io` |
| cancelletti e altre chiusure | `chiusure.py`, poi `packauto.py chiusure` |
| pianta di una casa vista dall'alto | `piante.py <casa> 96 40`, poi `piante_jpg.py` |
| oggetti comuni (`props.py`) | `props`, `packdyn`, `impacchetta` |
| suoni, musica | `suoni.py [comuni o casa]`, `musica.py [brano]`, poi `crediti.py` |
| livree; tappeti e pavimenti dell'appartamento | solo `liveries`, `rugs` o `floors` |
| icona del programma desktop | `icona.py` |

- Per le prove `"bake 48 2"` (1-3 minuti su due core), per la versione buona `"bake 192 3"` (circa 10, l'appartamento con `"bake 256 4"`).
- Un suono nuovo: riga in `suoni.py`, voce in `fonti_suoni.json` (titolo, autore, dove si scarica), licenza CC0 controllata. freesound.org e opengameart.org non vogliono programmi che li scandagliano: `fetch.py suoni` usa le copie su Hugging Face.
- Le persone vogliono `fetch.py persone`. La stoffa si simula una volta sola (3-5 minuti) e resta in `build/stoffe/cuciti/`: finché non cambi corpo o taglio, rifare una persona costa due secondi. Se cambi il colore di una stoffa cancella `build/stoffe/<nome>_*`; quelle disegnate qui le fa `tessuti.py`.
- La luce è legata alla geometria: dopo `export` non usare un `bake` vecchio.
- Se `house` fallisce, in `build/` resta la scena vecchia e i passi dopo la usano senza avvisare. Leggi l'uscita di ogni passo.

## Prima di dire che è finito

1. `check.sh` non stampa niente.
2. `race.mjs` ai tre livelli, nelle case toccate, e `giri.mjs` se hai toccato percorsi o fisica: arrivano tutte e sei. Pochi rientri in pista sono normali; nella villetta di più, perché sugli scalini ci si ribalta apposta.
3. Se hai toccato la guida, confronta `human.mjs` prima e dopo. Se hai toccato `assetti.js` o `boss.js`, rilancia `universali.mjs`, `sfide.mjs` (e copia i tempi) e `storia.mjs`. Se hai toccato i poteri, anche `race.mjs`: fra `colpito` e `lap` il rapporto giusto sta fra uno e due.
4. Se hai toccato l'immagine, guarda le foto di `play.py` in almeno due stanze; se è codice comune, in almeno due case.
5. Se hai toccato le schermate, `menu_test.js` a 1280×720, 1920×1080 e 844×390. Se hai toccato il disegno, controlla i tempi con T su una scheda vera. Riferimento: Mac con Chrome, 60 fotogrammi al secondo, 10-13 ms a 2139×1122.
6. Di' cosa non hai provato. Al 24 dicembre 2026 mancano Safari, Firefox, telefoni, un pad Xbox fisico, e un campionato giocato per intero da una persona: velocità, segnale, boss e sfide sono tarati con un guidatore simulato. La vibrazione forte non l'ha ancora sentita nessuno su un controller vero. L'aggiornamento automatico funziona nelle prove di GitHub su Windows e Linux (dalla 0.2.0 alla 0.3.0). Suoni e musica sono stati scelti e pareggiati con misure e spettrogrammi, mai ascoltati.

## Versioni online

La versione principale è su GitHub Pages: https://luiso1979.github.io/battiscopa/

- Ogni push su `main` che tocca `game/` o il workflow va online da solo (`.github/workflows/pages.yml`). Fai prima i controlli qui sopra.
- Viene pubblicata tutta la cartella `game/`, compresa `game/test/`. Non metterci niente che non debba essere pubblico.
- Chi gioca scarica i `.bin.json`: se hai rifatto i dati, vanno nel commit insieme al codice che li usa.

Esiste anche una copia su claude.ai, l'artifact «Battiscopa, Gran Premio di casa». Aggiornala solo se te lo chiedono, senza crearne un'altra. Lì valgono limiti in più: 256 file, 32 MiB a file, 64 MiB per invio, niente `.bin`, niente richieste ad altri siti.
