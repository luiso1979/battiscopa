# Battiscopa, Gran Premio di casa

Macchinine radiocomandate che corrono dentro case vere. Gira nel browser con WebGPU, senza motore, senza librerie, senza passaggi di compilazione: `game/` è già il gioco.

## Le case

| Casa | Che cosa ha di suo |
|---|---|
| Appartamento | Il tavolino da saltare e il divano sotto cui passare |
| Loft | Un'ex officina: rettilinei lunghi e il salto dal soppalco al divano, che fa da scorciatoia |
| Cantiere | Muri sfondati, e tutto ciò che è leggero resta dove lo spingi |
| Villetta del playboy | Due piani: su per la rampa di libri e assi, giù saltando i gradini o piano sui cuscini |
| Casale | Dallo sterrato dell'aia al buio della dispensa, con le gomme ancora sporche |
| Baita di Natale | Di notte coi fari: attorno all'albero (o sotto, trenino permettendo) e fuori sulla terrazza ghiacciata |
| Villa stregata | Ragnatele che frenano, una libreria girevole che ogni tanto si apre, la cantina; all'ultimo giro si spengono tutte le candele |

## Il segnale

La macchinina va forte dove arriva il segnale del telecomando. Prima della gara scegli dove metterti nella casa: la pianta si illumina dove il segnale arriva e resta buia dove no. Cala con la distanza e con i muri, e ogni materiale lo ferma a modo suo: cartongesso, legno, mattoni, cemento armato. Le frequenze basse passano meglio i muri ma non danno mai il massimo, quelle alte il contrario. I comandi arrivano sempre subito: cambia solo quanto puoi correre. Dove il segnale si perde la macchinina va a meno di metà della sua velocità, quindi il posto conta quanto la guida. Il segnalino si muove libero per la casa, anche attraverso i muri: dove non ci si può mettere diventa rosso e dice perché, e un filo lo lega al posto buono più vicino.

## La strada

Il percorso è segnato sul pavimento con il nastro: righe bianche ai lati, cordoli bianchi e rossi e frecce nelle curve, cartelli che si piegano se li prendi. In alto una freccia annuncia la prossima curva, e diventa rossa se ci stai arrivando troppo forte. In Opzioni si spegne tutto con «Percorso segnato».

## Banco da lavoro e campionato

Sul banco si cambiano macchina, motore, telaio, gomme, antenna e radio. Ogni pezzo dà qualcosa e toglie qualcosa, e il foglio accanto dice che cosa cambia. La livrea è solo bellezza.

Si comincia piano. Il motore di serie va adagio e perdona quasi tutto; quello schermato corre di più, porta il segnale lontano ma scoda; quello spinto fa quasi una volta e mezza la velocità di serie, ma scappa di mano e disturba la radio. Il telaio zavorrato calma la macchina e la frena, quello alleggerito fa il contrario. Due pezzi opposti si aiutano solo a metà: un pregio riduce il difetto di un altro, non lo cancella. Così nessun assetto va bene dappertutto, e ogni casa chiede il suo.

Il campionato attraversa le sette case. In ognuna: il giro di casa, un secondo percorso con passaggi aperti o chiusi, una sfida a tempo da un posto obbligato, e il padrone di casa. Chi lo batte si prende la sua macchinina e apre la casa dopo. Di capitolo in capitolo gli avversari guidano meglio, montano i pezzi giusti per la casa e usano le pile al momento giusto; ogni padrone di casa ha il suo potere preferito. I padroni di casa sono persone, viste dall'altezza di una macchinina: ciabatte, stivali, vestaglia. Anche tu sei in casa, dove hai scelto di metterti, e una mano gigante posa la macchinina in griglia. I progressi restano su quel computer. In gara libera le case sono tutte aperte; in Opzioni, «Garage: tutto aperto» dà subito tutti i pezzi.

## Le pile sulla pista

Si raccolgono passandoci sopra, una alla volta, e fanno male davvero: chi viene colpito fa un giro su se stesso senza presa e perde il turbo.

| Pila | Che cosa fa |
|---|---|
| Pila carica | Un secondo e mezzo di turbo, e chi tocchi va in testacoda |
| Pallina matta | Parte verso chi hai davanti: se lo prende, testacoda. Poi rimbalza per la stanza |
| Biglie | Dodici, dietro di te: chi ci passa sopra va in testacoda |
| Goccio di latte | Una pozza dietro di te: bagna le gomme, e per un po' non si curva |
| Interferenza | Toglie quasi tutto il segnale a chi hai davanti, per quasi tre secondi. Nei duelli all'avversario, ovunque sia |

Se sei indietro escono più spesso turbo e interferenza, se sei davanti biglie e latte.

## Programma per Windows, Mac e Linux

Nel browser si gioca su https://luiso1979.github.io/battiscopa/ senza installare niente. Chi preferisce un programma trova i pacchetti pronti nella [pagina delle versioni](https://github.com/luiso1979/battiscopa/releases/latest). Dentro c'è lo stesso gioco del sito, a schermo intero e senza browser attorno. Alla prima apertura il computer protesta, perché il programma non è firmato con un certificato a pagamento: che cosa premere è scritto accanto ai file.

Su Windows e Linux il programma si aggiorna da solo: scarica la versione nuova mentre giochi e la installa quando esci, o subito dal bottone nel menu. Su Mac avvisa e apre la pagina da cui scaricarla, perché lì si aggiornano da soli soltanto i programmi firmati con un certificato di Apple. Lo stesso vale su Windows per chi usa lo `.zip`. Il programma parla solo con GitHub, e solo per questo.

F11 (su Mac Ctrl+Cmd+F) passa dallo schermo intero alla finestra, e la volta dopo il programma se lo ricorda. «Esci dal gioco» è in fondo al menu e si preme anche dal controller. I progressi del programma e quelli del browser sono separati.

Per giocare dal televisore con Moonlight: in Sunshine aggiungi un'applicazione con il comando `C:\Users\<nome>\AppData\Local\Programs\battiscopa\Battiscopa.exe`. Lo stesso comando con `--esci` in fondo chiude il gioco: va bene come comando da eseguire quando la sessione finisce.

Una versione nuova la costruisce GitHub (`.github/workflows/desktop.yml`): crea i pacchetti su Windows, Mac e Linux, li installa, controlla che il gioco parta, li pubblica e prova che chi ha la versione di prima si aggiorni davvero. Basta un'etichetta:

```
git tag v0.3.0 && git push origin v0.3.0
```

Oppure dal sito: Actions, «Programma desktop», «Run workflow» e il numero di versione. Senza numero costruisce e prova, ma non pubblica: quei pacchetti si chiamano 0.0.0 e non si aggiornano da soli.

La cornice è Electron e sta in `desktop/`, l'unica cartella con delle dipendenze. Per aprirla senza fare i pacchetti, con Node 22.12 o più recente: `cd desktop && npm install && npm start`.

## Provarlo in locale

```
cd game && python3 -m http.server 8000
```

Poi http://localhost:8000 con Chrome o Edge aggiornati, Safari 26, Firefox recente. Serve `localhost` o https: WebGPU non parte da `file://`.

## Comandi

| | Tastiera | PlayStation | Xbox |
|---|---|---|---|
| Gas, freno e retromarcia | ↑ ↓ (W S) | R2, L2 | RT, LT |
| Sterzo | ← → (A D) | levetta sinistra o croce | levetta sinistra o croce |
| Freno a mano, derapata | Spazio | R1 o ○ | RB o B |
| Usa l'oggetto | Maiusc | L1 o □ | LB o X |
| Visuale, guarda dietro | C, V | △, R3 | Y, R3 |
| Rimetti in pista | R | Share | View |
| Pausa | Esc | Options | Menu |

**Nei menu** la croce si sposta da un bottone all'altro, ✕ (A su Xbox) sceglie, ○ (B) torna indietro, Options (Menu) va avanti. Le altre scorciatoie sono disegnate accanto a ciò che fanno: □ (X) apre il banco da lavoro, i dorsali cambiano macchinina, i grilletti avversari o livrea.

**Dove scegli il posto** la levetta sinistra muove l'omino e la croce i bottoni. △ (Y) passa all'altro piano, e ci si arriva anche camminando oltre il bordo della pianta; L1 e R1 cambiano frequenza. Con la tastiera: frecce, E e F. In streaming un controller PlayStation si presenta quasi sempre come Xbox: i simboli giusti si scelgono in Opzioni.

**In due**, a schermo diviso (sopra e sotto o affiancati): con due controller uno a testa, con uno solo l'altro usa la tastiera, senza controller si divide la tastiera.

| In due sulla tastiera | Chi sta a sinistra | Chi sta a destra |
|---|---|---|
| Gas, freno, sterzo | W S A D | frecce |
| Derapata, usa l'oggetto | Spazio, Maiusc | Maiusc destro, Invio |
| Visuale, guarda dietro, rimetti | C, V, R | `.` `,` Canc |

Grilletti e levetta sono analogici, il controller vibra (dove il browser lo permette; forte, leggera o niente si sceglie in Opzioni), e se si scollega la gara va in pausa.

Dalla pausa si può fare una foto: la gara si ferma e si gira attorno alla macchinina a piena risoluzione. Altri tasti: M spegne l'audio, G fa guidare il computer al posto tuo, T accende il pannello per sviluppatori.

Quel pannello si accende anche da Opzioni, «Sviluppatore»: fotogrammi al secondo, tempi del processore e della scheda grafica, risoluzione, scatti con l'ora e il punto della pista, errori, record e ultime gare. «Copia la diagnosi» mette tutto in un testo da incollare in un messaggio.

## Dentro `game/src`

- `renderer.js`, `wgsl_*.js`: il disegno. Luce rimbalzata precalcolata, sole e ombre in tempo reale, riflessi del pavimento, accumulo nel tempo con risoluzione che segue la scheda grafica, sfocatura, mosso, pellicola.
- `fx.js`: pelo dei tappeti, pulviscolo, raggi di sole, fiamme, segni delle gomme, del latte e del fango.
- `dynamic.js`, `carpose.js`, `stage.js`: macchinine e oggetti che si muovono.
- `physics.js`, `world.js`, `suoli.js`: fisica a 240 passi al secondo, quattro sospensioni e quattro gomme vere, urti contro un campo di distanze della casa, presa e rumore di ogni pavimento.
- `game.js`, `track.js`, `assist.js`: gara, avversari, oggetti, percorso, aiuto allo sterzo.
- `strada.js`, `cartello.js`: il percorso segnato sul pavimento, l'elenco delle curve e i cartelli.
- `mappe.js`, `mappe/*.js`: le case. Percorso, scorciatoie, oggetti sparsi, riprese e tutto ciò che cambia da una all'altra.
- `assetti.js`: tutti i numeri di segnale, frequenze, pezzi e macchine. `segnale.js` li applica ai muri della casa, `posti.js` dice dove si può stare in piedi.
- `posto.js`, `banco.js`: le schermate «Dove ti metti?» e banco da lavoro.
- `giri.js`, `campionato.js`, `boss.js`: gli altri percorsi di ogni casa, tappe e premi, i sette padroni di casa.
- `prof.js`: il pannello per sviluppatori e la diagnosi.
- `input.js`, `sound.js`, `ui.js`, `camera.js`, `main.js`: comandi, suoni e musica, schermate, operatore, ciclo principale.

## Rifare le case (`pipeline/`)

Python 3.13 con `bpy` 5.2, `xatlas`, `numpy`, `pillow`, `opencv-python`, `pycairo`; Embree 4 e Open Image Denoise 2 in `tools/embree` e `tools/oidn`. Provata su Linux.

`python3 fetch.py` scarica in `assets_src/` quello che serve all'appartamento e alle macchinine (circa 650 MB), `python3 fetch.py loft cantiere villetta casale baita villa` quello delle altre case (`elenchi.py`), `python3 fetch.py persone` i corpi e le stoffe. I programmi C++ in `pipeline/native` si compilano con la riga scritta in cima a ciascuno.

Una casa è un modulo in `pipeline/case/`: la costruisce con i pezzi di `stanze.py` e `kit.py`, che annotano da soli urti, superfici, finestre e lampade. Poi:

```
bash pipeline/run.sh loft house export textures cose "bake 48 2" pack collide
```

`bake 48 2` è la luce di prova (un paio di minuti su due core), `bake 192 3` quella buona (circa dieci). `disegni.py <casa>` fa tappeti e cielo, `manifesti.py` i poster della villetta, `natale.py` rametti, carte da regalo e cielo della baita, `stregata.py` carte da parati e ritratti della villa, `suoni.py` e `musica.py` ritagliano registrazioni e brani (`fetch.py suoni` li scarica), `impacchetta.py` scrive quanto pesa ogni casa, `crediti.py` aggiorna l'elenco delle risorse in `CREDITS.md`.

Macchinine e oggetti comuni: `car.py`, `liveries.py`, `props.py`, `packdyn.py`. Macchinine dei boss: `carrozza.py`, `macchine.py`, `ruote.py`, `vernici.py`, `packauto.py`. Banco da lavoro: `banco.py`. Piante: `piante.py`. Persone: `corpo.py` (corpi di MakeHuman in posa), `cucito.py` (vestiti lasciati cadere con la stoffa simulata di Blender), `scarpe.py`, `tessuti.py`, `persone.py` (chi sono), `packgente.py`. Appartamento: anche `cielo.py`, `books_atlas.py`, `floors.py`, `rugs.py`.

Cosa rilanciare dopo ogni tipo di modifica è scritto in `CLAUDE.md`.

## Prove (`tools_dev/`)

`race.mjs <casa>` corre gare intere senza grafica; `human.mjs <casa> [pezzi]` guida con riflessi umani e conta gli urti; `cam.mjs <casa>` cerca i punti in cui la telecamera resta schiacciata; `play.py` gioca il gioco vero in un Chrome senza finestra e fa le foto (serve `playwright`); `pad_test.js` simula i controller, `menu_test.js` controlla che ogni schermata si usi col solo controller; `audio.py` registra il suono. Per il bilanciamento: `universali.mjs` prova ogni macchina con ogni pezzo in ogni casa e dice se una combinazione va bene dappertutto, `bilancio.mjs` lo fa casa per casa, `vero.mjs` li controlla con la fisica vera, `storia.mjs` corre tutto il campionato con un guidatore simulato, `duelli.mjs` fa correre i boss, `sfide.mjs` calcola i tempi da battere.
