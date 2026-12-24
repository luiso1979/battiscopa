"""corpi umani dalla rete di MakeHuman (CC0, vedi CREDITS.md): forma e posa. Metri, Z in alto, guarda verso +Y, piedi a terra in (0,0).
Dati in assets_src/umani/ (fetch.py persone): 3dobjs/base.obj, targets/, rigs/standard/"""
from radice import RADICE
import os, gzip, json, math, itertools, numpy as np
D=os.environ.get('UMANI',RADICE+'assets_src/umani')+'/'
_base=None
def base():
    """vertici (dm, assi di MakeHuman), facce a quattro lati con gruppo, uv"""
    global _base
    if _base is None:
        V=[];F=[];FU=[];G=[];T=[];g=''
        for r in open(D+'3dobjs/base.obj'):
            p=r.split()
            if not p: continue
            if p[0]=='v': V.append([float(x) for x in p[1:4]])
            elif p[0]=='vt': T.append([float(x) for x in p[1:3]])
            elif p[0]=='g': g=p[1]
            elif p[0]=='f': q=[x.split('/') for x in p[1:]]; F.append([int(x[0])-1 for x in q]); FU.append([int(x[1])-1 if len(x)>1 and x[1] else 0 for x in q]); G.append(g)
        _base=(np.array(V),np.array(F),np.array(FU),np.array(G),np.array(T))
    return _base
def bersaglio(n):
    p=D+'targets/'+n+'.target.gz'
    if not os.path.exists(p): return None
    a=np.array([[float(x) for x in l.split()] for l in gzip.open(p,'rt') if l.strip() and not l.startswith('#')]).reshape(-1,4); return a[:,0].astype(int),a[:,1:4]
def forma(sesso='male',eta=.6,muscoli=.5,peso=.5,altezza=.5,proporzioni=.6,altri=()):
    """come i cursori di MakeHuman: eta .5 giovane, 1 vecchio; muscoli, peso, altezza e proporzioni .5 = media"""
    V=base()[0].copy(); A=[('young',1-(eta-.5)*2),('old',(eta-.5)*2)]; S=[(sesso,1.0)]
    lati=lambda v,a,b,c:[(a,1-v*2),(b,v*2)] if v<.5 else [(b,1-(v-.5)*2),(c,(v-.5)*2)]; M=lati(muscoli,'minmuscle','averagemuscle','maxmuscle'); P=lati(peso,'minweight','averageweight','maxweight'); L=[]
    for (s,a),(e,b) in itertools.product(S,A):
        L.append((f'macrodetails/caucasian-{s}-{e}',a*b))
        for (m,c),(w,d) in itertools.product(M,P):
            k=a*b*c*d; L.append((f'macrodetails/universal-{s}-{e}-{m}-{w}',k))
            if altezza!=.5: L.append((f'macrodetails/height/{s}-{e}-{m}-{w}-'+('maxheight' if altezza>.5 else 'minheight'),k*abs(altezza-.5)*2))
            if proporzioni!=.5: L.append((f'macrodetails/proportions/{s}-{e}-{m}-{w}-'+('idealproportions' if proporzioni>.5 else 'uncommonproportions'),k*abs(proporzioni-.5)*2))
    for n,k in list(L)+list(altri):
        if k<1e-4: continue
        t=bersaglio(n)
        if t is None: print('manca',n); continue
        V[t[0]]+=t[1]*k
    return V
# ---------------------------------------------------------------- ossa
def ossa(V):
    J=json.load(open(D+'rigs/standard/rig.default.json')); J=J.get('bones',J); F,G=base()[1],base()[3]; cubo={}
    def punto(q):
        s=q['strategy']
        if s=='CUBE':
            n=q['cube_name']
            if n not in cubo: cubo[n]=V[np.unique(F[G==n])].mean(0)
            return cubo[n]
        if s=='VERTEX': return V[q['vertex_index']]
        return V[q['vertex_indices']].mean(0)
    return {n:dict(a=punto(b['head']),b=punto(b['tail']),su=b.get('parent') or None) for n,b in J.items()}
_pesi=None
def pesi(n_v):
    global _pesi
    if _pesi is None: _pesi=json.load(open(D+'rigs/standard/weights.default.json'))['weights']
    return _pesi
def rot(asse,gradi):
    a=np.asarray(asse,float); a=a/np.linalg.norm(a); t=math.radians(gradi); K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]); return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
def allinea(u,v):
    u=u/np.linalg.norm(u); v=v/np.linalg.norm(v); c=np.cross(u,v); s=np.linalg.norm(c); d=float(u@v)
    return np.eye(3) if s<1e-8 else rot(c,math.degrees(math.atan2(s,d)))
def posa(V,B,R):
    """R: osso -> rotazione 3x3 negli assi del mondo, attorno alla sua testa, sommata a quella di chi sta sopra. Ritorna i vertici in posa e la funzione che posa un punto di un osso"""
    M={}
    def mat(n):
        if n in M: return M[n]
        b=B[n]; A,t=mat(b['su']) if b['su'] in B else (np.eye(3),np.zeros(3)); r=R.get(n)
        if r is not None: t=A@(b['a']-r@b['a'])+t; A=A@r
        M[n]=(A,t); return M[n]
    W=pesi(len(V)); O=np.zeros_like(V); T=np.zeros(len(V))
    for n,w in W.items():
        if n not in B or not w: continue
        A,t=mat(n); w=np.array(w); i=w[:,0].astype(int); k=w[:,1]; ok=i<len(V); i,k=i[ok],k[ok]; O[i]+=(V[i]@A.T+t)*k[:,None]; T[i]+=k
    f=T>1e-6; O[f]/=T[f,None]; O[~f]=V[~f]; return O,mat
def mondo(V):
    """dai decimetri di MakeHuman ai metri del gioco: guarda verso +Y"""
    return np.stack([-V[:,0],V[:,2],V[:,1]],1)*.1
def braccio(B,l,mano,gomito):
    """due rotazioni che portano il polso in mano, con il gomito verso gomito (tutto in dm, assi MakeHuman)"""
    S,E,W=B[f'upperarm01.{l}']['a'],B[f'lowerarm01.{l}']['a'],B[f'wrist.{l}']['a']; a,b=np.linalg.norm(E-S),np.linalg.norm(W-E); T=np.asarray(mano,float); d=T-S; L=min(np.linalg.norm(d),(a+b)*.995); u=d/np.linalg.norm(d); T=S+u*L; x=(a*a-b*b+L*L)/(2*L); h=math.sqrt(max(0,a*a-x*x)); g=np.asarray(gomito,float); g=g-u*(g@u); g/=np.linalg.norm(g); E2=S+u*x+g*h
    R1=allinea(E-S,E2-S); R2=allinea(R1@(W-E),T-E2); return R1,R1.T@R2@R1,E2,T
# ---------------------------------------------------------------- pose
def _nocche(B,l): p=B[f'wrist.{l}']['a']; i,m=B[f'finger2-1.{l}']['a'],B[f'finger5-1.{l}']['a']; d=(B[f'finger3-1.{l}']['a']-p); n=np.cross(m-p,i-p); n=n if l=='L' else -n; d=d/np.linalg.norm(d); n=n-d*(n@d); n/=np.linalg.norm(n); return d,n # verso delle dita, palmo in fuori
def _giro(R,asse):
    """angolo di torsione di R attorno ad asse"""
    a=asse/np.linalg.norm(asse); u=np.cross(a,[1,0,0] if abs(a[0])<.8 else [0,1,0]); u/=np.linalg.norm(u); v=R@u; v=v-a*(v@a); v/=np.linalg.norm(v); return math.degrees(math.atan2(np.cross(u,v)@a,u@v))
def tende(R,B,l,mano,gomito,dita,palmo):
    """mano (polso) in un punto, con le dita verso dita e il palmo rivolto a palmo"""
    R1,R2,_,_=braccio(B,l,mano,gomito); R[f'upperarm01.{l}']=R1; R[f'lowerarm01.{l}']=R2; A=R1@R2; d,n=_nocche(B,l); dt=np.asarray(dita,float); dt/=np.linalg.norm(dt); nt=np.asarray(palmo,float); nt=nt-dt*(nt@dt); nt/=np.linalg.norm(nt); F0=np.stack([d,n,np.cross(d,n)],1); F1=np.stack([dt,nt,np.cross(dt,nt)],1); r=A.T@(F1@F0.T); ax=B[f'wrist.{l}']['a']-B[f'lowerarm01.{l}']['a']; t=_giro(r,ax); m=rot(ax,t*.5); R[f'lowerarm02.{l}']=m; R[f'wrist.{l}']=m.T@r
def chiudi(R,B,l,angoli,pollice=(0,0,0)):
    """piega le dita verso il palmo: angoli {2:(a,b,c),...,5:...}; pollice: (verso il palmo, piega, piega)"""
    d,n=_nocche(B,l)
    for k,q in angoli.items():
        for j,g in enumerate(q,1):
            b=B[f'finger{k}-{j}.{l}']; u=b['b']-b['a']; R[f'finger{k}-{j}.{l}']=rot(np.cross(u,n),g)
    b=B[f'finger1-1.{l}']; u=b['b']-b['a']; R[f'finger1-1.{l}']=rot(np.cross(u,n),pollice[0])
    for j in (2,3): b=B[f'finger1-{j}.{l}']; u=b['b']-b['a']; q=np.cross(u,np.cross(n,d) if l=='L' else np.cross(d,n)); R[f'finger1-{j}.{l}']=rot(q,pollice[j-1])
def telecomando_in_mano(B,quota=None,avanti=3.0,largo=.95,testa=26,gambe=-3,schiena=4):
    """in piedi, telecomando davanti alla pancia, sguardo a terra. quota: altezza dei polsi (dm, 0 = bacino)"""
    R={}; q=B['spine03']['a'][1]+.55 if quota is None else quota
    for l,s in (('L',1),('R',-1)):
        tende(R,B,l,(s*largo,q,avanti),(s*.55,-1,-.25),(-s*.30,-.02,1),(-s*1,.05,-.25)); chiudi(R,B,l,{2:(34,42,30),3:(46,52,34),4:(52,56,36),5:(56,56,38)},(14,18,22)); R[f'clavicle.{l}']=rot((0,0,1),-s*2)
        R[f'upperleg01.{l}']=rot((0,0,1),s*gambe); R[f'foot.{l}']=rot((0,0,1),-s*gambe)@rot((0,1,0),s*7)
    R['spine03']=rot((1,0,0),schiena); R['neck01']=rot((1,0,0),testa*.35); R['head']=rot((1,0,0),testa*.65); return R
def a_terra(P,rif): return P-np.array([0,0,rif])
