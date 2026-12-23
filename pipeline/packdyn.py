"""auto + oggetti -> game/assets/oggetti.bin"""
from radice import RADICE
import numpy as np, json
from packlib import *
B=RADICE+'build/'; G=RADICE+'game/assets/'; C=np.load(B+'car.npz'); O=np.load(B+'props.npz'); jc=json.load(open(B+'car.json')); jo=json.load(open(B+'props.json')); assert jo['pal'][:len(jc['pal'])]==jc['pal']
P=np.concatenate([C['P'],O['P']]); N=np.concatenate([C['N'],O['N']]); U=np.concatenate([C['U'],O['U']]); M=np.concatenate([C['M'],O['M']]); A=np.concatenate([C['AO'],np.ones(len(O['P']))]); F=np.concatenate([C['F'],O['F']+len(C['P'])]); K=np.concatenate([C['K'],O['K']+len(jc['nodes'])]); names=jc['nodes']+jo['nodes']
vo=[];idx=[];nodes=[];nv=ni=0; rm=np.full(len(P),-1)
for i,n in enumerate(names):
    f=F[K==i].ravel(); u,first=np.unique(f,return_index=True); v=f[np.sort(first)]; rm[v]=np.arange(len(v)); idx.append(rm[f]+nv); vo.append(v); q=P[v]; nodes.append(dict(n=n,f=int(ni),c=len(f),lo=q.min(0).round(4).tolist(),hi=q.max(0).round(4).tolist())); nv+=len(v); ni+=len(f)
vo=np.concatenate(vo); k=Pack(); k.ints('p',np.round(P[vo]/1e-5),16); k.ints('n',np.round(N[vo]*127).clip(-127,127),8); k.ints('u',np.round(np.mod(U[vo],1.0001).clip(0,1)*65535),16); k.ints('m',np.stack([np.round(A[vo]*255),M[vo]],1),8); k.ints('i',np.concatenate(idx).reshape(-1,1),32); k.save(G+'oggetti.bin',dict(nodes=nodes,pal=jo['pal'],nv=nv,ni=ni)); print(nv,'vertici',ni//3,'triangoli')
