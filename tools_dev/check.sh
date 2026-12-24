#!/bin/sh
# controlla la sintassi di tutti i moduli (node --check da solo non legge i moduli ES)
cd "$(dirname "$0")/../game/src" && for f in *.js mappe/*.js; do node --input-type=module --check < "$f" || echo "ERRORE $f"; done
