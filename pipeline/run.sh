#!/bin/bash
# casa -> tabelle. uso: run.sh [house] [export]
cd "$(dirname "$0")"; mkdir -p ../work ../build; for s in "$@"; do (time python3 $s.py) > ../work/$s.log 2>&1 || { echo "ERRORE in $s"; grep -v 'INFO\|^Info' ../work/$s.log | tail -15; exit 1; }; grep -v 'INFO\|^Info\|blend  ' ../work/$s.log | grep -v '^$\|user\|sys' | tail -${N:-7}; done
