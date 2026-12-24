"""liscia un giro abbozzato tenendolo lontano dai mobili. python linea.py casa quota out.png 'x,y x,y ...' [spazio=.30] [aperta]  -> punti pronti per mappe/<casa>.js"""
import sys,json,subprocess,os,numpy as np,cv2
from scipy.ndimage import distance_transform_edt as edt, map_coordinates as mc
casa,q,out,pts=sys.argv[1:5]; C0=float(sys.argv[5]) if len(sys.argv)>5 else .30; ap=len(sys.argv)>6; R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'; f=f'/tmp/occ_{casa}_{q}.json'
if not os.path.exists(f): subprocess.run(['node',R+'tools_dev/occ.mjs',casa,f,q],check=True)
J=json.load(open(f)); A=np.fromfile(f+'.a','u1').reshape(J['ny'],J['nx']); P=J['P']; A2=np.pad(A,1,constant_values=1); D=(edt(A2==0)[1:-1,1:-1])*P; gy,gx=np.gradient(D,P)
S=lambda F,p:mc(F,[(p[:,1]-J['y0'])/P-.5,(p[:,0]-J['x0'])/P-.5],order=1,mode='nearest')
T_=pts.split(); W=np.array([[float(v) for v in t.rstrip('!').split(',')[:2]] for t in T_]); FIX=np.array([t.endswith('!') for t in T_]) # col ! il punto resta dov'e
def ric(p,ds):
    c=p if ap else np.r_[p,p[:1]]; d=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; n=max(8,int(round(d[-1]/ds))); t=np.linspace(0,d[-1],n+1); t=t if ap else t[:-1]; return np.c_[np.interp(t,d,c[:,0]),np.interp(t,d,c[:,1])]
p=ric(W,.12); p0=p.copy()
for it in range(6000):
    a,b=(np.roll(p,1,0),np.roll(p,-1,0)); L1=(a+b)/2-p; a2,b2=np.roll(L1,1,0),np.roll(L1,-1,0); F=.30*(L1*1.0-(a2+b2)/2*.96)+.035*L1; d=S(D,p); n=np.c_[S(gx,p),S(gy,p)]; F+=n*(np.clip(C0-d,0,C0)*.10)[:,None]
    i_=np.argmin(((p[:,None]-W[None])**2).sum(-1),0); F[i_]+=np.where(FIX[:,None],.5,.030)*(W-p[i_]) # molla verso l'abbozzo
    if ap: F[[0,1,-2,-1]]=0
    p=p+F
    if it%400==399 and it<5200: p=ric(p,.12)
d=S(D,p); q_=ric(p,.02); k=np.array([0.0]); t=np.roll(q_,-6,0)-q_; h=np.unwrap(np.arctan2(t[:,1],t[:,0])); cur=np.abs((np.roll(h,-6)-h+np.pi)%(2*np.pi)-np.pi)/.12; L=np.hypot(*(np.diff(np.r_[p,p[:1]],axis=0).T)).sum(); i=np.argsort(d)[:1]; dm=S(D,ric(p,.05))
print(f'{casa}: {L:.1f} m, spazio minimo {d.min():.2f} a ({p[i[0],0]:.2f},{p[i[0],1]:.2f}), sotto .22: {np.mean(d<.22)*100:.0f}%, raggio minimo {1/max(cur.max(),1e-6):.2f}')
r=ric(p,.62); print('linea: ['+', '.join(f'[{x:.2f}, {y:.2f}]' for x,y in r)+']')
piani={'villa':{'-1.9':0,'0':1},'villetta':{'0':0,'2.8':1}}.get(casa,{}).get(q,0); bg=cv2.imread(R+f'game/assets/mappe/{casa}_pianta_{piani}.jpg'); H,Wd=bg.shape[:2]; k=Wd/(J['nx']*P); X=lambda v:(int((v[0]-J['x0'])*k),int(H-(v[1]-J['y0'])*k)); o=cv2.resize(A[::-1],(Wd,H),interpolation=cv2.INTER_NEAREST)>0; bg[o]=(bg[o]*.5+np.array([40,40,200])*.5).astype('u1')
for a,b in zip(p,np.roll(p,-1,0) if not ap else p[1:]): cv2.line(bg,X(a),X(b),(0,220,255),4,cv2.LINE_AA)
for a in p0[::6]: cv2.circle(bg,X(a),2,(255,120,0),-1)
s=0
for a,b in zip(p,p[1:]):
    if int(s)//5!=int(s+np.hypot(*(b-a)))//5 or s==0: cv2.circle(bg,X(a),6,(0,0,0),-1); cv2.putText(bg,str(int(s+.5)//5*5),(X(a)[0]+7,X(a)[1]-5),0,.55,(255,255,255),2,cv2.LINE_AA)
    s+=np.hypot(*(b-a))
cv2.imwrite(out,bg)
