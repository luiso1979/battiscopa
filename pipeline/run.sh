#!/bin/bash
# lancia i passi della pipeline per una casa. uso: run.sh <casa> house export ...   (un passo con argomenti fra virgolette: "bake 256 4")
cd "$(dirname "$0")"; C=$1; shift; mkdir -p ../work ../build; for s in "$@"; do set -- $s; n=$1; shift; L=../work/${C}_$n.log; (time python3 $n.py $C "$@") > $L 2>&1 || { echo "ERRORE in $n"; grep -v 'INFO\|^Info' $L | tail -${E:-12} | cut -c1-600; exit 1; }; grep -v 'INFO\|^Info\|blend  \|^Blender\|^Saved' $L | grep -v '^$\|user\|sys' | tail -${N:-7} | cut -c1-${W:-420}; done
