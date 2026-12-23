"""ostacoli fermi -> game/assets/urti.bin (distanze) + mappa vista dall'alto per controllo"""
from radice import RADICE
import numpy as np, json, subprocess, arch_boxes
from packlib import *
B=RADICE+'build/'; S=np.load(B+'scene.npz'); J=json.load(open(B+'scene.json')); obj=J['objs']; P,F,oT=S['P'],S['F'],S['objT']
SKIP=('floor','w_','ceil','facciata','balcone','battiscopa','spalletta','soglia','piastrelle','tenda','rampa','tappeto','guida','zerbino','tappeto2')
ok=np.array([o['col']==1 and not o['name'].startswith(SKIP) and not o['lamp'] and not o['lampobj'] for o in obj]); f=F[ok[oT]]; z=P[f][...,2].min(1); y=P[f][...,1].max(1); f=f[(z<.80)&(y>-.4)]; u,inv=np.unique(f,return_inverse=True); p=P[u]; f=inv.reshape(-1,3)
bp,bf=arch_boxes.boxes(); f=np.concatenate([f,bf+len(p)]); p=np.concatenate([p,bp]); s=.015; o=(-.12,-.18,0.); n=(816,616,50)
with open(B+'sdf.in','wb') as q: np.array([len(p),len(f),*n,0,0,0],'i4').tofile(q); np.array([*o,s],'f4').tofile(q); p.astype('f4').tofile(q); f.astype('i4').tofile(q)
subprocess.run([B+'sdf',B+'sdf.in',B+'sdf.out'],check=True); D=np.fromfile(B+'sdf.out','i1').reshape(n[2],n[1],n[0]); np.save(B+'sdf.npy',D)
k=Pack(); d=D.astype('i2'); q=np.diff(d,axis=2,prepend=0); k.raw('d',((q+128)%256).astype('u1')); k.save(RADICE+'game/assets/urti.bin',dict(n=n,o=o,s=s)); print('libero a 3 cm',(D[2]>35).mean().round(3))
