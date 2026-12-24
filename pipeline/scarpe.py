"""scarpe e ciabatte: tomaia, suola, bordi, lacci. Coordinate della scarpa destra: Y verso la punta, tallone in y=0, X verso l'esterno, Z in alto. Ogni pezzo: (materiale, P, F a quattro lati, uv in metri)"""
import math, numpy as np
from scipy.interpolate import PchipInterpolator as Pc
_c=Pc([0,.10,.25,.45,.68,.86,1],[0,0,.012,.034,.006,-.032,-.052]); _h=Pc([0,.10,.25,.42,.55,.68,.80,.90,1],[.315,.318,.328,.334,.405,.482,.478,.455,.45])
def _mezza(t): t=np.asarray(t,float); return _h(np.clip(t,0,1))*np.sqrt(np.clip(1-np.clip((.115-t)/.115,0,1)**2,0,1))*np.sqrt(np.clip(1-np.clip((t-.78)/.22,0,1)**2.1,0,1))
FU=lambda t:_c(np.clip(t,0,1))+_mezza(t) # bordo esterno e interno della suola, in larghezze: punta e tallone tondi
FI=lambda t:_c(np.clip(t,0,1))-_mezza(t)
def griglia(R,chiusa=False):
    """file di punti -> facce a quattro lati"""
    n,m=len(R),len(R[0]); P=np.concatenate(R); F=[]
    for i in range(n-1):
        for j in range(m if chiusa else m-1): a=i*m+j; b=i*m+(j+1)%m; F.append([a,b,b+m,a+m])
    return P,np.array(F)
def tubo(C,r,k=8,chiuso=False):
    C=np.asarray(C,float); n=len(C); r=np.full(n,r) if np.isscalar(r) else np.asarray(r); T=np.gradient(C,axis=0) if not chiuso else np.roll(C,-1,0)-np.roll(C,1,0); T/=np.maximum(np.linalg.norm(T,axis=1,keepdims=True),1e-9); u=np.cross(T[0],[0,0,1.]); u=u if np.linalg.norm(u)>.1 else np.cross(T[0],[1.,0,0]); R=[]
    for i in range(n+(1 if chiuso else 0)): i%=n; u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u); v=np.cross(T[i],u); a=np.arange(k)/k*2*math.pi; R.append(C[i]+r[i]*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v))
    P,F=griglia(R,True); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.asarray(R).mean(1),axis=0),axis=1))]; U=np.stack([np.repeat(s,k),np.tile(np.arange(k)/k*2*math.pi*float(np.mean(r)),len(R))],1); return P,F,U
def liscio(P,k=6):
    """curva morbida per i punti dati"""
    P=np.asarray(P,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; from scipy.interpolate import CubicSpline; return CubicSpline(t,P)(np.linspace(0,t[-1],k*(len(P)-1)+1))
def bordo(t,L,W,k=1.0):
    y=t*L; xe=FU(t)*W; xi=FI(t)*W; c=(xe+xi)/2; h=(xe-xi)/2*k; yc=L*.5; return c-h,c+h,yc+(y-yc)*(1+(k-1)*W/L)
def suola(L,W,quote,mat,sotto=True,denti=0,tacco=None,n=44):
    """quote: [(z, quanto sporge)] dall'alto in basso. tacco: (fin dove, altezza dell'arco). denti: intagli lungo il bordo"""
    t=.5-.5*np.cos(np.linspace(0,math.pi,n)); R=[]
    for q,(z,k) in enumerate(quote):
        a,b,y=bordo(t,L,W,k); zz=np.full(n,float(z))
        if tacco and z<quote[0][0]-1e-6: # l'arco fra tacco e pianta sta sollevato
            u=np.clip((t-tacco[0])/.05,0,1)*np.clip((.60-t)/.12,0,1); zz=np.maximum(zz,z+(tacco[1])*u)
        if denti and q>=len(quote)//2: m=(np.arange(n)//2%2==0); a=np.where(m,a*1.0+(b-a)*0.0,a+.0022); b=np.where(m,b,b-.0022)
        R.append(np.concatenate([np.stack([b,y,zz],1),np.stack([a,y,zz],1)[::-1][1:-1]])) # le due punte una volta sola
    m=len(R[0]); P,F=griglia(R,True); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(R[0],axis=0),axis=1))]; U=np.concatenate([np.stack([s,np.full(m,z)],1) for z,_ in quote]); out=[(mat,P,F[:,::-1],U)]
    for r,giu in ((R[0],False),(R[-1],True)):
        if giu and not sotto: continue
        k=len(r)//2+1; A=r[:k]; B=np.concatenate([r[:1],r[::-1][:k-2],r[k-1:k]]); G=[A+(B-A)*w for w in (0,.25,.5,.75,1)]; P,F=griglia(G); out.append((mat if giu else mat+'!',P,F if not giu else F[:,::-1],P[:,:2])) # ! = sottopiede
    return out
def tomaia(L,W,z0,alto,mat,k=1.0,punta=2.3,taglio=None,n=52,m=33,spesso=.0028,t0=0,t1=1):
    """volta di stoffa o pelle sopra la suola. alto(t): altezza sopra z0; taglio(t): altezza del bordo dell'apertura (None = chiusa). Ritorna i pezzi e la linea dell'apertura"""
    t=t0+(t1-t0)*(.5-.5*np.cos(np.linspace(0,math.pi,n))) if t0==0 else t0+(t1-t0)*np.sin(np.linspace(0,math.pi/2,n)); R=[]
    for q in t:
        a,b,y=bordo(q,L,W,k); h=float(alto(q)); th=np.linspace(0,math.pi,m); e=2/punta; x=(a+b)/2+(b-a)/2*np.sign(np.cos(th))*np.abs(np.cos(th))**e; z=z0+h*np.sin(th)**e; R.append(np.stack([x,np.full(m,y),z],1))
    R=np.array(R); P,F=griglia(list(R)); s=np.cumsum(np.r_[np.zeros((1,m)),np.linalg.norm(np.diff(R,axis=0),axis=2)],0); g=np.cumsum(np.c_[np.zeros(n),np.linalg.norm(np.diff(R,axis=1),axis=2)],1); g=g-g[:,m//2][:,None]; U=np.stack([g.ravel(),s[:,m//2].repeat(m)],1); orlo=None
    if taglio is not None:
        # il bordo dell'apertura: per ogni sezione si scende fino alla quota di taglio, senza scalini
        tg=np.array([float(taglio(q)) for q in t]); mask=np.zeros((n,m),bool); Q=R.copy()
        for i in range(n):
            if tg[i]>=R[i,:,2].max()-z0-1e-4: continue
            for lato in (range(0,m//2+1),range(m-1,m//2-1,-1)):
                pr=None
                for j in lato:
                    if R[i,j,2]-z0>tg[i]:
                        if pr is not None: a_,b_=R[i,pr],R[i,j]; w=(tg[i]+z0-a_[2])/max(b_[2]-a_[2],1e-9); Q[i,j]=a_+(b_-a_)*w; mask[i,j]=True; ultimo=j
                        break
                    pr=j
        ap=np.zeros((n,m),bool)
        for i in range(n):
            js=np.flatnonzero(mask[i]); 
            if len(js)==2: ap[i,js[0]:js[1]]=True
        P=Q.reshape(-1,3); F=np.array([f for f in F if not (ap[f[0]//m,min(f[0]%m,f[1]%m)] or ap[f[2]//m,min(f[2]%m,f[3]%m)])]); dx=[Q[i,np.flatnonzero(mask[i])[0]] for i in range(n) if mask[i].sum()==2]; sx=[Q[i,np.flatnonzero(mask[i])[-1]] for i in range(n) if mask[i].sum()==2]; orlo=np.array(dx+sx[::-1]) if dx else None
    return [(mat,P,F[:,::-1],U)],orlo,R
def rovescio(p,mat,s=.0028):
    """la faccia interna di una tomaia, un po' piu dentro"""
    _,P,F,U=p; a,b,c,d=(P[F[:,i]] for i in range(4)); n=np.cross(c-a,d-b); N=np.zeros_like(P); [np.add.at(N,F[:,i],n) for i in range(4)]; N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9); return (mat,P-N*s,F[:,::-1],U)
def cresta(orlo,r,mat,k=9,giri=1,ruvido=0,seme=1):
    """bordo tondo lungo l'apertura (pelo, pelle cucita); ruvido: quanto e irregolare"""
    C=liscio(np.r_[orlo[::3],orlo[-1:]],4); rr=np.random.default_rng(seme); q=r*(1+ruvido*(rr.random(len(C))-.5)); P,F,U=tubo(C,q,k); 
    if ruvido: P=P+rr.normal(0,r*ruvido*.22,P.shape)
    return (mat,P,F,U)
def lacci(R,righe,mat,r=.0017,z=.0015,croce=True):
    """R: sezioni della tomaia (n,m,3); righe: indici di sezione; i lacci seguono la tomaia da un occhiello all'altro"""
    m=R.shape[1]; out=[]; a,b=int(m*.34),int(m*.66)
    def lungo(i0,j0,i1,j1): 
        q=[]; 
        for w in np.linspace(0,1,9): i=i0+(i1-i0)*w; j=j0+(j1-j0)*w; ii,jj=int(i),int(j); fi,fj=i-ii,j-jj; ii2,jj2=min(ii+1,len(R)-1),min(jj+1,m-1); p=(R[ii,jj]*(1-fi)*(1-fj)+R[ii2,jj]*fi*(1-fj)+R[ii,jj2]*(1-fi)*fj+R[ii2,jj2]*fi*fj); c=R[ii].mean(0); d=p-c; q.append(p+d/np.linalg.norm(d)*(z+.0035*math.sin(math.pi*w)))
        return np.array(q)
    for k,i in enumerate(righe):
        P,F,U=tubo(lungo(i,a,i,b),r,7); out.append((mat,P,F,U))
        if croce and k+1<len(righe): 
            for j0,j1 in ((a,b),(b,a)): P,F,U=tubo(lungo(i,j0,righe[k+1],j1),r*.95,7); out.append((mat,P,F,U))
    c=R[righe[0]][m//2]; n=np.array([0,-.35,1.0]); n/=np.linalg.norm(n)
    for s in (-1,1): # il fiocco e i capi
        P,F,U=tubo(liscio([c+n*.004,c+np.array([s*.017,.004,.012]),c+np.array([s*.031,-.003,.004]),c+np.array([s*.018,-.007,.0035]),c+n*.004],6),r,7); out.append((mat,P,F,U)); P,F,U=tubo(liscio([c+n*.004,c+np.array([s*.013,.010,.008]),c+np.array([s*.024,.026,-.006]),c+np.array([s*.030,.034,-.018])],6),r,7); out.append((mat,P,F,U))
    P,F,U=tubo(liscio([c+n*.001+np.array([-.004,0,0]),c+n*.006,c+n*.001+np.array([.004,0,0])],5),.0032,7); out.append((mat,P,F,U)); return out

def calzino(L,W,z0,H,mat,gonfia=0.0,gamba=1.0,onda=None,k=30,fino=None,passi=5,alza=0.0):
    """stivale: una calza di sezioni che dalla punta girano su per la gamba. H: altezza del bordo; gonfia: imbottitura; onda(s, i) aggiunge spessore. Ritorna il pezzo e gli anelli"""
    S=[(.985,.018,0,.010,.011),(.955,.024,0,.028,.020),(.885,.030,0,.041,.030),(.75,.036,0,.0495,.036),(.60,.041,5,.0480,.043),(.47,.050,20,.0425,.054),(.33,.070,45,.0410,.080),(.268,.098,67,.0430,.074),(.250,.128,82,.0450,.066),(.245,.165,90,.0480,.0620)]
    if H>.18: S+=[(.245,.165+(H-.165)*q,90,.0480+(.0165*gamba)*q,.0620+(.0130*gamba)*q) for q in (.33,.66,1)]
    S=np.array(S); S[:,3]*=W/.10; t=np.r_[0,np.cumsum(np.hypot(np.diff(S[:,0]*L),np.diff(S[:,1])))]; from scipy.interpolate import PchipInterpolator as Q_; n=passi*(len(S)-1)+1; C=Q_(t,S)(np.linspace(0,t[-1],n)); R=[]; b=np.arange(k)/k*2*math.pi
    for i,(y,z,g,a,h) in enumerate(C):
        g=math.radians(g); nn=np.array([0,math.sin(g),math.cos(g)]); e=gonfia*min(1,i/8)+(onda(i/(n-1),i) if onda else 0); c=np.array([0,y*L,z+alza*min(1,max(0,(g-1.2)/.3))]); xc=(FU(min(y,1))+FI(min(y,1)))/2*W*(1-min(1,g/1.0)); P=c+np.array([xc,0,0])+np.cos(b)[:,None]*np.array([a+e,0,0])+np.sin(b)[:,None]*nn*(h+e); P[:,2]=np.maximum(P[:,2],z0-.002); R.append(P)
    if fino: R=[r for r in R if r[:,2].mean()<fino]
    P,F=griglia(R,True); s=np.r_[0,np.cumsum([np.linalg.norm(R[i+1].mean(0)-R[i].mean(0)) for i in range(len(R)-1)])]; U=np.stack([np.tile(b/(2*math.pi)*.32,len(R)),np.repeat(s,k)],1); q=U[F]; q[:,:,0]=np.where(q[:,:,0].max(1,keepdims=True)-q[:,:,0]>.16,q[:,:,0]+.32,q[:,:,0]); return (mat,P,F,q),R
def anello(r,mat,g=.006,k=8): P,F,U=tubo(r,g,k,True); return (mat,P,F,U)
