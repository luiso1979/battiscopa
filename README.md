# Battiscopa, Gran Premio di casa

Sei macchinine radiocomandate in un appartamento. Gira nel browser con WebGPU, senza motore, senza librerie, senza passaggi di compilazione: `game/` è già il gioco.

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

Grilletti e levetta sono analogici, il controller vibra (dove il browser lo permette), i menu si usano dal controller, e se si scollega la gara va in pausa.

Dalla pausa si può fare una foto: la gara si ferma e si gira attorno alla macchinina a piena risoluzione. Altri tasti: M spegne l'audio, G fa guidare il computer al posto tuo, T mostra i tempi della scheda grafica passata per passata.

## Dentro `game/src`

- `renderer.js`, `wgsl_*.js`: il disegno. Luce rimbalzata precalcolata, sole e ombre in tempo reale, riflessi del pavimento, accumulo nel tempo con risoluzione che segue la scheda grafica, sfocatura, mosso, pellicola.
- `fx.js`: pelo dei tappeti, pulviscolo, raggi di sole, segni delle gomme e del latte.
- `dynamic.js`, `carpose.js`, `stage.js`: macchinine e oggetti che si muovono.
- `physics.js`, `world.js`: fisica a 240 passi al secondo, quattro sospensioni e quattro gomme vere, urti contro un campo di distanze della casa.
- `game.js`, `track.js`, `assist.js`: gara, avversari, oggetti, percorso, aiuto allo sterzo.
- `prof.js`: tempi della scheda grafica.
- `input.js`, `sound.js`, `ui.js`, `camera.js`, `main.js`: comandi, suoni sintetizzati, schermate, operatore, ciclo principale.

## Rifare la casa (`pipeline/`)

Python 3.13 con `bpy` 5.2, `xatlas`, `numpy`, `pillow`, `opencv-python`; Embree 4 e Open Image Denoise 2 in `tools/embree` e `tools/oidn`. Provata su Linux.

In ordine: `fetch.py` (scarica circa 650 MB in `assets_src/`), `cielo.py`, `books_atlas.py`, `node tools_dev/dump_line.mjs` (frecce e croci di nastro), `house.py`, `export.py`, `textures.py`, `floors.py`, `rugs.py`, `bake.py 256 4`, `pack.py`, `car.py`, `liveries.py`, `props.py`, `packdyn.py`, `collide.py`, `impacchetta.py` (trasforma i `.bin` nei `.bin.json` che il gioco scarica). I programmi C++ in `pipeline/native` si compilano con la riga scritta in cima a ciascuno. I percorsi partono dalla cartella del progetto (`radice.py`).

Cosa rilanciare dopo ogni tipo di modifica è scritto in `CLAUDE.md`.

## Prove (`tools_dev/`)

`race.mjs` corre gare intere senza grafica; `human.mjs` guida con riflessi umani e conta gli urti; `play.py` gioca il gioco vero in un Chrome senza finestra e fa le foto (serve `playwright`); `pad_test.js` simula i controller; `audio.py` registra il suono.
