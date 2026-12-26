# Lavori difficili

La sessione lavora in `high`. I lavori difficili li fa l'agente `difficile`, che lavora in `xhigh`. Decidi leggendo la richiesta, prima di cominciare.

## Quali sono

| Lavoro | Perché |
|---|---|
| **Equilibrio**: pezzi, macchine, segnale, poteri, difficoltà, boss (`assetti.js`, `boss.js`, `campionato.js`, `PACE` e `POTERI` in `game.js`) | Ogni numero ne sposta altri in sette case e tre livelli, e si vede solo simulando |
| **Fisica e guida degli avversari** (`physics.js`, `world.js`, `suoli.js`, la guida del computer in `game.js`) | L'errore è raro: una macchina che si ribalta in un punto di una casa |
| **Disegno** (`renderer.js`, `wgsl_*.js`, `gpu.js`, `dynamic.js`, `fx.js`) | Sbaglia in silenzio: scie, nero, cose che spariscono, fotogrammi persi |
| **Case, giri e personaggi nuovi**, cambi di pianta (`pipeline/`, `mappe/`) | Molti passi lenti e legati: se uno fallisce, quelli dopo usano i dati vecchi senza dirlo |
| **Meccanismo di aggiornamento e pubblicazione** (`desktop/main.js`, `desktop/package.json`, `.github/workflows/`) | Una versione sbagliata non si richiama: chi la installa può restare fermo lì |
| **Salvataggi** (`KEY`, `REGOLE`, forma di `app.o`) | Si perdono i progressi di chi gioca |
| **Guasti senza causa chiara**: blocchi, scatti, cose che succedono ogni tanto | Prima di correggere bisogna riprodurre |

È difficile anche ogni lavoro già sbagliato due volte.

## Quali no

Testi, stile, bottoni e scorciatoie dei menu, volumi, colori, foto, documenti, lanciare i controlli, commit, pubblicare una versione già pronta, scrivere un numero che ti è stato dato. Restano in sessione anche se toccano un file della tabella.

## Come si passa

1. Se la richiesta si può leggere in due modi, chiedi prima: l'agente non può fare domande.
2. L'agente non vede questa conversazione. Scrivigli: le parole esatte della richiesta; che cosa si è già provato e com'è andata; che cosa non deve cambiare; quale misura, con quale numero, dice che è finito.
3. Uno alla volta. Mentre lavora non toccare gli stessi file.
4. Quando torna controlla tu: `git diff`, `check.sh` e almeno una delle misure che riporta. Poi racconta il risultato, compreso ciò che non è stato provato.
5. Commit, push e versioni si fanno qui, e solo se richiesti.

Se chi scrive dice di farlo in sessione, o di usare l'agente, vale quello.
