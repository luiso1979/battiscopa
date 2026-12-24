"""la casa su cui si lavora. Ogni casa e un modulo in case/ che dice come si costruisce e come si illumina; qui i valori comuni.
DIM x0,y0,larghezza,profondita (multipli di 12.5 cm) coperti da volume di luce, segni e urti; BANDE quote dei piani: [z] oppure [bassa, soglia, alta]
passi() -> [(nome, funzione)]: costruzione; DENTRO scatole al chiuso; portali(): finestre; luci(oggetti, P, objV): lampade; SOLE; urti: SALTA, scatole(), QUOTE, CAMPI; info(): cio che serve al gioco"""
from radice import RADICE
import importlib, os, sys
import numpy as np
BASE=dict(LUCE='luce.bin',RES=2048,CIELO=None,DENTRO=[(-99,99,-99,99,-99,99)],SALTA=(),QUOTE=None,CAMPI=[],TEXTILE={},BUIO=(1,1,1),LAMPADA_MAX=9.0,PRESE=(48,2),LMK=1.0,SOLAIO=0)
class Caso:
    def __init__(s,id):
        s.m=importlib.import_module('case.'+id); s.ID=id; s.B=RADICE+f'build/{id}/' if id!='casa' else RADICE+'build/'; s.G=RADICE+(f'game/assets/mappe/{id}/' if id!='casa' else 'game/assets/'); os.makedirs(s.B,exist_ok=True); os.makedirs(s.G,exist_ok=True)
    def __getattr__(s,k):
        if hasattr(s.m,k): return getattr(s.m,k)
        if k in BASE: return BASE[k]
        if k=='dettaglio': return lambda m:_dett(m,s)
        if k=='reg':
            import registro; s.reg=registro.leggi(s.B+'registro.json'); return s.reg
        if k=='portali': return lambda:[tuple(p) for p in s.reg['portali']]
        if k=='luci': return lambda *a:[(l[0],*l[1:5],l[5]) for l in s.reg['luci']]
        if k=='scatole':
            def f():
                from stanze import scatole_solide; return scatole_solide(s.reg['scatole'])
            return f
        if k=='info': return lambda:_info(s)
        raise AttributeError(k)
def _info(s):
    """cio che il gioco deve sapere e che nasce dalla costruzione"""
    if s.ID=='casa': return {}
    from registro import pulito
    import re; K={n:i for i,n in enumerate(re.findall(r"S\('([^']+)'",open(RADICE+'game/src/suoli.js').read()))} # stessi numeri di game/src/suoli.js
    Z=s.SOLE; B=s.BANDE; r=s.reg; return pulito(dict(dim=list(s.DIM),piani=[B[0],99,B[0]] if len(B)==1 else list(B),superfici=[dict(q,k=K.get(q['k'],q['k'])) for q in r['superfici']],fiamme=r['fiamme'],sonde=s.m.SONDE,tappeti=getattr(s.m,'TAPPETI',{}),sole=dict(dir=list(Z['dir']),col=list(Z['col']),cielo=round(Z['k']/Z.get('foto',1),4),finestre=r['sole']+list(getattr(s.m,'SOLATII',[])),**{k:Z[k] for k in('fuori','raggi','mappa','alto','basso','vista') if k in Z}),**getattr(s.m,'INFO',{})))
def _dett(m,s):
    """lato massimo dei triangoli con la luce sui vertici: fini vicino al suolo, dove passa la macchinina"""
    z=m[:,2]-s.BANDE[0]
    if len(s.BANDE)>1: z=np.where(m[:,2]>s.BANDE[1],m[:,2]-s.BANDE[2],z)
    return np.where(z<.5,.085,np.where(z<1.2,.15,.30))
def scelto(): return Caso(sys.argv[1] if len(sys.argv)>1 else 'casa')
