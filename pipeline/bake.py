"""prepara la scena per il calcolo della luce, lo lancia e ripulisce il risultato. python bake.py <casa> [raggi=48] [passaggi=2]
Le luci possono essere in due lotti: 0 sempre acceso (con cielo e sole), 1 che il gioco puo abbassare o spegnere (fuoco, candele)."""
from radice import RADICE
from caso import scelto
import numpy as np, json, subprocess, sys, os, time
from PIL import Image
C=scelto(); B=C.B; NF=int(sys.argv[2]) if len(sys.argv)>2 else 48; PASS=int(sys.argv[3]) if len(sys.argv)>3 else 2
S=np.load(B+'scene.npz'); J=json.load(open(B+'scene.json')); P,N,U,F,objT,objV=[S[k] for k in('P','N','U','F','objT','objV')]; nVL,nLM=int(S['nVL']),int(S['nLM']); obj=J['objs']; mats=J['mats']; byid={m['id']:(n,m) for n,m in mats.items()}; W=H=J['res']
ng=len(P)-nVL-nLM  # vetri in fondo: fuori
keep=(objT<len([o for o in obj])-0); isg=F[:,0]>=nVL+nLM; F2=F[~isg]; oT=objT[~isg]; nT=len(F2)
lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def avg(p,s=96): return lin(np.asarray(Image.open(p).convert('RGB').resize((s,s),Image.BOX),'f4')/255)
alb=np.zeros((nT,3),'f4'); emi=np.zeros((nT,3),'f4'); fl=np.zeros(nT,'u1'); mt=np.array([obj[o]['mat'] for o in range(len(obj))]); tm=mt[oT]; cen=U[F2].mean(1)
SCALE=getattr(C.m,'SCALE',{}); OPACHI=C.OPACHI
for i in np.unique(tm):
    n,m=byid[int(i)]; s=tm==i; t=np.array(m['tint'],'f4'); f=m.get('files')
    if n=='books': a=avg(RADICE+'build/books.jpg',256); u=cen[s]%1; c=a[np.clip(((1-u[:,1])*256).astype(int),0,255),np.clip((u[:,0]*256).astype(int),0,255)]
    elif f and f.get('diff'):
        a=avg(f['diff'])
        if m['tex']=='ph': u=cen[s]%1; c=a[np.clip(((1-u[:,1])*96).astype(int),0,95),np.clip((u[:,0]*96).astype(int),0,95)]
        else: c=np.broadcast_to(a.mean((0,1)),(s.sum(),3))
    else: c=np.ones((s.sum(),3),'f4')
    c=c*t*np.array(SCALE.get(n,(1,1,1)),'f4')
    if m.get('metal')==1 and not f: c=c*.6
    alb[s]=np.clip(c,0,.86)
    if m.get('trans'): fl[s]|=2
    if m.get('alpha') or n in OPACHI: fl[s]|=8
    if m.get('brilla'): emi[s]=m['brilla'] # superfici che fanno luce davvero: schermi, braci
ot=np.array([1 if(o['lamp'] or o['lampobj'] or o['tape'] or byid[o['mat']][1].get('emit')) else 0 for o in obj],'u1'); fl|=ot[oT]; fl[F2[:,0]>=nVL]|=4
# cielo e sole
import cv2; Z=C.SOLE; sky=cv2.imread(RADICE+'assets_src/hdri/'+Z['hdri'],cv2.IMREAD_UNCHANGED)[:,:,::-1]; sky=cv2.resize(sky,(256,128),interpolation=cv2.INTER_AREA).astype('f4'); sky=np.minimum(sky,Z['max']); sky=np.roll(sky,int(round(Z.get('gira',0)*256)),1)*Z['k']*np.array(Z['tinta'],'f4')
sd=np.array(Z['dir'],'f8'); sd/=np.linalg.norm(sd); Q=[]
def portal(o,a,b,want,L=(0,0,0),sky_=1):
    n=np.cross(a,b)
    if np.dot(n,want)<0: o=list(np.add(o,a)); a=list(-np.array(a,'f4'))
    Q.append([*o,*a,*b,*L,sky_])
for p in C.portali(): portal(*p) if len(p)==4 else portal(*p,0)
luci=C.luci(obj,P,objV); lotti=[0]+([1] if any(l[0]==1 for l in luci) else [])
D0=C.DIM; gx,gy=round(D0[2]/.125),round(D0[3]/.125); t=.40+.70*np.arange(8); gz=np.concatenate([b+.06*(2**t-1) for b in ([C.BANDE[0]] if len(C.BANDE)==1 else [C.BANDE[0],C.BANDE[2]])]); nz=len(gz); X,Y,Zz=np.meshgrid(D0[0]+(np.arange(gx)+.5)*.125,D0[1]+(np.arange(gy)+.5)*.125,gz,indexing='ij'); gp=np.stack([X,Y,Zz],-1).transpose(2,1,0,3).reshape(-1,3).astype('f4'); out={}
for q in lotti:
    Sp=[[*l[1:5],*l[5]] for l in luci if l[0]==q] or [[0,0,-90,.01,0,0,0]]; Qp=Q if q==0 else [[0,0,-90,1,0,0,0,1,0,0,0,0,0]]; sun=[*sd,*(np.array(Z['col'],'f4')*(q==0)),.0052]; sk=sky*(q==0)
    with open(B+'bake.in','wb') as f:
        np.array([nVL+nLM,nT,nVL,W,H,256,128,len(Sp),max(1,len(Qp)),gx,gy,nz,len(C.DENTRO),0,0,0],'i4').tofile(f); np.array([*C.DENTRO],'f4').tofile(f); np.array([C.LAMPADA_MAX],'f4').tofile(f); P[:nVL+nLM].astype('f4').tofile(f); N[:nVL+nLM].astype('f4').tofile(f); F2.astype('i4').tofile(f); alb.tofile(f); (emi*(q==getattr(C.m,'BRILLA_LOTTO',0))).astype('f4').tofile(f); fl.tofile(f); (S['L']*np.array([W,H],'f4')).astype('f4').tofile(f); sk.astype('f4').tofile(f); np.array(sun,'f4').tofile(f); np.array(Sp,'f4').tofile(f); np.array(Qp or [[0,0,-90,1,0,0,0,1,0,0,0,0,0]],'f4').tofile(f); gp.tofile(f)
    r=subprocess.run([RADICE+'build/bake',B+'bake.in',B+'bake.out',str(NF),str(PASS)]); assert r.returncode==0
    with open(B+'bake.out','rb') as f:
        VB=np.fromfile(f,'f4',nVL*3).reshape(-1,3); VS=np.fromfile(f,'f4',nVL*3).reshape(-1,3); vbad=np.fromfile(f,'u1',nVL); LB=np.fromfile(f,'f4',W*H*3).reshape(H,W,3); LS=np.fromfile(f,'f4',W*H*3).reshape(H,W,3); bad=np.fromfile(f,'u1',W*H).reshape(H,W); own=np.fromfile(f,'i4',W*H).reshape(H,W); G=np.fromfile(f,'f4',gx*gy*nz*12).reshape(nz,gy,gx,4,3); gb=np.fromfile(f,'u1',gx*gy*nz).reshape(nz,gy,gx)
    z='' if q==0 else '2'; out|={'VB'+z:VB,'vbad'+z:vbad,'LB'+z:LB,'bad'+z:bad,'G'+z:G,'gb'+z:gb}; out['own']=own; print('lotto',q,'B media vertici',VB.mean(0),'mappa',LB[own>=0].mean(0),'volume non validi',gb.mean())
np.savez(B+'light.npz',**out); os.remove(B+'bake.in'); os.remove(B+'bake.out')
