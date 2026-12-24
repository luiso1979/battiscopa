"""foto fatte apposta per la baita: rametti d'abete (anche con la neve), carte da regalo, tartan. -> assets_src/tex/<nome>/diff.jpg nor.jpg rough.jpg (alpha.png). python natale.py"""
from radice import RADICE
import numpy as np, cv2, os, math
T=RADICE+'assets_src/tex/'; R=np.random.default_rng(5)
def scrivi(n,rgb,ru=.6,nor=None,alpha=None):
    os.makedirs(T+n,exist_ok=True); h,w=rgb.shape[:2]; cv2.imwrite(T+n+'/diff.jpg',np.clip(rgb,0,255).astype('u1')[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,93]); nor=np.full((h,w,3),(128,128,255),'u1') if nor is None else nor; cv2.imwrite(T+n+'/nor.jpg',nor[:,:,::-1],[cv2.IMWRITE_JPEG_QUALITY,93]); ru=np.full((h,w),ru,'f4') if np.isscalar(ru) else ru; cv2.imwrite(T+n+'/rough.jpg',(np.clip(ru,0,1)*255).astype('u1'),[cv2.IMWRITE_JPEG_QUALITY,93])
    if alpha is not None: cv2.imwrite(T+n+'/alpha.png',(np.clip(alpha,0,1)*255).astype('u1'))
    print(n,rgb.shape)
def rumore(h,w,s,r=R): return cv2.resize(r.random((max(2,h//s),max(2,w//s))).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)
def rilievo(z,k):
    gx=cv2.Sobel(z,cv2.CV_32F,1,0,ksize=3)*k; gy=-cv2.Sobel(z,cv2.CV_32F,0,1,ksize=3)*k; n=np.stack([-gx,-gy,np.ones_like(z)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); return ((n*.5+.5)*255).astype('u1')
# ---------------------------------------------------------------- rametti
def rametti():
    b=RADICE+'assets_src/models/fir_sapling_medium/textures/fir_sapling_medium_twigs_'; d=cv2.imread(b+'diff_1k.jpg')[:,:,::-1].astype('f4'); n=cv2.imread(b+'nor_gl_1k.jpg')[:,:,::-1]; ar=cv2.imread(b+'arm_1k.jpg')[:,:,::-1]; H,W=d.shape[:2]; m=d.max(2); m[:, :int(W*.17)]=0; m[int(H*.76):,int(W*.17):int(W*.30)]=0; al=np.clip((m-14)/22,0,1); k=(al>.3).astype('u1'); k=cv2.dilate(k,np.ones((7,7),'u1')); nc,lab,st,_=cv2.connectedComponentsWithStats(k); L=sorted([tuple(st[i][:5]) for i in range(1,nc) if st[i][4]>2500 and st[i][1]<H*.7],key=lambda q:-q[3])[:4]; print('rametti',L); S=512; A=np.zeros((2*S,2*S),'f4'); D=np.zeros((2*S,2*S,3),'f4'); N=np.full((2*S,2*S,3),(128,128,255),'f4'); G=np.full((2*S,2*S),.6,'f4')
    for i,(x,y,w,h,_) in enumerate(L):
        s=min((S-24)/h,(S-16)/w); q=(max(1,int(w*s)),int(h*s)); X,Y=(i%2)*S+(S-q[0])//2,(i//2)*S+S-8-q[1]; f=lambda a:cv2.resize(a[y:y+h,x:x+w],q,interpolation=cv2.INTER_CUBIC); A[Y:Y+q[1],X:X+q[0]]=f(al*(lab==lab[y:y+h,x:x+w][k[y:y+h,x:x+w]>0].max() if 0 else al)); D[Y:Y+q[1],X:X+q[0]]=f(d); N[Y:Y+q[1],X:X+q[0]]=f(n.astype('f4')); G[Y:Y+q[1],X:X+q[0]]=f(ar[:,:,1].astype('f4')/255)
    # il colore si allarga oltre il bordo: niente orlo nero
    def spandi(D,A): z=(A<.5).astype('u1'); _,l=cv2.distanceTransformWithLabels(z,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); P=np.zeros((l.max()+1,3),'f4'); P[l[z==0]]=D[z==0]; return P[l]
    D1=spandi(D,A); scrivi('rametto',D1,G,N.astype('u1'),A)
    ne=np.clip((rumore(2*S,2*S,26)*.55+rumore(2*S,2*S,9)*.45-.40)*7,0,1); al2=cv2.GaussianBlur(cv2.dilate(A,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))),(0,0),3); neve=np.clip(al2*1.3,0,1)*ne; A2=np.maximum(A,(neve>.45)*neve); z=cv2.GaussianBlur(neve,(0,0),4); bianco=np.array((226,234,244),'f4')*(.90+.12*rumore(2*S,2*S,5))[...,None]; D2=spandi(D,A)*(1-neve[...,None])*.8+bianco*neve[...,None]; scrivi('rametto_neve',D2,np.where(neve>.4,.55,G),rilievo(z,2.2),A2)
# ---------------------------------------------------------------- carte da regalo, 512 x 512, si ripetono
def carta(n,f,lucida=.35):
    S=512; y,x=np.mgrid[0:S,0:S].astype('f4'); c=f(x,y,S); g=1+.05*(rumore(S,S,3)[...,None]-.5)+.06*(rumore(S,S,120)[...,None]-.5); piega=rumore(S,S,90)+.4*rumore(S,S,30); scrivi(n,c*g,lucida+.12*(rumore(S,S,40)-.5),rilievo(piega,1.1))
def stelle(x,y,S,n,r,seme,punte=5,buco=.45,rot=None):
    """maschera di stelle sparse su un reticolo sfalsato che si ripete"""
    m=np.zeros((S,S),'f4'); p=S/n; q=np.random.default_rng(seme)
    for j in range(n):
        for i in range(n):
            cx,cy=(i+.5+(j%2)*.5)*p,(j+.5)*p; a0=q.uniform(0,6.28) if rot is None else rot
            for ox in(-S,0,S): dx,dy=x-cx-ox,y-cy; d=np.hypot(dx,dy); a=(np.arctan2(dy,dx)+a0)%(2*math.pi/punte)-math.pi/punte; R_=r*(math.cos(math.pi/punte)*buco)/(np.cos(math.pi/punte-np.abs(a))*(1-(1-buco)*(1-np.abs(a)/(math.pi/punte)))+1e-6) if 0 else r*(buco+(1-buco)*np.clip(np.abs(a)/(math.pi/punte),0,1)**1.0*0+(1-buco)*np.clip(1-np.abs(np.abs(a)-math.pi/punte)/(math.pi/punte),0,1)**1.6); m=np.maximum(m,np.clip((R_-d)/1.5,0,1))
    return m
def fiocchi(x,y,S,n,r,seme):
    m=np.zeros((S,S),'f4'); p=S/n; q=np.random.default_rng(seme)
    for j in range(n):
        for i in range(n):
            cx,cy=(i+.5+(j%2)*.5)*p,(j+.5)*p; a0=q.uniform(0,1); rr=r*q.uniform(.75,1.15)
            for ox in(-S,0,S):
                dx,dy=x-cx-ox,y-cy; d=np.hypot(dx,dy)
                if d.min()>rr: continue
                a=np.arctan2(dy,dx)+a0; b=np.abs(((a+math.pi/6)%(math.pi/3))-math.pi/6); u,v=d*np.cos(b),d*np.sin(b); L=np.clip((rr*.055+.6-v),0,1)*(u<rr)
                for k in (.45,.72): L=np.maximum(L,np.clip(rr*.045+.6-np.abs((u-rr*k)-v*.75),0,1)*(v<rr*.30*(1.2-k)))
                m=np.maximum(m,L)
    return m
def mischia(a,b,m): return np.array(a,'f4')*(1-m[...,None])+np.array(b,'f4')*m[...,None]
def tartan(x,y,S,fondo=(150,18,22),A=((26,60,38),(24,30,58)),filo=(236,214,150)):
    f=lambda t:(np.where((t%256)<74,1,0),np.where(((t%256)>112)&((t%256)<142),1,0),np.where((np.abs((t%256)-168)<3)|(np.abs((t%256)-210)<2),1,0)); c=np.zeros((S,S,3),'f4')+np.array(fondo,'f4')
    for t in (x,y):
        a,b,d=f(t); c=c*(1-.52*a[...,None])+np.array(A[0],'f4')*.52*a[...,None]; c=c*(1-.55*b[...,None])+np.array(A[1],'f4')*.55*b[...,None]; c=c*(1-.6*d[...,None])+np.array(filo,'f4')*.6*d[...,None]
    return c*(1+.10*((x+y)%4<2)[...,None]-.05)
def carte():
    carta('carta_righe',lambda x,y,S:mischia((176,20,26),(240,232,218),np.clip(np.sin((x+y)*2*math.pi*8/S)*9+.5,0,1)))
    carta('carta_stelle',lambda x,y,S:mischia((18,70,44),(222,176,84),stelle(x,y,S,6,26,3)),.30)
    carta('carta_fiocchi',lambda x,y,S:mischia((28,58,112),(232,240,248),fiocchi(x,y,S,4,52,4)),.30)
    carta('carta_puntini',lambda x,y,S:mischia((196,28,34),(248,240,228),np.clip(13-np.hypot(((x+(np.floor(y/64)%2)*32)%64)-32,(y%64)-32),0,1)),.32)
    carta('carta_oro',lambda x,y,S:mischia((206,158,70),(250,236,196),np.clip(np.sin(x*2*math.pi*6/S)*np.sin(y*2*math.pi*6/S)*8-3,0,1)),.22)
    carta('carta_avana',lambda x,y,S:mischia((176,136,92),(120,28,30),stelle(x,y,S,5,20,9,6,.35)),.8)
    S=512; y,x=np.mgrid[0:S,0:S].astype('f4'); t=tartan(x,y,S); lana=rumore(S,S,2); scrivi('tartan',t*(.86+.28*lana[...,None]),.95,rilievo(lana+.6*rumore(S,S,4),1.0))
# ---------------------------------------------------------------- notte in montagna: stelle vere, il resto dipinto
def notte(luna=(.34,-.84,.42)):
    W,H=2048,1024; a=cv2.imread(RADICE+'assets_src/hdri/qwantani_night_puresky_2k.hdr',cv2.IMREAD_UNCHANGED)[:,:,::-1].astype('f4'); a=cv2.resize(a,(W,H)); r=np.random.default_rng(3); v,u=np.mgrid[0:H,0:W].astype('f4'); u=(u+.5)/W; el=90-180*(v+.5)/H; az=(u-.5)*2*math.pi; ce=np.cos(np.radians(el)); D=np.stack([np.sin(az)*ce,-np.cos(az)*ce,np.sin(np.radians(el))],-1); L=np.array(luna,'f4'); L/=np.linalg.norm(L)
    t=np.clip(el/90,0,1)[...,None]; cielo=np.array((.0085,.0150,.036))*(t**.55)+np.array((.030,.046,.082))*(1-t**.55); st=np.clip(a-cv2.GaussianBlur(a,(0,0),3),0,20); st*=np.clip((el-9)/12,0,1)[...,None]; vl=cv2.GaussianBlur(a,(0,0),9); vl=np.clip(vl-np.median(vl[:300],axis=(0,1)),0,1)*np.clip((el-32)/25,0,1)[...,None]; c=cielo+st*.030*np.array((.9,.97,1.1))+vl*np.array((.020,.021,.028))
    d=np.degrees(np.arccos(np.clip(D@L,-1,1))); c+=np.array((.62,.70,.88))*(1.4*np.clip((.62-d)/.10,0,1)*(.8+.3*nz2(W,H,9,r)))[...,None]+np.array((.10,.125,.18))*(.35*np.exp(-(d/3.2)**1.1)+.10*np.exp(-d/16))[...,None]
    # montagne: un terreno frattale vero, guardato in tondo dalla terrazza
    N=3072; q=np.random.default_rng(23); PX=24000/N; g=lambda n:cv2.resize(q.random((n,n)).astype('f4'),(N,N),interpolation=cv2.INTER_CUBIC); cr=np.zeros((N,N),'f4'); am=1.; pe=np.ones((N,N),'f4')
    for n in (5,10,20,40,80,160,320,640,1280): k=1-np.abs(2*g(n)-1); k=k*k; cr+=k*am*pe; pe=np.clip(k*1.5,.15,1.15); am*=.52
    cr/=cr.max(); y,x=np.mgrid[0:N,0:N].astype('f4'); X,Y=(x-N/2)*PX,(N/2-y)*PX; dd=np.hypot(X,Y); ss=lambda a_,b_,t_:(lambda k:k*k*(3-2*k))(np.clip((t_-a_)/(b_-a_),0,1)); Z=-420*ss(300,1500,dd)+cr*(260*ss(400,2200,dd)+2350*ss(3000,7800,dd)); gy,gx=np.gradient(Z,PX); nn=np.stack([-gx,gy,np.ones_like(Z)],-1); nn/=np.linalg.norm(nn,axis=-1,keepdims=True); lu=np.clip(nn@L,0,1); ripido=np.clip((.70-nn[...,2])*7+(g(500)-.5)*1.1,0,1)*.85; alt=np.clip((620-Z+g(300)*260-130)/120,0,1); fitto=np.clip(alt*(.75+.5*g(700)),0,1)
    W0,H0=W,H; W,H=2*W,2*H; om=np.full(W,-90.); m=np.zeros((H,W,1),'f4'); mont=np.zeros((H,W,3),'f4'); A=((np.arange(W)+.5)/W-.5)*2*math.pi; dist=350.; fo=np.array((.026,.038,.068)); righe=np.arange(H)
    while dist<11800:
        ix=np.clip(((np.sin(A)*dist)/PX+N/2).astype(int),0,N-1); iy=np.clip((N/2+(np.cos(A)*dist)/PX).astype(int),0,N-1); z=Z[iy,ix]+(fitto[iy,ix]*q.uniform(6,24,W) if dist<5200 else 0); e=np.degrees(np.arctan2(z-30,dist)); ne=np.array((.105,.130,.185))*(.10+1.25*lu[iy,ix])[:,None]; ro=np.array((.018,.022,.034))*(.4+1.2*lu[iy,ix])[:,None]; bo=np.array((.0052,.0085,.0130))*(.6+1.6*lu[iy,ix]*q.uniform(.3,.7,W))[:,None]; co=ne*(1-ripido[iy,ix])[:,None]+ro*ripido[iy,ix][:,None]; co=co*(1-fitto[iy,ix])[:,None]+bo*fitto[iy,ix][:,None]; h=(1-math.exp(-dist/15000))*.9; co=co*(1-h)+fo*h
        vis=e>om; r0=np.clip((90-e)/180*H,0,H-1); r1=np.clip((90-om)/180*H,0,H-1); K=(righe[:,None]>=np.floor(r0)[None])&(righe[:,None]<np.ceil(r1)[None])&vis[None]&(m[...,0]==0); mont=np.where(K[...,None],co[None],mont); m[K]=1; om=np.maximum(om,e); dist*=1.0045
    mont=np.where((mont.sum(-1)>0)[...,None],mont,fo).astype('f4'); W,H=W0,H0; m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA)[...,None]; mont=cv2.resize(mont,(W,H),interpolation=cv2.INTER_AREA); c=c*(1-m)+mont*m
    # un paese in fondo alla valle
    for i in range(60):
        uu=r.normal(.33,.016) if i<38 else r.normal(.66,.020); e=r.uniform(-2.2,.6); x,y=int(uu*W),int((90-e)/180*H); c[y,x]=np.array((.9,.52,.20))*r.uniform(.15,.9)
    sotto=np.clip(-el/3,0,1)[...,None]; c=c*(1-sotto)+np.array((.022,.030,.048))*sotto; c=np.maximum(c*(1+.05*(r.random((H,W,1))-.5)),0).astype('f4'); cv2.imwrite(RADICE+'assets_src/hdri/baita_notte.hdr',c[:,:,::-1]); im=np.clip(c*9,0,1)**(1/2.2); cv2.imwrite('/tmp/notte.jpg',(im[:,:,::-1]*255).astype('u1')); print('notte',c.mean((0,1)))
def nz2(W,H,s,r): return cv2.resize(r.random((H//s,W//s)).astype('f4'),(W,H),interpolation=cv2.INTER_CUBIC)
if __name__=='__main__': rametti(); carte(); notte()
