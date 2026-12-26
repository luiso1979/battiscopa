---
paths:
  - "game/src/{assetti,boss,campionato,game,physics,segnale,posti,posto,banco}.js"
  - "game/src/mappe/*.js"
---

# Decisioni di gioco già prese

Si cambiano solo se viene chiesto.

- Realistico, efficiente, senza sovrastrutture.
- Il segnale è il cuore del gioco. È continuo, non a zone: cala con la distanza e con i muri, e decide solo la punta di velocità. Un minimo che permette di guidare c'è sempre, e nessun comando arriva in ritardo o si perde.
- L'accelerazione è uguale per tutti: non esiste una statistica «forza».
- Ogni pezzo ha un pregio e un difetto che si sentono guidando. L'estetica è separata e non cambia le prestazioni.
- Nessuna combinazione di pezzi, frequenza e posto è la migliore dappertutto, e ogni pista ha almeno due strategie buone.
- I poteri devono pesare: chi è più veloce ma si fa colpire può perdere.
- La storia diventa più dura di casa in casa, e i boss anche. In difficile un assetto comodo non deve vincere tutto.
- I boss corrono con le regole di tutti, senza spinte nascoste. Ognuno si batte sfruttando il suo difetto, scritto sulla sua scheda in `boss.js`: deve restare vero.
- Le macchinine vinte tengono l'abilità e il difetto di chi le guidava.
- Nelle sfide a tempo il posto è uguale per tutti. In due, ognuno ha il suo posto, i suoi pezzi e il suo segnale.
