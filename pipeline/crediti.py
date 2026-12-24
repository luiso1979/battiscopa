"""elenco delle risorse usate davvero da ogni casa -> CREDITS.md, fra i due segni. python crediti.py"""
from radice import RADICE
import json, glob, os, re, importlib
NOMI=dict(casa='Appartamento',loft='Loft',cantiere='Cantiere',villetta='Villetta del playboy',casale='Casale',baita='Baita di Natale',villa='Villa stregata')
righe=[]
for id,nome in NOMI.items():
    p=RADICE+('build/scene.json' if id=='casa' else f'build/{id}/scene.json')
    if not os.path.exists(p) or (id!='casa' and not os.path.exists(RADICE+f'game/src/mappe/{id}.js')): continue
    M=json.load(open(p))['mats']; mod=set(); foto=set(); acg=set()
    for n,m in M.items():
        if n.startswith('ph:'): mod.add(n.split(':')[1]); continue
        t=m.get('tex')
        if t and t.startswith('acg:'): acg.add(t[4:])
        elif t and t.startswith('rametto'): mod.add('fir_sapling_medium')
        elif t and t.startswith('parati_'): foto|={'floral_jacquard','worn_plaster_wall','worn_cracked_plaster'} # da cui stregata.py ricava le carte da parati
        elif t and t not in('books','ph','leopardo','tartan','ritratti') and not t.startswith(('manifesti','carta_')): foto.add(t)
    src=open(RADICE+f'pipeline/case/{id}.py',encoding='utf-8').read(); cielo=re.search(r"CIELO_DA='(\w+)'",src) or re.search(r"hdri='([\w]+?)_\dk\.hdr'",src); mod|=set(re.findall(r"'ph:([\w]+)'",src))|set(re.findall(r"scansito\('([\w]+)'",src))
    righe.append(f"**{nome}.** Poly Haven, cielo: {cielo.group(1) if cielo else 'palermo_square'}. Modelli: {', '.join(sorted(mod))}. Materiali: {', '.join(sorted(foto))}."+(f" ambientCG: {', '.join(sorted(acg))}." if acg else ''))
f=RADICE+'CREDITS.md'; s=open(f,encoding='utf-8').read(); A,B='<!-- case: scritto da pipeline/crediti.py -->','<!-- fine -->'
if A not in s: s=s.rstrip()+f'\n\n## Casa per casa\n\n{A}\n{B}\n'
s=s[:s.index(A)+len(A)]+'\n'+'\n\n'.join(righe)+'\n'+s[s.index(B):]; 
# suoni e musica: solo quelli usati davvero
A,B='<!-- suoni: scritto da pipeline/crediti.py -->','<!-- fine suoni -->'; S=json.load(open(RADICE+'pipeline/fonti_suoni.json')); from musica import BRANI
AUT={}
for i,v in S.items(): AUT.setdefault(v['autore'],[]).append(f"[{v['titolo']}](https://freesound.org/s/{i}/)")
if A not in s: s=s.rstrip()+f'\n\n## Suoni\n\n{A}\n{B}\n'
s=s[:s.index(A)+len(A)]+'\n'+'\n\n'.join(f"**{a}**: {', '.join(L)}" for a,L in sorted(AUT.items(),key=lambda q:q[0].lower()))+'\n'+s[s.index(B):]
open(f,'w',encoding='utf-8').write(s); print(len(righe),'case,',len(S),'suoni di',len(AUT),'autori')
