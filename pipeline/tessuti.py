"""due stoffe disegnate qui: cotone a fiorellini e maglia norvegese. Ripetibili. -> assets_src/tex/{fiorellini,norvegese}/"""
from radice import RADICE
from PIL import Image, ImageDraw
import numpy as np, math, random, os, shutil
T=RADICE+'assets_src/tex/'; W=2048
def fiorellini():
    im=Image.new('RGB',(W,W),(38,52,92)); d=ImageDraw.Draw(im); r=random.Random(11); messi=[]
    def ovunque(f,x,y,R):
        for dx in(-W,0,W):
            for dy in(-W,0,W):
                if -R<x+dx<W+R and -R<y+dy<W+R: f(x+dx,y+dy)
    def fiore(x,y,k,a0,c,cu):
        for i in range(5): a=a0+i*2*math.pi/5; px,py=x+math.cos(a)*k*.55,y+math.sin(a)*k*.55; d.ellipse([px-k*.42,py-k*.42,px+k*.42,py+k*.42],fill=c); d.line([(x,y),(x+math.cos(a)*k*.8,y+math.sin(a)*k*.8)],fill=tuple(int(v*.82) for v in c),width=max(2,int(k*.06)))
        d.ellipse([x-k*.24,y-k*.24,x+k*.24,y+k*.24],fill=cu)
    def foglia(x,y,k,a,c): P=[(x+math.cos(a)*t*k-math.sin(a)*s*k*.26*math.sin(math.pi*t),y+math.sin(a)*t*k+math.cos(a)*s*k*.26*math.sin(math.pi*t)) for s,L in((1,[i/8 for i in range(9)]),(-1,[1-i/8 for i in range(9)])) for t in L]; d.polygon(P,fill=c)
    C=[((236,226,214),(222,160,40)),((222,120,138),(250,232,190)),((206,58,72),(246,206,96)),((150,176,214),(248,240,220))]
    for k,n in ((118,34),(74,70),(40,150)):
        for _ in range(n*30):
            x,y=r.random()*W,r.random()*W
            if all(math.hypot(min(abs(x-a),W-abs(x-a)),min(abs(y-b),W-abs(y-b)))>(k+q)*1.02 for a,b,q in messi):
                messi.append((x,y,k)); c,cu=r.choice(C); a=r.random()*6.28; g=[r.random()*6.28 for _ in range(3 if k>50 else 1)]; v=(74,112,82) if r.random()<.6 else (112,140,92)
                for q in g: ovunque(lambda X,Y:foglia(X,Y,k*1.45,q,v),x,y,k*2)
                ovunque(lambda X,Y:fiore(X,Y,k,a,c,cu),x,y,k*2); n-=1
                if n<=0: break
    p=T+'fiorellini/'; os.makedirs(p,exist_ok=True); a=np.asarray(im.resize((1024,1024),Image.LANCZOS)).astype('f4'); s=np.asarray(Image.open(T+'cotton_jersey/diff.jpg').convert('L').resize((1024,1024))).astype('f4'); a=a*(.72+.28*(s/s.mean())[...,None]); Image.fromarray(a.clip(0,255).astype('u1')).save(p+'diff.jpg',quality=92); [shutil.copy(T+f'cotton_jersey/{q}.jpg',p+f'{q}.jpg') for q in('nor','rough')]
def norvegese():
    # 48 x 48 punti: fiocchi grandi e greche
    N=48; M=np.zeros((N,N),bool); F=["....#.#....","..#..#..#..","...#.#.#...","#...###...#",".#.##.##.#.","..###.###..",".#.##.##.#.","#...###...#","...#.#.#...","..#..#..#..","....#.#...."]
    for c in range(3):
        for j,r in enumerate(F):
            for i,q in enumerate(r): M[4+j,(2+c*16+i)%N]|=q=='#'; M[28+j,(10+c*16+i)%N]|=q=='#'
    for y0 in(18,42): 
        for i in range(N): M[y0,i]=i%2==0; M[y0+1,i]=(i%4)<2; M[y0+2,i]=True; M[y0+3,i]=(i%4)>=2; M[y0+4,i]=i%2==1
    y,x=np.mgrid[0:1024,0:1024]/1024*N; i=np.floor(x).astype(int); j=np.floor(y).astype(int); fu,fv=x%1,y%1; v=np.abs(((fv-np.abs(fu-.5)*1.15)*1.0)%1-.5)*2; lana=.50+.50*np.sqrt(np.clip(v,0,1))*(.55+.45*np.clip(np.abs(fu-.5)*7,0,1)); r=np.random.default_rng(2); g=np.asarray(Image.fromarray((r.random((512,512))*255).astype('u1')).resize((1024,1024),Image.BICUBIC)).astype('f4')/255; a=np.where(M[j%N,i%N][...,None],np.array([240,234,220.]),np.array([150,20,28.]))*lana[...,None]*(.88+.24*g[...,None]); p=T+'norvegese/'; os.makedirs(p,exist_ok=True); Image.fromarray(a.clip(0,255).astype('u1')).save(p+'diff.jpg',quality=92)
    h=lana; gx=(np.roll(h,-1,1)-np.roll(h,1,1))*4.0; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*4.0; n=np.stack([-gx,gy,np.ones_like(h)],2); n/=np.linalg.norm(n,axis=2,keepdims=True); Image.fromarray(((n*.5+.5)*255).astype('u1')).save(p+'nor.jpg',quality=95); Image.fromarray(np.full((1024,1024),215,'u1')).save(p+'rough.jpg')
def cute():
    """pelle vista da vicino: chiazze calde, reticolo di righine, pori. Ripetibile"""
    import cv2; W_=1024; r=np.random.default_rng(5); yy,xx=np.mgrid[0:W_,0:W_].astype('f4')
    def rum(n,s): a=r.random((n,n)).astype('f4'); a=np.pad(a,2,mode='wrap'); b=cv2.resize(a,None,fx=W_/n,fy=W_/n,interpolation=cv2.INTER_CUBIC); k=int(2*W_/n); return b[k:k+W_,k:k+W_]*s
    # celle di Voronoi ripetute: i bordi sono le righine della pelle
    def celle(n,seme):
        q=np.random.default_rng(seme); P=(np.stack(np.meshgrid(np.arange(n),np.arange(n)),-1).reshape(-1,2)+q.random((n*n,2)))*W_/n; from scipy.spatial import cKDTree; Q=np.concatenate([P+[a*W_,b*W_] for a in(-1,0,1) for b in(-1,0,1)]); d,_=cKDTree(Q).query(np.stack([xx.ravel(),yy.ravel()],1),2,workers=-1); return ((d[:,1]-d[:,0])*n/W_).reshape(W_,W_)
    a=np.clip(celle(46,1)*3.2,0,1); b=np.clip(celle(19,2)*4.5,0,1); h=.55*a+.45*b; m=(rum(5,.5)+rum(11,.3)+rum(27,.2)); m=(m-m.mean())/m.std(); rosso=(rum(4,.6)+rum(9,.4)); rosso=(rosso-rosso.mean())/rosso.std(); c=np.array([208,152,124.])*(1+.026*m[...,None])+np.stack([1.6*rosso,-2.6*rosso,-2.2*rosso],2); c*=(.90+.10*h[...,None]); pori=(celle(70,3)<.0); p=T+'cute/'; os.makedirs(p,exist_ok=True); Image.fromarray(c.clip(0,255).astype('u1')).save(p+'diff.jpg',quality=93); H_=cv2.GaussianBlur(h.astype('f4'),(0,0),1.4); gx=(np.roll(H_,-1,1)-np.roll(H_,1,1))*2.6; gy=(np.roll(H_,-1,0)-np.roll(H_,1,0))*2.6; n=np.stack([-gx,gy,np.ones_like(H_)],2); n/=np.linalg.norm(n,axis=2,keepdims=True); Image.fromarray(((n*.5+.5)*255).astype('u1')).save(p+'nor.jpg',quality=95); Image.fromarray(np.clip(118+14*m+30*(1-h),0,255).astype('u1')).save(p+'rough.jpg')
fiorellini(); norvegese(); cute(); print('stoffe disegnate')
