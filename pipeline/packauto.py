"""macchinine dei boss, gomme, cerchi e antenne -> game/assets/auto/<nome>.bin.json. python packauto.py [comune] [nomi...]"""
from radice import RADICE
import bpy, sys, os, json, subprocess, numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True)
import kit; from kit import *
import macchine, ruote, vernici
for p in vernici.PAL: MATS.setdefault(p,C((.5,.5,.5),.5))
from geo import grab, tess
from packlib import *
B=RADICE+'build/'; G=RADICE+'game/assets/auto/'; os.makedirs(G,exist_ok=True); BASE=64; NOMI=list(vernici.PAL); TAV=[[*map(float,v[:6]),v[6]] for v in vernici.PAL.values()]
WB,TR,WR=.086,.066,.032; LARGA=dict(a=.0265,p=.0305,s=.0215)
def pulisci():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o,do_unlink=True)
def tabella(nodi,lim=.018):
    """nodi: {nome: [oggetti]} -> tabelle; un nodo per nome"""
    dg=bpy.context.evaluated_depsgraph_get(); dg.update(); V=dict(P=[],N=[],U=[],M=[],F=[],K=[]); off=0
    for i,(n,L) in enumerate(nodi.items()):
        for o in L:
            for m,P,N,U,F in grab(o,dg):
                P,N,U,F=tess(P,N,U,F,lambda q:np.full(len(q),lim)); V['P'].append(P); V['N'].append(N); V['U'].append(U); V['M'].append(np.full(len(P),NOMI.index(m)+BASE)); V['F'].append(F+off); V['K'].append(np.full(len(F),i)); off+=len(P)
    return {k:np.concatenate(v) for k,v in V.items()}
def ombra(P,N,F,extra=None,terra=True):
    """occlusione per vertice con il programma della luce: chi guarda verso il chiuso resta scuro"""
    n0=len(P); Ps,Ns,Fs=[P],[N],[F]
    if extra: Ps.append(extra[0]); Ns.append(extra[1]); Fs.append(extra[2]+n0)
    g0=sum(map(len,Ps))
    if terra: q=.6; Ps.append(np.array([[-q,-q,0],[q,-q,0],[q,q,0],[-q,q,0]],'f4')); Ns.append(np.array([[0,0,1]]*4,'f4')); Fs.append(np.array([[g0,g0+1,g0+2],[g0,g0+2,g0+3]]))
    P2=np.concatenate(Ps)+np.array([0,-6,0]); N2=np.concatenate(Ns); N2=N2/np.maximum(np.linalg.norm(N2,axis=1,keepdims=True),1e-9); F2=np.concatenate(Fs); nv,nt=len(P2),len(F2)
    with open(B+'aoa.in','wb') as f:
        np.array([nv,nt,nv,4,4,4,2,1,1,1,1,1,1,0,0,0],'i4').tofile(f); np.array([900,901,900,901,900,901],'f4').tofile(f); np.array([9],'f4').tofile(f); [a.astype('f4').tofile(f) for a in(P2,N2)]; F2.astype('i4').tofile(f); np.full((nt,3),.22,'f4').tofile(f); np.zeros((nt,3),'f4').tofile(f); np.full(nt,8,'u1').tofile(f); np.ones((2,4,3),'f4').tofile(f); np.array([0,0,1,0,0,0,.01],'f4').tofile(f); np.array([0,0,-90,.01,0,0,0],'f4').tofile(f); np.array([0,0,-90,1,0,0,0,1,0,0,0,0,0],'f4').tofile(f); np.array([0,-6,1],'f4').tofile(f)
    subprocess.run([B+'bake',B+'aoa.in',B+'aoa.out','160','2'],check=True,stdout=subprocess.DEVNULL); a=np.fromfile(B+'aoa.out','f4',nv*3).reshape(-1,3)[:n0].mean(1); os.remove(B+'aoa.in'); os.remove(B+'aoa.out'); return np.clip(a,0,1)
def salva(nome,nodi,V,AO,meta):
    vo=[];idx=[];out=[];nv=ni=0; rm=np.full(len(V['P']),-1); names=list(nodi); lim=float(np.abs(V['P']).max()); q_=max(5e-6,lim/32000)
    for i,n in enumerate(names):
        f=V['F'][V['K']==i].ravel(); u,first=np.unique(f,return_index=True); v=f[np.sort(first)]; rm[v]=np.arange(len(v)); idx.append(rm[f]+nv); vo.append(v); q=V['P'][v]; out.append(dict(n=n,f=int(ni),c=len(f),lo=q.min(0).round(4).tolist(),hi=q.max(0).round(4).tolist())); nv+=len(v); ni+=len(f)
    vo=np.concatenate(vo); k=Pack(); k.ints('p',np.round(V['P'][vo]/q_),16); k.ints('n',np.round(V['N'][vo]*127).clip(-127,127),8); k.ints('u',np.round(np.mod(V['U'][vo],1.0001).clip(0,1)*65535),16); k.ints('m',np.stack([np.round(AO[vo]*255),V['M'][vo]],1),8); k.ints('i',np.concatenate(idx).reshape(-1,1),32); k.save(G+nome+'.bin',dict(nodes=out,q=q_,nv=nv,ni=ni,tav=TAV,**meta)); print(nome,nv,'vertici',{n['n']:n['c']//3 for n in out},'ombra media',AO.mean().round(2),flush=True)
def posa_ruote(gom,cer,nome):
    """tabella delle quattro ruote al loro posto, per l'ombra della carrozzeria"""
    pulisci_=[]; tre=nome in macchine.TRE
    for sx,y in ((1,WB),(-1,WB),(1,-WB),(-1,-WB)):
        if tre and y>0 and sx<0: continue
        L=ruote.gomma('lisce',LARGA['s' if nome in macchine.STRETTE else 'a' if y>0 else 'p']); [move(o,(0 if tre and y>0 else sx*TR,y,WR),(0,0,0 if sx>0 else 180)) for o in L]; pulisci_+=L
    V=tabella({'r':pulisci_}); [bpy.data.objects.remove(o,do_unlink=True) for o in pulisci_]; return V['P'],V['N'],V['F']
def comune():
    pulisci(); nodi={}
    for t in('serie','lisce','tasselli','chiodi'):
        for k in('a','p','s'): nodi[f'gomma_{t}_{k}']=ruote.gomma(t,LARGA[k])
    for k in('a','p'): nodi[f'cerchio_buggy_{k}']=ruote.cerchio('buggy',LARGA[k])
    for t,l,r in(('serie',1,1),('lunga',1.95,1.0),('corta',.46,1.9)):
        P=spline([(0,0,0),(.0004,-.001,.04*l),(.001,-.004*l,.085*l),(.002,-.009*l,.125*l)],5); z=.125*l; y=-.009*l; nodi['antenna_'+t]=[tube('antenna',P,(lambda t_:.0011-.0004*t_) if t!='corta' else (lambda t_:.0026-.0004*t_),'antenna',7),lathe('antenna',[(0,z-.0015),(.0022,z-.0010),(.0026,z+.0012),(.0018,z+.0035),(0,z+.0040)],'acc',10,(.002,y,0))]
        if t=='lunga': nodi['antenna_'+t].append(tube('molla',[(math.cos(a)*.0024,math.sin(a)*.0024,.001+a/(2*math.pi)*.0020) for a in np.linspace(0,2*math.pi*6,60)],.0005,'cromo',5))
    nodi['spia']=[lathe('spia',[(0,.0052),(.0016,.0048),(.0026,.0034),(.0028,.0012),(.0028,0)],'spia',14),lathe('spia',[(.0028,.0016),(.0040,.0014),(.0042,0)],'nero',14)]
    V=tabella(nodi); AO=np.ones(len(V['P'])); names=list(nodi)
    for i,n in enumerate(names): # ognuno da solo, la gomma con il suo cerchio dentro
        s=V['K']==i; f=V['F'][s]; u,inv=np.unique(f,return_inverse=True)
        if n.startswith('gomma') or n.startswith('cerchio'):
            e=None
            if n.startswith('cerchio'): g=V['K']==names.index('gomma_serie_'+n[-1]); f2=V['F'][g]; u2,i2=np.unique(f2,return_inverse=True); e=(V['P'][u2],V['N'][u2],i2.reshape(-1,3))
            AO[u]=ombra(V['P'][u],V['N'][u],inv.reshape(-1,3),e,False)
    salva('comune',nodi,V,AO,{})
def auto(n):
    pulisci(); f,r=macchine.AUTO[n]; S=[o for o in f() if o is not None]; nodi={'corpo_'+n:[o for o in bpy.context.collection.objects if o.type=='MESH' and not o.name.startswith('cingolo')]}
    if n=='ruspa': nodi['cingolo_a']=[o for o in bpy.context.collection.objects if o.name.startswith('cingolo')]; nodi['cingolo_b']=[q for s in(-1,1) for q in macchine.cingolo(s,.5)]
    corpi=len(nodi)
    if r: 
        for k in(('s',) if n in macchine.STRETTE else ('a','p')): nodi[f'cerchio_{n}_{k}']=ruote.cerchio(r,LARGA[k])
    V=tabella(nodi); AO=np.ones(len(V['P'])); E=posa_ruote(None,None,n) if r else None
    for i,k in enumerate(nodi):
        s=V['K']==i; f=V['F'][s]; u,inv=np.unique(f,return_inverse=True); AO[u]=ombra(V['P'][u],V['N'][u],inv.reshape(-1,3),E if k.startswith('corpo') else None,not k.startswith('cerchio'))
    foto=os.path.exists(RADICE+f'game/assets/tex/livrea_{n}.jpg'); a=[o for o in S if o.name.startswith('presa')]; p=a[-1].data.vertices[0].co if a else (0,0,.08); salva(n,nodi,V,AO,dict(foto=foto,antenna=[round(float(x),4) for x in np.array([v.co for v in a[-1].data.vertices]).mean(0)] if a else None,tre=n in macchine.TRE,stretta=n in macchine.STRETTE))
def chiuse():
    import chiusure; pulisci(); nodi={n:f() for n,f in chiusure.TUTTE.items()}; V=tabella(nodi,.16); AO=np.ones(len(V['P']))
    for i,n in enumerate(nodi):
        if n=='freccia': continue
        f=V['F'][V['K']==i]; u,inv=np.unique(f,return_inverse=True); AO[u]=ombra(V['P'][u],V['N'][u],inv.reshape(-1,3),None,True)
    salva('chiusure',nodi,V,AO,{})
for n in (sys.argv[1:] or ['comune','chiusure',*macchine.AUTO]) if __name__=='__main__' else []: comune() if n=='comune' else chiuse() if n=='chiusure' else auto(n)
