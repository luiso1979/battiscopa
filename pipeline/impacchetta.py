"""quanto pesa ogni casa da scaricare, foto comprese -> scrive "peso" in game/src/mappe/<casa>.js se la riga c'e. python impacchetta.py"""
from radice import RADICE
import json, glob, os, re
A=RADICE+'game/assets/'; base=os.path.getsize(A+'oggetti.bin.json'); LIV=sum(os.path.getsize(p) for p in glob.glob(A+'tex/livrea_*')+glob.glob(A+'tex/ogg_*'))
for f in [A+'casa.json']+sorted(glob.glob(A+'mappe/*/casa.json')):
    J=json.load(open(f)); d=os.path.dirname(f)+'/'; foto={m[k] for m in J['mats'] for k in 'ab' if m.get(k)}|({'parquet_a.jpg','parquet_n.jpg'} if any(m['sp']==1 for m in J['mats']) else set())|({'graniglia_a.jpg','graniglia_n.jpg'} if any(m['sp']==2 for m in J['mats']) else set())
    t=sum(os.path.getsize(p) for p in glob.glob(d+'*.json') if 'oggetti' not in p or 'mappe' in d)+sum(os.path.getsize(A+'tex/'+p) for p in foto if os.path.exists(A+'tex/'+p)); id=d.rstrip('/').split('/')[-1] if 'mappe' in d else 'casa'; js=RADICE+f'game/src/mappe/{id}.js'; print(id,f'{t/1e6:.1f} MB,',len(foto),'foto')
    if os.path.exists(js): s=open(js,encoding='utf-8').read(); s2=re.sub(r"peso: [\d.e]+",f"peso: {(t+base+LIV)/1e6:.1f}e6",s); s2!=s and open(js,'w',encoding='utf-8').write(s2)
print('comune a tutte',f'{(base+LIV)/1e6:.1f} MB')
