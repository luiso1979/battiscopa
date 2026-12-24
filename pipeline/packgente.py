"""le persone nel gioco: build/gente/<nome>.blend -> game/assets/gente/<nome>.bin.json e game/assets/tex/stoffa_*.jpg. python packgente.py [nomi]
Un nodo per parte (gambe, busto) e per stoffa: ogni copia disegnata porta una foto sola. Le stoffe si ripetono: uv x 8 nel gioco (modo 7 in dynamic.js)"""
import sys
from radice import RADICE
import bpy, os, json, numpy as np
import packauto as pa, persone as pe
from geo import grab
from PIL import Image
pa.G=RADICE+'game/assets/gente/'; os.makedirs(pa.G,exist_ok=True); T=RADICE+'game/assets/tex/'; BASE=dict(io=160); POSTI=32
def ombra(P,N,F,terra=True):
    """occlusione vista in piccolo: il programma lavora su macchinine, qui si porta tutto alla stessa scala"""
    k=.25; return pa.ombra(P*k,N,F,None,terra)
def fai(n):
    bpy.ops.wm.open_mainfile(filepath=RADICE+f'build/gente/{n}.blend'); J=json.load(open(RADICE+f'build/gente/{n}.json')); 
    if n=='io':
        with bpy.data.libraries.load(RADICE+'build/gente/mano.blend') as (a,b): b.objects=a.objects
        [bpy.context.scene.collection.objects.link(o) for o in b.objects if o and o.type=='MESH' and 'nodo' in o]
    O=[o for o in bpy.context.scene.objects if o.type=='MESH' and 'nodo' in o]; dg=bpy.context.evaluated_depsgraph_get(); dg.update(); foto=[]; lisci=[]; G={}
    for o in O:
        for m,P,N,U,F in grab(o,dg):
            m=m.split('.')[0]
            if m in pe.STOFFE: foto+=[m] if m not in foto else []; k=(o['nodo'],foto.index(m)); q=POSTI-1
            else: lisci+=[m] if m not in lisci else []; k=(o['nodo'],-1); q=lisci.index(m)
            G.setdefault(k,[]).append((P,N,U,F,q))
    base=BASE.get(n,128); assert len(lisci)<POSTI-1,(n,len(lisci)); V=dict(P=[],N=[],U=[],M=[],F=[],K=[]); off=0; nodi={}; parti=[]
    for i,(k,L) in enumerate(sorted(G.items())):
        nome=f'{n}_{k[0]}_{k[1] if k[1]>=0 else "n"}'; nodi[nome]=1; parti.append(dict(n=nome,su=dict(gambe=0,busto=1,mano_c=2,mano_a=3)[k[0]],foto=k[1]))
        for P,N,U,F,q in L: V['P'].append(P); V['N'].append(N); V['U'].append(U); V['M'].append(np.full(len(P),base+q)); V['F'].append(F+off); V['K'].append(np.full(len(F),i)); off+=len(P)
    V={k:np.concatenate(v) for k,v in V.items()}; AO=np.ones(len(V['P']))
    for quali in ((0,1),(2,),(3,)): # la mano si ombreggia da sola
        s=np.isin(V['K'],[i for i,p in enumerate(parti) if p['su'] in quali])
        if s.any(): u,inv=np.unique(V['F'][s],return_inverse=True); nz=V['N'][u][:,2]; AO[u]=np.clip(ombra(V['P'][u],V['N'][u],inv.reshape(-1,3),quali==(0,1))/np.clip((1+nz)/2+.22*(1-nz)/2,.22,1),0,1) # quanto manca rispetto a un punto libero voltato allo stesso modo
    tav=[[*map(float,pe.TINTE[m][:6]),pe.TINTE[m][6]] for m in lisci]+[[0,0,0,1,0,0,0]]*(POSTI-1-len(lisci))+[[1,1,1,.8,0,0,7]]; pa.TAV=tav
    pa.salva(n,nodi,V,AO,dict(foto=foto,parti=parti,base=base,**J)); print(n,len(V['F']),'triangoli',len(lisci),'colori',foto,os.path.getsize(pa.G+n+'.bin.json')//1000,'kB')
    for m in foto:
        a,b=T+f'stoffa_{m}_a.jpg',T+f'stoffa_{m}_n.jpg'
        if os.path.exists(a) and os.path.getmtime(a)>os.path.getmtime(RADICE+f'build/stoffe/{m}_a.jpg'): continue
        Image.open(RADICE+f'build/stoffe/{m}_a.jpg').save(a,quality=80); Image.open(RADICE+f'build/stoffe/{m}_nr.png').save(b,quality=82,subsampling=0); print('  ',m,os.path.getsize(a)//1000,os.path.getsize(b)//1000,'kB')
for n in sys.argv[1:] or [f[:-6] for f in sorted(os.listdir(RADICE+'build/gente')) if f.endswith('.blend') and f!='mano.blend']: fai(n)
