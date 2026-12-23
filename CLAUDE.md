# Battiscopa, Gran Premio di casa

Gioco di corse nel browser: sei macchinine radiocomandate in un appartamento. WebGPU scritto a mano, fisica e suoni propri, nessuna dipendenza. `game/` è già il gioco, non c'è un build. Comandi del giocatore e panoramica dei file sono in `README.md`.

## Regole

- In `game/` niente librerie, framework, TypeScript, bundler o minificazione: moduli ES serviti così come sono.
- Il gioco non chiama altri siti. Solo file propri con percorsi relativi: online sta sotto `/battiscopa/`, quindi un percorso che inizia con `/` si rompe. Immagini solo JPEG, PNG o WebP.
- Interfaccia, commenti e messaggi in italiano. Nei commenti del codice niente accenti, nei testi a schermo sì.
- Il codice è denso, con righe fino a 1.400 caratteri. Fai modifiche mirate, non riformattare i file.
- Solo risorse CC0, marchi e squadre inventati. Ogni risorsa nuova va in `CREDITS.md`.

## Comandi

| Cosa | Comando |
|---|---|
| Avviare il gioco | `cd game && python3 -m http.server 8000`, poi http://localhost:8000 |
| Controllare la sintassi | `sh tools_dev/check.sh` |
| Correre una gara senza grafica (circa 3 s) | `node tools_dev/race.mjs <livello 0-2> <giri> <seme>` |
| Misurare quanto è guidabile (circa 25 s) | `node tools_dev/human.mjs` |
| Controllare fisica e derapata | `node tools_dev/phys.mjs`, `node tools_dev/drift.mjs` |
| Controllare che la pista non tocchi i mobili | `node tools_dev/line.mjs` |
| Giocare e fotografare il gioco vero | `python3 tools_dev/play.py /tmp/x_ 960 540 act:gara act:via sim:8 foto:uno:6` |
| Simulare i controller | `python3 tools_dev/play.py /tmp/x_ 1280 720 file:tools_dev/pad_test.js` |

`play.py`, `shot.py` e `audio.py` vogliono `playwright` e Chrome. Senza scheda grafica un fotogramma a 960×540 costa 5-20 secondi: usa pochi fotogrammi. `CHROME=percorso` sceglie il browser, `SCHEDA=1` usa la scheda vera. Su macOS non sono mai stati provati.

Nel gioco: T mostra i tempi della scheda passata per passata, G fa guidare il computer, M spegne l'audio.

## Un fotogramma

`tick()` in `main.js`:

1. `input.js` unisce tastiera, controller e dita; `assist.js` corregge lo sterzo.
2. `Game.update(dt)` avanza la fisica a passi di 1/240 s e accoda gli eventi in `G.ev`.
3. `events()` in `main.js` e `event()` in `sound.js` li consumano. Un evento nuovo va gestito in entrambi.
4. `Stage.update()` trasforma lo stato in pezzi da disegnare, ombre di contatto, fari e segni sul pavimento.
5. `Camera` sceglie l'inquadratura, `Renderer.frame()` disegna. Gli effetti si agganciano con `prepare`, `shadow`, `mirror`, `first`, `draw`, `blend` in `R.parts`.

Dove si regola:

- velocità, avversari e aiuto per livello: `PACE` in `game.js`
- motore, gomme, sospensioni: `TUNE` in `physics.js`
- percorso, zone, pile: `LINE`, `ZONES`, `PICKUPS` in `track.js`
- oggetti sparsi: `LAYOUT` in `game.js`
- livelli di dettaglio: `LEVELS` in `main.js`
- riprese: `VIEWS` e `SHOTS` in `camera.js`
- casa: `arch.py` (muri), `furn.py` (mobili), `MATS` in `kit.py` (materiali)

## Convenzioni

- Metri. X verso est, Y verso nord, Z in alto. Con `yaw` 0 la macchinina guarda verso +Y e la sua destra è +X.
- Lo scarto laterale `d` è positivo a destra. Ruote: davanti destra, davanti sinistra, dietro destra, dietro sinistra.
- Terreni in `ground().k`: 0 parquet, 1 marmette, 2 tappeto, 3 rampa, 4 tavolino.
- La luce salvata è irradianza diviso π. Il sole diretto non c'è dentro: lo calcola il gioco.
- Profondità invertita: vicino .012, lontano infinito, confronto `greater`, pulizia a 0. Le mappe del sole usano invece `less`.
- Chi si muove scrive alpha 0 e la propria velocità nel secondo target. Senza, l'accumulo nel tempo lascia scie.

## Trappole

- `node --check` non legge i moduli ES e non segnala niente. Vale solo `check.sh`.
- Un `//` a metà di una riga lunga commenta tutto il resto: il gioco si è già bloccato al caricamento per questo.
- L'oggetto `Car` è condiviso fra `physics.js`, `game.js` e `stage.js`. Prima di aggiungere un campo cercane il nome in tutto `src/`: un doppio `dr` aveva falsato la fisica.
- `FRAME` (160 float) si scrive in `frameData()` di `renderer.js` e si legge in `wgsl_common.js`. Vanno cambiati insieme.
- Oltre questi limiti gli elementi spariscono senza errore: 420 copie di oggetti, 48 ombre di contatto, 8 fari, 260 sbuffi.
- Il gioco legge i `.bin.json`, non i `.bin`.
- I millisecondi della scheda non dicono quanto margine resta, perché a basso carico la scheda rallenta da sola. `adapt()` si basa sui fotogrammi in ritardo.
- I record contano solo se guida una persona. Se cambi il formato salvato, cambia `KEY` in `main.js`.
- `navigator.getGamepads()` può lanciare un'eccezione dentro un riquadro: sempre in `try/catch`.
- Rampa, tavolino e tappeti sono descritti due volte: `track.js` per la fisica, `furn.py` per il disegno.
- Se cambi la pianta aggiorna anche `arch_boxes.py` (urti), `PROBES` in `renderer.js` (riflessi) e `walls` in `ui.js` (mappa).

## Rifare i dati (`pipeline/`)

Serve prima `assets_src/`, che non è nel repository: `fetch.py` scarica circa 650 MB. Anche `build/`, `tools/`, `work/` e i `.bin` restano fuori da git. L'ambiente è descritto in `README.md`.

| Hai cambiato | Rilancia, in ordine |
|---|---|
| casa, mobili, materiali | `house`, `export`, `textures`, `bake`, `pack`, `collide`, `impacchetta` |
| percorso | niente per provarlo; per spostare frecce e croci di nastro `node tools_dev/dump_line.mjs`, poi come sopra |
| macchinina (`car.py`) | `car`, `packdyn`, `impacchetta` |
| oggetti mobili (`props.py`) | `props`, `packdyn`, `impacchetta` |
| livree, tappeti, pavimenti | solo `liveries`, `rugs` o `floors` |

- Per le prove `bake.py 48 3` (2-3 minuti su due core), per la versione buona `bake.py 256 4` (oltre 10 minuti).
- La luce è legata alla geometria: dopo `export` non usare un `bake` vecchio.
- Se `house` fallisce, in `build/` resta la scena vecchia e i passi dopo la usano senza avvisare. Leggi l'uscita di ogni passo.

## Prima di dire che è finito

1. `check.sh` non stampa niente.
2. `race.mjs` ai tre livelli: arrivano tutte e sei. Uno o due rientri in pista per gara sono normali, di più no.
3. Se hai toccato la guida, confronta `human.mjs` prima e dopo.
4. Se hai toccato l'immagine, guarda le foto di `play.py` in almeno due stanze.
5. Se hai toccato il disegno, controlla i tempi con T su una scheda vera. Riferimento: Mac con Chrome, 60 fotogrammi al secondo, 10-13 ms a 2139×1122.
6. Di' cosa non hai provato. Al 23 dicembre 2026 mancano Safari, Firefox, telefoni, un pad Xbox fisico e i suoni a orecchio.

## Versioni online

La versione principale è su GitHub Pages: https://luiso1979.github.io/battiscopa/

- Ogni push su `main` che tocca `game/` o il workflow va online da solo (`.github/workflows/pages.yml`). Fai prima i controlli qui sopra.
- Viene pubblicata tutta la cartella `game/`, compresa `game/test/`. Non metterci niente che non debba essere pubblico.
- Chi gioca scarica i `.bin.json`: se hai rifatto i dati, vanno nel commit insieme al codice che li usa.

Esiste anche una copia su claude.ai, l'artifact «Battiscopa, Gran Premio di casa». Aggiornala solo se te lo chiedono, senza crearne un'altra. Lì valgono limiti in più: 256 file, 32 MiB a file, 64 MiB per invio, niente `.bin`, niente richieste ad altri siti.
