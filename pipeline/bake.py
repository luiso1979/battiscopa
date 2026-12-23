"""prepara la scena per il calcolo della luce, lo lancia e ripulisce il risultato. python bake.py [raggi=48] [passaggi=2]"""
from radice import RADICE
import numpy as np, json, subprocess, sys, os, time
from PIL import Image
sys.path.insert(0,RADICE+'pipeline'); B=RADICE+'build/'
NF=int(sys.argv[1]) if len(sys.argv)>1 else 48; PASS=int(sys.argv[2]) if len(sys.argv)>2 else 2; TAG=sys.argv[3] if len(sys.argv)>3 else 'day'
S=np.load(B+'scene.npz'); J=json.load(open(B+'scene.json')); P,N,U,F,objT,objV=[S[k] for k in('P','N','U','F','objT','objV')]; nVL,nLM=int(S['nVL']),int(S['nLM']); obj=J['objs']; mats=J['mats']; byid={m['id']:(n,m) for n,m in mats.items()}; W=H=J['res']
ng=len(P)-nVL-nLM  # vetri in fondo: fuori
keep=(objT<len([o for o in obj])-0); isg=F[:,0]>=nVL+nLM; F2=F[~isg]; oT=objT[~isg]; nT=len(F2)
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def avg(p,s=96): return lin(np.asarray(Image.open(p).convert('RGB').resize((s,s),Image.BOX),'f4')/255)
alb=np.zeros((nT,3),'f4'); emi=np.zeros((nT,3),'f4'); fl=np.zeros(nT,'u1'); mt=np.array([obj[o]['mat'] for o in range(len(obj))]); tm=mt[oT]; cen=U[F2].mean(1)
SCALE=dict(floor_parquet=(.92,.95,1.0),floor_tile=(1.35,1.45,1.5))
for i in np.unique(tm):
    n,m=byid[int(i)]; s=tm==i; t=np.array(m['tint'],'f4'); f=m.get('files')
    if n=='books': a=avg(B+'books.jpg',256); u=cen[s]%1; c=a[np.clip(((1-u[:,1])*256).astype(int),0,255),np.clip((u[:,0]*256).astype(int),0,255)]
    elif f and f.get('diff'):
        a=avg(f['diff'])
        if m['tex']=='ph': u=cen[s]%1; c=a[np.clip(((1-u[:,1])*96).astype(int),0,95),np.clip((u[:,0]*96).astype(int),0,95)]
        else: c=np.broadcast_to(a.mean((0,1)),(s.sum(),3))
    else: c=np.ones((s.sum(),3),'f4')
    c=c*t*np.array(SCALE.get(n,(1,1,1)),'f4')
    if m.get('metal')==1 and not f: c=c*.6
    alb[s]=np.clip(c,0,.86)
    if m.get('trans'): fl[s]|=2
    if m.get('alpha') or n in('soil','facade','wall_white','wall_sage','wall_blue','wall_ochre','tiles_wall','ceiling'): fl[s]|=8
ot=np.array([1 if(o['lamp'] or o['lampobj'] or o['tape'] or byid[o['mat']][1].get('emit')) else 0 for o in obj],'u1'); fl|=ot[oT]; fl[F2[:,0]>=nVL]|=4
# cielo
import cv2; sky=cv2.imread(RADICE+'assets_src/hdri/palermo_square_2k.hdr',cv2.IMREAD_UNCHANGED)[:,:,::-1]; sky=cv2.resize(sky,(256,128),interpolation=cv2.INTER_AREA).astype('f4'); sky=np.minimum(sky,8.0)
night=TAG=='night'
if night: sky=sky*np.array([.010,.014,.026],'f4')
else: sky=sky*2.5*np.array([.97,1.0,1.06],'f4')
import arch
sd=np.array([-.42,-.80,.42]); sd/=np.linalg.norm(sd); sun=[*sd,*(np.array([1.0,.83,.63])*(0 if night else 15.0)),.0052]
def win(ax,a,b,z0,z1): 
    return ([a,-.36,z0],[b-a,0,0],[0,0,z1-z0]) if ax==1 else ([12.36,b,z0],[0,a-b,0],[0,0,z1-z0])
Q=[]
def portal(o,a,b,want,L=(0,0,0),sky_=1):
    n=np.cross(a,b); 
    if np.dot(n,want)<0: o=list(np.add(o,a)); a=list(-np.array(a,'f4'))
    Q.append([*o,*a,*b,*L,sky_])
for w in (arch.FW1,arch.FW2,arch.KW): o,a,b=win(1,*w); portal(o,a,b,(0,1,0))
for w in (arch.EW,arch.KIW): o,a,b=win(0,*w); portal(o,a,b,(-1,0,0))
k=1.0 if not night else 1.0
portal([9.07,8.60,1.470],[1.11,0,0],[0,.03,0],(0,0,-1),(26*k,19*k,12*k),0)
warm=np.array([1.0,.74,.46]); Sp=[]
def lamp(x,y,z,r,p): Sp.append([x,y,z,r,*(warm*p)])
g=1.977  # centro del globo sospeso: 1.577+.4
for x,y,p in ((8.72,6.55,5.2),(3.35,8.2,4.2),(.70,5.9,4.2),(2.2,2.1,0 if not night else 3.6)):
    if p: lamp(x,y,g,.20,p)
lamp(8.98,2.28,1.555,.036,95 if not night else 110); lamp(4.72,7.68,1.13,.028,110)
import re
for o_i,o in enumerate(obj):
    if o['name']=='lucina': q=P[objV==o_i].mean(0); Sp.append([*q,.012,*(warm*30)])
gx,gy=96,72; t=.40+.70*np.arange(8); gz=.06*(2**t-1); X,Y,Z=np.meshgrid((np.arange(gx)+.5)*.125,(np.arange(gy)+.5)*.125,gz,indexing='ij'); gp=np.stack([X,Y,Z],-1).transpose(2,1,0,3).reshape(-1,3).astype('f4')
with open(B+'bake.in','wb') as f:
    np.array([nVL+nLM,nT,nVL,W,H,256,128,len(Sp),len(Q),gx,gy,8,0,0,0,0],'i4').tofile(f); P[:nVL+nLM].astype('f4').tofile(f); N[:nVL+nLM].astype('f4').tofile(f); F2.astype('i4').tofile(f); alb.tofile(f); emi.tofile(f); fl.tofile(f); (S['L']*np.array([W,H],'f4')).astype('f4').tofile(f); sky.tofile(f); np.array(sun,'f4').tofile(f); np.array(Sp,'f4').tofile(f); np.array(Q,'f4').tofile(f); gp.tofile(f)
r=subprocess.run([B+'bake',B+'bake.in',B+'bake.out',str(NF),str(PASS)]); assert r.returncode==0
with open(B+'bake.out','rb') as f:
    VB=np.fromfile(f,'f4',nVL*3).reshape(-1,3); VS=np.fromfile(f,'f4',nVL*3).reshape(-1,3); vbad=np.fromfile(f,'u1',nVL); LB=np.fromfile(f,'f4',W*H*3).reshape(H,W,3); LS=np.fromfile(f,'f4',W*H*3).reshape(H,W,3); bad=np.fromfile(f,'u1',W*H).reshape(H,W); own=np.fromfile(f,'i4',W*H).reshape(H,W); G=np.fromfile(f,'f4',gx*gy*8*12).reshape(8,gy,gx,4,3); gb=np.fromfile(f,'u1',gx*gy*8).reshape(8,gy,gx)
np.savez(B+f'light_{TAG}.npz',VB=VB,VS=VS,vbad=vbad,LB=LB,LS=LS,bad=bad,own=own,G=G,gb=gb,gz=gz); print('B media vertici',VB.mean(0),'mappa',LB[own>=0].mean(0),'volume non validi',gb.mean())
