"""i quattro file binari diventano testo (base64 dentro una stringa JSON): cosi qualunque ospite li serve come pagine normali. Il gioco legge questi."""
from radice import RADICE
import base64, json, glob, os
G=RADICE+'game/assets/'; t=0
for f in sorted(glob.glob(G+'*.bin')): json.dump(base64.b64encode(open(f,'rb').read()).decode(),open(f+'.json','w'))
for f in glob.glob(G+'**/*',recursive=True):
    if os.path.isfile(f) and not f.endswith('.bin') and '/font/' not in f: t+=os.path.getsize(f)
print('da scaricare',t,'byte')
