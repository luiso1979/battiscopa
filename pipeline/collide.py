"""ostacoli fermi -> urti.bin: distanze (griglia intera per l'appartamento, mattoncini per le altre case) e quote dei terreni. python collide.py <casa>
Contano gli oggetti con col=1 che non cominciano per un nome in SALTA, piu le scatole invisibili di scatole()"""
from radice import RADICE
from caso import scelto
import numpy as np, json, subprocess
from packlib import *
C=scelto(); B=C.B; S=np.load(B+'scene.npz'); J=json.load(open(B+'scene.json')); obj=J['objs']; P,F,oT=S['P'],S['F'],S['objT']; ok=np.array([o['col']==1 and not o['name'].startswith(tuple(C.SALTA)) and not o['lamp'] and not o['lampobj'] for o in obj]); f=F[ok[oT]]; k=Pack()
def unisci(f):
    u,inv=np.unique(f,return_inverse=True); p=P[u]; f=inv.reshape(-1,3); bp,bf=C.scatole(); return np.concatenate([p,bp]),np.concatenate([f,bf+len(p)])
if hasattr(C.m,'URTI'):
    z=P[f][...,2].min(1); y=P[f][...,1].max(1); p,f=unisci(f[(z<.80)&(y>-.4)]); s=C.URTI['s']; o=C.URTI['o']; n=C.URTI['n']
    with open(B+'sdf.in','wb') as q: np.array([len(p),len(f),*n,0,0,0],'i4').tofile(q); np.array([*o,s],'f4').tofile(q); p.astype('f4').tofile(q); f.astype('i4').tofile(q)
    subprocess.run([RADICE+'build/sdf',B+'sdf.in',B+'sdf.out'],check=True); D=np.fromfile(B+'sdf.out','i1').reshape(n[2],n[1],n[0]); d=D.astype('i2'); q=np.diff(d,axis=2,prepend=0); k.raw('d',((q+128)%256).astype('u1')); k.save(C.G+'urti.bin',dict(n=n,o=o,s=s)); print('libero a 3 cm',(D[2]>35).mean().round(3))
else:
    s=.015; Q=[tuple(q) for q in C.QUOTE]; A=np.array(Q); lo=A[:,::2].min(0)-.05; hi=A[:,1::2].max(0)+.05; nb=np.ceil((hi-lo)/(8*s)).astype(int); p,f=unisci(f)
    with open(B+'sdf.in','wb') as q: np.array([len(p),len(f),*nb,len(Q),round(C.SOLAIO*1000),0],'i4').tofile(q); np.array([*lo,s],'f4').tofile(q); A.astype('f4').tofile(q); p.astype('f4').tofile(q); f.astype('i4').tofile(q)
    subprocess.run([RADICE+'build/sdfb',B+'sdf.in',B+'sdf.out'],check=True); raw=open(B+'sdf.out','rb').read(); n=int(np.frombuffer(raw,'u4',1)[0]); ix=np.frombuffer(raw,'u4',int(nb.prod()),4); D=np.frombuffer(raw,'i1',n*729,4+4*int(nb.prod())).reshape(-1,9).astype('i2'); q=np.diff(D,axis=1,prepend=0); k.raw('ix',ix.astype('u4')); k.raw('d',((q+128)%256).astype('u1')); campi=[]
    # terreni: quote in decimi di millimetro su una griglia
    for i,c in enumerate(C.CAMPI):
        x0,x1,y0,y1=c['rett']; st=c.get('s',.025); a,b=int(round((x1-x0)/st))+1,int(round((y1-y0)/st))+1; X,Y=np.meshgrid(x0+np.arange(a)*st,y0+np.arange(b)*st); H=c['f'](X,Y); z0=float(H.min()); k.raw(f'h{i}',np.round((H-z0)*1e4).astype('i2')); campi.append(dict(n=[a,b],o=[x0,y0],s=st,q=1e-4,z=z0))
    k.save(C.G+'urti.bin',dict(n=(nb*8+1).tolist(),o=lo.round(5).tolist(),s=s,bric=nb.tolist(),campi=campi))
