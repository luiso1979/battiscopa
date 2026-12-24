"""cose che si muovono proprie di una casa (scatole, secchi, regali, zucche...) -> oggetti.bin e foto. python cose.py <casa>
Il modulo della casa da cose() -> {nome: [oggetti attorno all'origine]} e FOTO_COSE {nome: sorgente}: 'ph:modello' (foto del modello), 'tex:cartella', 'mat:materiale' (con la sua tinta) o 'img:file'"""
from radice import RADICE
from caso import scelto
import bpy, numpy as np, json, glob, os, re
bpy.ops.wm.read_factory_settings(use_empty=True)
import kit
from kit import *
from geo import grab
from packlib import *
from PIL import Image
PAL=re.findall(r"'([a-z]+)'",re.search(r"^PAL=\[(.*?)\]",open(RADICE+'pipeline/props.py').read(),re.M|re.S)[1]); C_=scelto()
for p in PAL: MATS.setdefault(p,C((.5,.5,.5),.5))
out=C_.cose(); foto=C_.FOTO_COSE; extra=[]; P,N,U,M,F,K=[],[],[],[],[],[]; off=0; dg=bpy.context.evaluated_depsgraph_get(); dg.update(); names=list(out)
def ind(m):
    """numero del materiale nella tavolozza; quelli nuovi si aggiungono in coda: colore, ruvidita, metallo, vernice, modo"""
    if m.startswith('ph:') or MATS[m]['tex']: return PAL.index('foto')
    if m in PAL: return PAL.index(m)
    if m not in extra: extra.append(m)
    return len(PAL)+extra.index(m)
for ni,n in enumerate(names):
    for o in out[n]:
        for m,p,nn,u,f in grab(o,dg):
            if not m.startswith('ph:') and MATS[m]['tex'] and MATS[m]['tex']!='books': u=u-u.min(0); u=u/max(1,u.max()) # la foto non si ripete: tutto dentro il quadrato
            P.append(p);N.append(nn);U.append(u);M.append(np.full(len(p),ind(m)));F.append(f+off);K.append(np.full(len(f),ni)); off+=len(p)
P,N,U,M,F,K=[np.concatenate(a) for a in (P,N,U,M,F,K)]; vo=[];idx=[];nodes=[];nv=ni=0; rm=np.full(len(P),-1); lim=float(np.abs(P).max()); q_=max(1e-5,lim/32000)
for i,n in enumerate(names):
    f=F[K==i].ravel(); u,first=np.unique(f,return_index=True); v=f[np.sort(first)]; rm[v]=np.arange(len(v)); idx.append(rm[f]+nv); vo.append(v); q=P[v]; nodes.append(dict(n=n,f=int(ni),c=len(f),lo=q.min(0).round(4).tolist(),hi=q.max(0).round(4).tolist())); nv+=len(v); ni+=len(f); print(n,len(f)//3,'triangoli',((q.max(0)-q.min(0))/2).round(3))
def tav(m): d=MATS[m]; return [*[round(float(x),4) for x in d['tint']],d['rough'],d['metal'],d.get('vernice',0),d.get('modo',0)]
vo=np.concatenate(vo); k=Pack(); k.ints('p',np.round(P[vo]/q_),16); k.ints('n',np.round(N[vo]*127).clip(-127,127),8); k.ints('u',np.round(np.mod(U[vo],1.0001).clip(0,1)*65535),16); k.ints('m',np.stack([np.full(len(vo),255),M[vo]],1),8); k.ints('i',np.concatenate(idx).reshape(-1,1),32); k.save(C_.G+'oggetti.bin',dict(nodes=nodes,q=q_,nv=nv,ni=ni,pal=[tav(m) for m in extra],foto=[n for n in names if n in foto]))
O=RADICE+'game/assets/tex/'
for n,s in foto.items():
    t,v=s.split(':',1)
    if t=='ph': b=f'{kit.SRC}/models/{v}/textures/*'; d=glob.glob(b+'diff*')[0]; q=(glob.glob(b+'nor_gl*')+[None])[0]; r=(glob.glob(b+'arm*')+glob.glob(b+'rough*')+[None])[0]; g=1
    elif t in('tex','mat'): x=texdir(v if t=='tex' else MATS[v]['tex']); d,q,r=x['diff'],x['nor'],x['rough']; g=0
    else: d,q,r=v,None,None; g=0
    if not os.path.isabs(d): d=C_.B+d
    L_=1024 if t=='img' else 512; im=Image.open(d).convert('RGB').resize((L_,L_),Image.LANCZOS)
    if t=='mat': w=np.asarray(im,'f4')/255; w=np.where(w<=.04045,w/12.92,((w+.055)/1.055)**2.4)*np.array(MATS[v]['tint'],'f4'); im=Image.fromarray((np.where(w<=.0031308,w*12.92,1.055*np.clip(w,1e-6,1)**(1/2.4)-.055).clip(0,1)*255).astype('u1')) # con la tinta del materiale
    im.save(f'{O}ogg_{C_.ID}_{n}_a.jpg',quality=86); a=np.full((512,512,3),128,'u1'); 
    if q: a=np.asarray(Image.open(q).convert('RGB').resize((512,512),Image.LANCZOS)).copy()
    ru=np.asarray(Image.open(r).convert('RGB').resize((512,512),Image.LANCZOS))[...,g]/255 if r else np.full((512,512),C_.RUVIDE.get(n,.5) if hasattr(C_.m,'RUVIDE') else .5); a[...,2]=(np.clip(ru,.05,1)*.46*255).astype('u1'); Image.fromarray(a).save(f'{O}ogg_{C_.ID}_{n}_n.jpg',quality=86,subsampling=0)
