"""scene.npz + luce -> casa.bin (geometria e luce per vertice), luce.bin (mappa e volume), casa.json. python pack.py <casa>"""
from radice import RADICE
from caso import scelto
import numpy as np, json, subprocess, os, sys
from packlib import *
C=scelto(); B,G=C.B,C.G
S=np.load(B+'scene.npz'); J=json.load(open(B+'scene.json')); D=np.load(B+'light.npz'); T=json.load(open(B+'tex.json')); P,N,U,F,objT,objV=[S[k] for k in('P','N','U','F','objT','objV')]; nVL,nLM=int(S['nVL']),int(S['nLM']); obj=J['objs']; W=J['res']
def lotto(Z):
    """luce di un lotto: Z '' quella sempre accesa, '2' quella che si puo spegnere"""
    # ------------------------------------------------ luce per vertice: i punti nascosti prendono quella dei vicini
    VB=D['VB'+Z].copy(); bad=D['vbad'+Z].astype(bool); Fv=F[F[:,0]<nVL]; E=np.concatenate([Fv[:,[0,1]],Fv[:,[1,2]],Fv[:,[2,0]]]); E=np.concatenate([E,E[:,::-1]])
    for _ in range(6):
        if not bad.any(): break
        s=bad[E[:,0]]&~bad[E[:,1]]; acc=np.zeros_like(VB); c=np.zeros(len(VB)); np.add.at(acc,E[s,0],VB[E[s,1]]); np.add.at(c,E[s,0],1); k=c>0; VB[k]=acc[k]/c[k][:,None]; bad&=~k
    # ------------------------------------------------ mappa: pulizia con OIDN, isole riconosciute da un colore a caso
    LB=D['LB'+Z].copy(); own=D['own']; ok=(own>=0)&(D['bad'+Z]==0); keep=F[:,0]<nVL+nLM; F2=F[keep]
    def pfm(p,a): 
        with open(p,'wb') as f: f.write(f'PF\n{a.shape[1]} {a.shape[0]}\n-1.0\n'.encode()); a[::-1].astype('<f4').tofile(f)
    def rpfm(p):
        with open(p,'rb') as f: f.readline(); w,h=map(int,f.readline().split()); f.readline(); return np.fromfile(f,'<f4',w*h*3).reshape(h,w,3)[::-1].copy()
    def spread(a,ok,n):
        """riempie i vuoti dai vicini validi"""
        a=a.copy(); ok=ok.copy(); a[~ok]=0
        for _ in range(n):
            s=np.zeros_like(a); c=np.zeros(ok.shape,'f4')
            for dy,dx in ((0,1),(0,-1),(1,0),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)): r=np.roll(a,(dy,dx),(0,1)); o=np.roll(ok,(dy,dx),(0,1)); s+=r*o[...,None]; c+=o
            k=(~ok)&(c>0); a[k]=s[k]/c[k][:,None]; ok|=k
        return a,ok
    tri=np.where(own>=0,own,int(np.argmax(F2[:,0]>=nVL))); chart=S['chart'][F2[tri][...,0]-nVL]; chart=np.where(own>=0,chart,-1); a0,ok1=spread(LB,ok,3)
    rng=np.random.default_rng(1); u,inv=np.unique(chart,return_inverse=True); col=rng.uniform(.1,.9,(len(u),3)).astype('f4'); alb=col[inv.reshape(chart.shape)]; al2,_=spread(alb,own>=0,3); nr=N[F2[tri][...,0]].astype('f4'); nr,_=spread(nr,own>=0,3)
    pfm('/tmp/c.pfm',a0); pfm('/tmp/a.pfm',al2); pfm('/tmp/n.pfm',nr); r=subprocess.run([RADICE+'tools/oidn/bin/oidnDenoise','--hdr','/tmp/c.pfm','--alb','/tmp/a.pfm','--nrm','/tmp/n.pfm','--clean_aux','-o','/tmp/o.pfm'],capture_output=True,text=True,env=dict(os.environ,LD_LIBRARY_PATH=RADICE+'tools/oidn/lib')); assert r.returncode==0,r.stdout+r.stderr
    L=np.maximum(rpfm('/tmp/o.pfm'),0); L,okk=spread(np.where(ok[...,None],L,0),ok,8); small=(own>=0)&~ok; L[~okk]=0
    # oltre i bordi: colore medio a blocchi, per comprimere
    Y=L@np.array([.3,.55,.15]); y=np.round((np.log2(Y+.003)+8.5)/13*4095).clip(0,4095).astype('i4'); s3=L.sum(-1)+1e-6; cr=np.round(L[...,0]/s3*255).astype('i4'); cb=np.round(L[...,2]/s3*255).astype('i4')
    def hold(a,ok):  # nei vuoti ripete l'ultimo valore della riga
        a=a.copy(); idx=np.where(ok,np.arange(a.shape[1])[None],0); np.maximum.accumulate(idx,axis=1,out=idx); return np.take_along_axis(a,idx,1)
    y,cr,cb=[hold(a,okk) for a in (y,cr,cb)]
    V=D['G'+Z].copy(); gb=D['gb'+Z].astype(bool); V[gb]=0; c=(~gb).astype('f4')
    for _ in range(10):  # celle dentro i muri: media dei vicini
        if (c>0).all(): break
        s=np.zeros_like(V); w=np.zeros_like(c)
        for ax,d in ((0,1),(0,-1),(1,1),(1,-1),(2,1),(2,-1)): s+=np.roll(V,d,ax)*np.roll(c,d,ax)[...,None,None]; w+=np.roll(c,d,ax)
        q=(c==0)&(w>0); V[q]=s[q]/w[q][:,None,None]; c[q]=1
    return VB,y,cr,cb,V
due='VB2' in D; LL=[lotto('')]+([lotto('2')] if due else []); k=Pack()
for Z,(VB_,y,cr,cb,V) in zip(('','2'),LL): k.img('y'+Z,y,16); k.img('r'+Z,cr,8); k.img('b'+Z,cb,8)
for Z,L_ in zip(('','2'),LL): k.raw('vol'+Z,L_[4].astype('f2'))
k.save(G+C.LUCE,dict(w=W,h=W,vol=list(LL[0][4].shape[:3]),step=.125)); VB=LL[0][0]
# ------------------------------------------------ geometria a pezzi
NOME={m['id']:n for n,m in J['mats'].items()}; SEGNI=('tape_yellow','tape_blue') # frecce e croci del giro base: il gioco le nasconde sugli altri giri
infoT=np.array([(o['mat'],o['rug'],int(o['name']=='freccia' or (C.ID=='casa' and o['name']=='nastro' and NOME[o['mat']] in SEGNI))) for o in obj])[objT]; mt=infoT[:,0]; kind=np.where(F[:,0]>=nVL+nLM,2,np.where(F[:,0]>=nVL,1,0)); cen=P[F].mean(1); cell=(np.floor(cen[:,0]/2.6).astype(int)+20)*100+np.floor(cen[:,1]/2.6).astype(int)+20
if len(C.BANDE)>1: cell+=10000*(cen[:,2]>C.BANDE[1]).astype(int)
D0=C.DIM; lon=(cen[:,0]<D0[0]-1)|(cen[:,0]>D0[0]+D0[2]+1)|(cen[:,1]<D0[1]-1)|(cen[:,1]>D0[1]+D0[3]+1); cell=np.where(lon&(C.ID!='casa'),50000+(np.floor(cen[:,0]/24).astype(int)+9)*100+np.floor(cen[:,1]/24).astype(int)+9,cell) # il paesaggio attorno in blocchi larghi
big=np.zeros(len(F),bool); names=np.array([o['name'] in('floor','suolo') or o['name'].startswith(('w_','ceil')) for o in obj]); big=names[objT]; cell=np.where(big,0,cell); key=np.stack([kind,mt,infoT[:,1],np.where(big,9,C.stanza(cen) if hasattr(C.m,'stanza') else 0),cell,infoT[:,2]],1); uq,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.reshape(-1)
order=[]; chunks=[]; remap=np.full(len(P),-1,'i8'); vo=[]; idx=[]; nv=0; ni=0
for c in range(len(uq)):
    t=np.where(inv==c)[0]; f=F[t]; ce=cen[t]; q=np.floor((ce-ce.min(0))/.25).astype(int); t=t[np.lexsort((q[:,2],q[:,1],q[:,0]))] if len(t)>200 else t; f=F[t].ravel(); u,first=np.unique(f,return_index=True); vs=f[np.sort(first)]; remap[vs]=np.arange(len(vs)); idx.append(remap[f]+nv); vo.append(vs); lo,hi=P[vs].min(0),P[vs].max(0)
    chunks.append(dict(k=int(uq[c][0]),m=int(uq[c][1]),g=int(uq[c][2]),f=ni,n=len(f),lo=[round(float(x),3) for x in lo],hi=[round(float(x),3) for x in hi],**({'s':1} if uq[c][5] else {}))); nv+=len(vs); ni+=len(f)
vo=np.concatenate(vo); idx=np.concatenate(idx); O=np.array([-.6,-1.9,-.4]) if C.ID=='casa' else P.min(0)-.02; SC=(13.2 if C.ID=='casa' else float((P.max(0)-O).max())+.02)/65535; k=Pack(); k.ints('p',np.round((P[vo]-O)/SC),16); k.ints('n',np.round(N[vo]*127).clip(-127,127),8); k.ints('u',np.round(U[vo]*8192),32)
isv=vo<nVL; lm=(vo>=nVL)&(vo<nVL+nLM)
for Z,L_ in zip(('l','l2'),LL):
    light=np.zeros(len(vo),'u4'); light[isv]=rgb9e5(L_[0][vo[isv]])
    if Z=='l': q=np.round(np.clip(S['L'][vo[lm]-nVL],0,1)*65535).astype('u4'); light[lm]=q[:,0]|q[:,1]<<16
    k.ints(Z,np.stack([light&255,light>>8&255,light>>16&255,light>>24],1),8)
k.ints('i',idx.reshape(-1,1),32); geo=k.save(G+'casa.bin',dict(o=O.tolist(),s=SC,nv=int(nv),ni=int(ni)))
C_EMIT=lambda n:next((v for q,v in getattr(C.m,'EMETTE',{}).items() if q in n),None)
M=[]
for n,m in sorted(J['mats'].items(),key=lambda a:a[1]['id']):
    t=T.get(n) or {}; glob='modern_ceiling' in n and ('glass' in n or 'globe' in n); e=m.get('emit') or C_EMIT(n) or ((6.2,4.5,2.9) if glob else ((3,2.2,1.4) if n.endswith('arm_01_light') else (0,0,0)))
    M.append(dict(n=n,a=t.get('a'),b=t.get('n'),t=[round(float(x),4) for x in m['tint']],r=round(float(m['rough']),3) if m['tex']!='ph' or not t else 1,m=float(m['metal']) if not t or m['tex']!='ph' else 0,nr=float(m.get('nor',1)),e=list(e),al=int(bool(t.get('al'))),tr=float(m.get('trans') or 0),sp=int(m.get('special') or 0),gl=int(n=='glass' or n.lower().endswith('_glass')),**{a:m[b] for a,b in (('seg','segni'),('spe','specchio'),('fab','velluto')) if m.get(b) is not None}))
RG=[]
for oi,o in enumerate(obj):
    if not o['rug']: continue
    v=np.where(objV==oi)[0]; v=v[(N[v,2]>.98)]; v=v[P[v,2]>P[v,2].max()-2e-4]; U=S['L'][v-nVL]
    if len(v)>8: q=np.median(U,0); r=np.random.default_rng(1); best=None
    if len(v)>8:
        for _ in range(300):
            i=r.choice(len(v),3,replace=False); A3=np.c_[P[v[i],:2],np.ones(3)]
            if abs(np.linalg.det(A3))<1e-2: continue
            m3=np.linalg.solve(A3,U[i]); ok=np.abs(np.c_[P[v,:2],np.ones(len(v))]@m3-U).max(1)<1e-4
            if best is None or ok.sum()>best.sum(): best=ok
        v=v[best]
    a=np.c_[P[v,:2],np.ones(len(v))]; m,_,_,_=np.linalg.lstsq(a,S['L'][v-nVL],rcond=None); er=np.abs(a@m-S['L'][v-nVL]).max(); print('tappeto',o['rug'],len(v),'scarto',er); RG.append(dict(k=o['rug'],m=m.T.round(7).tolist(),lo=P[v].min(0).round(4).tolist(),hi=P[v].max(0).round(4).tolist()))
print('tappeti',[(r['k'],r['lo'],r['hi']) for r in RG])
J2=dict(chunks=chunks,mats=M,rugs=RG); I=C.info()
if I: J2['info']=I
json.dump(J2,open(G+'casa.json','w'),separators=(',',':')); print(len(chunks),'pezzi',nv,'vertici',ni//3,'triangoli; json',os.path.getsize(G+'casa.json')//1000,'kB')
