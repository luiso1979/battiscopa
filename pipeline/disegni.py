"""tappeti e cieli delle case nuove -> game/assets/tex. python disegni.py <casa>"""
from radice import RADICE
from caso import scelto
from PIL import Image, ImageFilter
import numpy as np, cv2, sys
O=RADICE+'game/assets/tex/'
def nz(h,w,s,r): return np.asarray(Image.fromarray((r.random((max(2,h//s),max(2,w//s)))*255).astype('u1')).resize((w,h),Image.BICUBIC),'f4')/255
def salva(a,n): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+n,quality=88); print(n,a.shape)
def annodato(w,h,pal,seme,bordi=(1,2,0),motivo=11,campo=0,scala=5,rombi=3):
    """tappeto annodato: un quarto disegnato a nodi e specchiato, cornici a gradini, medaglioni a rombo. w,h in nodi"""
    r=np.random.default_rng(seme); W,H=w//2,h//2; a=np.full((H,W),campo); y,x=np.mgrid[0:H,0:W]; b=np.minimum(x,y)
    # piccoli motivi ripetuti nel campo
    m=motivo; t=r.integers(0,len(pal),(m,m)); t=np.where(t==t.T,t,t.T); q=np.abs(np.arange(m)-m//2); d=q[:,None]+q[None]; T=np.where(d<m*.16,3,np.where(d<m*.34,4,np.where((d>m*.56)&(d<m*.66),2,campo))); X,Y=(W-1-x)%m,(H-1-y)%m; k=((W-1-x)//m+(H-1-y)//m)%2; a=np.where(k==0,T[Y,X],np.where((X==m//2)|(Y==m//2),np.where(d[Y,X]<3,4,campo),campo))
    # medaglioni
    for i in range(rombi):
        cy=(H-1)-i*(2*H//max(1,rombi)) if rombi>1 else H-1; dd=np.abs(x-(W-1))/W*1.15+np.abs(y-cy)/(H/max(1,rombi))*.95
        for lim,c in ((.98,1),(.90,2),(.80,3),(.64,0),(.52,4),(.40,1),(.28,2),(.14,3)): a=np.where(np.floor(dd*W/2)/(W/2)<lim,c,a)
    # cornici
    e=max(4,W//5); 
    for i,(lo,hi,c) in enumerate(((0,.10,bordi[0]),(.10,.18,2),(.18,.72,bordi[1]),(.72,.80,2),(.80,1.0,bordi[0]))): a=np.where((b>=lo*e)&(b<hi*e),c,a)
    s=np.where(x<y,y,x); v=np.abs(((s)%9)-4); c0=(b-.45*e); a=np.where((np.abs(c0)<.22*e)&(np.abs(c0)<(4-v)*.9),3,a); a=np.where((np.abs(c0)<.10*e)&(v<1.5),4,a)
    a=np.block([[a,a[:,::-1]],[a[::-1],a[::-1,::-1]]]); P=np.array(pal,'f4'); im=P[a]; hh,ww=a.shape
    im*= (.86+.28*r.random((hh,1,1)))*(.93+.14*r.random((hh,ww,1))); im=cv2.resize(im,(ww*scala,hh*scala),interpolation=cv2.INTER_NEAREST); im=cv2.GaussianBlur(im,(0,0),scala*.32); im*=(.82+.36*nz(hh*scala,ww*scala,scala,r)[...,None]); usura=nz(hh*scala,ww*scala,scala*28,r)[...,None]; return im*(.80+.36*usura)
def berbero(w,h,seme,chiaro=(228,219,202),scuro=(54,48,46),passo=150,sp=9):
    r=np.random.default_rng(seme); y,x=np.mgrid[0:h,0:w].astype('f4'); j=14*(nz(h,w,80,r)-.5)*2+6*(nz(h,w,20,r)-.5)*2; p=(x+j)/passo; q=(y+j)/(passo*1.25); d1=np.abs(((p+q)%1)-.5); d2=np.abs(((p-q)%1)-.5); ln=np.minimum(.5-d1,.5-d2)*passo; k=np.clip((ln-sp*.5)/3,0,1)[...,None]; b=np.array(chiaro)*(.90+.16*nz(h,w,5,r)[...,None]+.05*nz(h,w,150,r)[...,None]); n=np.array(scuro)*(.85+.4*nz(h,w,5,r)[...,None]); return n*(1-k)+b*k
def cielo(C):
    """radice della luce, tagliata: il gioco la rimette al quadrato"""
    Z=C.SOLE; a=cv2.imread(RADICE+'assets_src/hdri/'+Z['hdri'],cv2.IMREAD_UNCHANGED)[:,:,::-1]; a=cv2.resize(a,(2048,1024),interpolation=cv2.INTER_AREA); a=np.roll(a,int(round(Z.get('gira',0)*2048)),1)*np.array(Z.get('tinta',(1,1,1)),'f4')*Z.get('foto',1.0); g=a.mean(2,keepdims=True); a=np.maximum(g+(a-g)*Z.get('sat',1.0),0); Image.fromarray((np.sqrt(np.clip(a,0,1))*255).astype('u1')).save(O+Z['cielo'],quality=86); print(Z['cielo'])
def loft():
    salva(annodato(400,138,[(116,26,24),(24,30,58),(206,188,152),(168,104,44),(48,78,80)],5,rombi=1,motivo=17,scala=4),'tappeto_loft_persiano.jpg'); salva(berbero(1160,1000,2),'tappeto_loft_berbero.jpg')
def pelo(n,col,seme,macchie=.10):
    r=np.random.default_rng(seme); return np.array(col)*(.88+.10*nz(n,n,6,r)[...,None]+macchie*nz(n,n,120,r)[...,None])
def villetta():
    salva(pelo(1024,(233,221,198),4),'tappeto_villetta_pelo.jpg'); a=np.asarray(Image.open(RADICE+'assets_src/tex/leopardo/diff.jpg').convert('RGB').resize((560,560),Image.LANCZOS),'f4'); a=np.tile(a,(3,4,1))[:1072,:2240]; y,x=np.mgrid[0:1072,0:2240]; b=np.minimum(np.minimum(x,2239-x),np.minimum(y,1071-y)); a=np.where((b<34)[...,None],np.array((38,26,20)),a); salva(a*1.08,'tappeto_villetta_leopardo.jpg')
def nordico(w,h,seme=6,rosso=(138,20,24),panna=(232,222,202),scuro=(26,44,38)):
    """passatoia a maglia con le stelle a otto punte; w,h in nodi"""
    r=np.random.default_rng(seme); a=np.zeros((h,w),int); Y,X=np.mgrid[0:h,0:w]
    def stella(cx,cy,n,c):
        for j in range(-n,n+1):
            for i in range(-n,n+1):
                p,q=abs(i),abs(j); m=max(p,q); k=min(p,q)
                if m<=n and p!=q and (k<=n-m if m>n//2 else k>=0) and not (p==0 or q==0) and 0<=cy+j<h and 0<=cx+i<w: a[cy+j,cx+i]=c
    for k,cy in enumerate(range(36,h-26,27)): stella(w//2,cy,10,1); [stella(x,cy,5,1) for x in (15,w-16)]; [stella(x,cy+13,3,1) for x in (w//2-13,w//2+13) if cy+16<h-14]; a[min(h-1,cy+13),::2]=np.where(a[min(h-1,cy+13),::2]==0,1,a[min(h-1,cy+13),::2]) if cy+18<h-14 else a[min(h-1,cy+13),::2]
    b=np.minimum(np.minimum(X,w-1-X),np.minimum(Y,h-1-Y)); t=np.where(np.minimum(Y,h-1-Y)<np.minimum(X,w-1-X),X,Y); a=np.where(b<8,2,a); a=np.where((b>=2)&(b<6)&(np.abs((t%8)-4)>=(b-1)),1,a); a=np.where(b==8,1,a); P=np.array((rosso,panna,scuro),'f4')
    im=P[a]*(.88+.24*r.random((h,w,1))); s=6; im=cv2.resize(im,(w*s,h*s),interpolation=cv2.INTER_NEAREST); im=cv2.GaussianBlur(im,(0,0),1.6); return im*(.84+.32*nz(h*s,w*s,s,r)[...,None])*(.88+.22*nz(h*s,w*s,s*22,r)[...,None])
def baita(): salva(pelo(1024,(226,214,194),7,.13),'tappeto_baita_pelo.jpg'); salva(nordico(66,180),'tappeto_baita_nordico.jpg')
def logoro(a,seme,forza=1.0):
    """consuma un tappeto: trama scoperta dove si cammina, macchie, colori spenti"""
    r=np.random.default_rng(seme); h,w=a.shape[:2]; k=.5*nz(h,w,max(8,h//5),r)+.3*nz(h,w,max(6,h//16),r)+.2*nz(h,w,max(4,h//60),r); m=np.clip((k-.56)*6*forza,0,1)[...,None]; tr=np.array((104,88,64),'f4')*(.8+.4*nz(h,w,3,r)[...,None]); g=a.mean(2,keepdims=True); a=g+(a-g)*.55; mac=np.clip((nz(h,w,max(8,h//7),r)-.70)*5,0,1)[...,None]; return (a*(1-m*.75)+tr*m*.75)*(1-.45*mac)
def villa():
    salva(logoro(annodato(64,160,[(66,16,20),(20,22,34),(150,130,96),(110,64,28),(30,48,44)],21,rombi=2,motivo=13,scala=6),1),'tappeto_villa_corsia.jpg'); salva(logoro(annodato(300,196,[(58,14,20),(18,20,36),(148,128,94),(104,60,26),(28,46,48)],22,rombi=1,motivo=15,scala=5),2,1.15),'tappeto_villa_salone.jpg')
    a=annodato(220,220,[(24,36,34),(60,16,20),(146,126,92),(98,58,28),(20,22,34)],23,rombi=1,motivo=15,scala=5); salva(logoro(a,3),'tappeto_villa_tondo.jpg')
if __name__=='__main__':
    C=scelto(); f=globals().get(C.ID); f and f(); cielo(C)
