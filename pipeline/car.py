"""la macchinina: buggy 1:18 a quattro ruote motrici. Assi locali: x destra, y avanti, z alto, origine a terra fra i due assali. -> build/car.npz"""
from radice import RADICE
import bpy, sys, subprocess, json, numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True)
import kit
from kit import *
from geo import grab, tess
B=RADICE+'build/'
# tavolozza: indice -> colore, ruvidita, metallo, vernice; 'livrea' prende la foto della carrozzeria, 'acc' il colore scelto per l'auto
PAL=['livrea','nylon','gomma','cerchio','alu','acciaio','acc','nero','vetro','led','ledr','molla','rame','batt','lucido','antenna']
for p in PAL: MATS[p]=C((.5,.5,.5),.5)
WB,TR,WR=.086,.066,.032
def node(n,objs): 
    for o in objs: o['node']=n
    return objs
# ---------------------------------------------------------------- carrozzeria: sezioni raccordate
Y=[.122,.105,.080,.050,.022,.000,-.022,-.045,-.070,-.092]
ROW=dict(wb=[.0095,.016,.023,.031,.036,.037,.036,.033,.027,.022],zb=[.028,.026,.024,.0205,.0185,.018,.0185,.0205,.026,.032],ws=[.0108,.018,.026,.0345,.0402,.0412,.0402,.036,.029,.0235],zs=[.0325,.0345,.0385,.0425,.0455,.0472,.048,.048,.048,.050],wc=[.0088,.014,.0192,.0252,.0292,.0302,.0292,.026,.021,.0172],zc=[.0352,.0392,.0452,.0505,.0545,.0562,.0572,.058,.058,.060],wt=[.0055,.0088,.0118,.0152,.0192,.0202,.0192,.0165,.0135,.0118],zt=[.0372,.0422,.0492,.0605,.0768,.0822,.0808,.0735,.0668,.0645],z0=[.0378,.0431,.0503,.0625,.0795,.0852,.0838,.0762,.0688,.0660])
def cr(v,t):
    i=int(min(len(v)-2,max(0,np.floor(t)))); f=t-i; a,b,c,d=v[max(i-1,0)],v[i],v[i+1],v[min(i+2,len(v)-1)]; return .5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
def shell():
    ns=26; bm=bmesh.new(); rows=[]
    for k in range(ns+1):
        t=k/ns*(len(Y)-1); y=cr(Y,t); g={a:cr(v,t) for a,v in ROW.items()}
        P=[(g['wb'],g['zb']),((g['wb']+g['ws'])/2+.0008,(g['zb']+g['zs'])/2-.001),(g['ws'],g['zs']-.0022),(g['ws']-.0010,g['zs']),(g['wc']+.0014,g['zc']-.0006),(g['wc'],g['zc']+.0006),((g['wc']*.55+g['wt']*.45),(g['zc']*.55+g['zt']*.45)),(g['wt'],g['zt']-.0016),(g['wt']-.0024,g['zt']+.0004),(g['wt']*.45,g['z0']-.0002),(0,g['z0'])]
        rows.append([bm.verts.new((x,y,z)) for x,z in P]+[bm.verts.new((-x,y,z)) for x,z in P[-2::-1]])
    for a,b in zip(rows,rows[1:]):
        for i in range(len(a)-1): bm.faces.new((a[i],a[i+1],b[i+1],b[i]))
    bm.faces.new(rows[0][::-1]); bm.faces.new(rows[-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); o=kit._finish('scocca',bm,'livrea',smooth=True); 
    m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=1; m=o.modifiers.new('t','SOLIDIFY'); m.thickness=.0007; m.offset=-1; return o
def plate(name,pts,t,mat,axis=1,at=(0,0,0),bevel=.0004,holes=()):
    """piastra: contorno (u,v) estruso di t lungo axis"""
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new((u,0,v)) for u,v in pts]); r=bmesh.ops.extrude_face_region(bm,geom=[f]); [setattr(v,'co',v.co+Vector((0,t,0))) for v in r['geom'] if isinstance(v,bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    if bevel: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bevel,segments=1,affect='EDGES')
    if axis==2: bm.transform(Matrix.Rotation(-math.pi/2,4,'X'))
    bm.transform(Matrix.Translation(Vector(at))); return kit._finish(name,bm,mat)
def screw(p,axis=2,r=.0017): return cyl('vite',p,r,.0011,'acciaio',seg=10,axis=axis,bevel=.0003)
S=[shell()]
# vasca e paraurti
S+=[box('vasca',(-.026,-.088,.0125),(.026,.090,.0155),'nylon',bevel=.001,seg=1)]+[box('vasca',(s*.026-.0012,-.080,.0125),(s*.026+.0012,.080,.0215),'nylon',bevel=.0008,seg=1) for s in(-1,1)]
S+=[plate('muso',[(-.024,.0),(.024,.0),(.034,.030),(.026,.040),(-.026,.040),(-.034,.030)],.0030,'nylon',2,(0,.088,.0155),.0008)]+[tube('muso',spline([(-.034,.116,.018),(-.030,.128,.020),(0,.133,.0215),(.030,.128,.020),(.034,.116,.018)],6),.0034,'nylon',8)]+[box('muso',(s*.018-.002,.105,.018),(s*.018+.002,.125,.0305),'nylon',bevel=.0008,seg=1) for s in(-1,1)]+[tube('muso',spline([(-.020,.122,.030),(0,.129,.031),(.020,.122,.030)],5),.0022,'nylon',8)]
for s in (-1,1): S+=[cyl('faro',(s*.0125,.1235,.0265),.0042,.005,'alu',seg=18,axis=1),cyl('faro',(s*.0125,.1286,.0265),.0036,.0006,'led',seg=16,axis=1,bevel=0)]
# scatole ingranaggi, torri degli ammortizzatori, motore con alette, regolatore
for y in (WB,-WB): S+=[box('scatola',(-.015,y-.016,.0155),(.015,y+.016,.041),'nylon',bevel=.003,seg=2)]+[screw((x,y+dy,.0405)) for x in(-.011,.011) for dy in(-.012,.012)]
tw=[(-.017,.020),(.017,.020),(.021,.044),(.034,.066),(.034,.075),(.025,.075),(.013,.058),(-.013,.058),(-.025,.075),(-.034,.075),(-.034,.066),(-.021,.044)]
S+=[plate('torre',tw,.0026,'nero',1,(0,WB+.0145,0)),plate('torre',[(x*1.02,z*1.05) for x,z in tw],.0026,'nero',1,(0,-WB-.0171,0))]+[screw((x,WB+.0165,z),1) for x,z in((-.010,.030),(.010,.030),(-.0295,.0705),(.0295,.0705))]+[screw((x,-WB-.0182,z),1) for x,z in((-.010,.032),(.010,.032),(-.030,.074),(.030,.074),(0,.045))]
S+=[cyl('motore',(.013,-.066,.030),.0115,.030,'alu',seg=22,axis=1)]+[cyl('motore',(.013,-.064+.0034*i,.030),.0135,.0013,'acc',seg=20,axis=1,bevel=0) for i in range(8)]+[box('batteria',(-.023,-.045,.0157),(-.003,.040,.033),'batt',bevel=.002,seg=2),box('regolatore',(-.012,-.076,.041),(.010,-.055,.050),'nero',bevel=.001,seg=1)]+[tube('filo',spline(p,5),.0010,m,5) for p,m in (([(.006,-.066,.050),(.016,-.070,.052),(.018,-.064,.044)],'ledr'),([(.002,-.066,.050),(.010,-.078,.054),(.014,-.070,.043)],'nero'),([(-.010,-.055,.046),(-.016,-.045,.044),(-.014,-.038,.034)],'batt'))]
# posteriore: paraurti, luci, alettone su due sostegni
S+=[tube('coda',spline([(-.024,-.108,.020),(-.020,-.121,.024),(0,-.125,.026),(.020,-.121,.024),(.024,-.108,.020)],6),.0026,'nylon',8),box('coda',(-.022,-.112,.0135),(.022,-.086,.0165),'nylon',bevel=.0008,seg=1)]+[cyl('stop',(s*.016,-.1235,.0265),.0030,.0030,'ledr',seg=14,axis=1,bevel=0) for s in(-1,1)]
def wing():
    bm=bmesh.new(); n,m=14,10; T=[]
    prof=[(-.5+i/n,) for i in range(n+1)]
    def z(u): return .0052*(1-(2*u)**2)*-1+.0105*max(0,-u-.12)**1.35*6
    for i in range(n+1):
        u=.5-i/n; T.append([bm.verts.new((-.0575+.115*j/m,-.1125+u*.040,.0925+z(u)+.0011*(1-abs(2*u)**3))) for j in range(m+1)])
    L=[]
    for i in range(n+1):
        u=.5-i/n; L.append([bm.verts.new((-.0575+.115*j/m,-.1125+u*.040,.0925+z(u)-.0003)) for j in range(m+1)])
    for G,f in((T,1),(L,0)):
        for a,b in zip(G,G[1:]):
            for j in range(m): bm.faces.new((a[j],b[j],b[j+1],a[j+1]) if f else (a[j],a[j+1],b[j+1],b[j]))
    for a,b in zip(T+[] ,L): pass
    for j in range(m): bm.faces.new((T[0][j],T[0][j+1],L[0][j+1],L[0][j])); bm.faces.new((T[-1][j],L[-1][j],L[-1][j+1],T[-1][j+1]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); return kit._finish('alettone',bm,'livrea',smooth=True)
S+=[wing()]+[plate('paratia',[(-.0225,.0800),(.0235,.0815),(.0235,.0985),(.010,.1015),(-.0225,.1065)],.0012,'livrea',1,(0,0,0),.0003) for _ in(0,1)]
for o,s in zip(S[-2:],(-1,1)): move(o,(0,0,0),(0,0,90)); move(o,(s*.0575+(.0012 if s>0 else 0),-.1125,0))
S+=[plate('sostegno',[(-.088,.062),(-.098,.062),(-.1190,.0885),(-.1040,.0885)],.0024,'nylon',1,(0,0,0),.0004) for _ in(0,1)]
for o,s in zip(S[-2:],(-1,1)): move(o,(0,0,0),(0,0,90)); move(o,(s*.018+.0012,0,0))
# perni e coppiglie della carrozzeria, antenna, presa sul tetto
S+=[cyl('perno',(0,.092,.040),.0021,.0135,'nylon',seg=10),cyl('perno',(0,-.080,.058),.0021,.0145,'nylon',seg=10)]+[tube('coppiglia',spline([(-.006,y,z),(.003,y+.0012,z),(.008,y+.0016,z),(.0095,y,z),(.008,y-.0016,z),(.002,y-.0012,z),(-.006,y-.0004,z)],4),.0005,'acciaio',5) for y,z in((.092,.0508),(-.080,.0700))]
S+=[box('presa',(-.007,-.014,.0830),(.007,.012,.0905),'livrea',bevel=.0025,seg=2),box('presa',(-.0055,.0100,.0848),(.0055,.0126,.0890),'nero',bevel=.0003,seg=1)]
node('corpo',S)
A=[tube('antenna',spline([(0,0,0),(.0004,-.001,.04),(.001,-.004,.085),(.002,-.009,.125)],5),lambda t:.0011-.0004*t,'antenna',6),lathe('antenna',[(0,.1235),(.0022,.1240),(.0026,.1262),(.0018,.1285),(0,.1290)],'acc',10,(.002,-.009,0))]; node('antenna',A)
# ---------------------------------------------------------------- bracci: origine nel cardine interno, verso +x
def arm(d): 
    L=.0300; w0,w1=.0150,.0085; o=[]
    P=[(0,-w0),(L-.003,-w1),(L+.001,-w1*.6),(L+.001,w1*.6),(L-.003,w1),(0,w0),(0,w0-.004),(L*.52,.0058),(L*.52,-.0058),(0,-w0+.004)]
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new((u,v,-.0018)) for u,v in P]); r=bmesh.ops.extrude_face_region(bm,geom=[f]); [setattr(v,'co',v.co+Vector((0,0,.0036))) for v in r['geom'] if isinstance(v,bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=.0005,segments=1,affect='EDGES'); o.append(kit._finish('braccio',bm,'nylon'))
    o+=[cyl('braccio',(0,-w0-.001,0),.0026,2*w0+.002,'nylon',seg=10,axis=1),cyl('braccio',(0,-w0-.002,0),.0012,2*w0+.004,'acciaio',seg=8,axis=1,bevel=0),cyl('braccio',(.022,-.006,.0022),.0016,.012,'acciaio',seg=8,axis=1,bevel=0)]
    return o
node('braccio',arm(1))
# ammortizzatore verticale lungo 1 cm x 4.6: origine sotto, verso +z, lunghezza nominale .046
k=[cyl('ammo',(0,0,.022),.0052,.019,'acc',seg=18),cyl('ammo',(0,0,.040),.0056,.0035,'alu',seg=18),cyl('ammo',(0,0,.003),.0013,.022,'acciaio',seg=8,bevel=0),cyl('ammo',(0,0,.0035),.0058,.0016,'alu',seg=18),lathe('ammo',[(0,-.0026),(.0026,-.0014),(.0030,.0008),(.0022,.0034),(0,.0036)],'nylon',12),lathe('ammo',[(0,.0425),(.0026,.0432),(.0030,.0455),(.0022,.0482),(0,.0486)],'nylon',12)]
k.append(tube('ammo',[(math.cos(t)*.0064,math.sin(t)*.0064,.0056+t/(2*math.pi)*.0044) for t in np.linspace(0,2*math.pi*5.6,68)],.00072,'molla',6)); node('ammo',k)
# mozzo: origine nel centro ruota, lato destro
node('mozzo',[box('mozzo',(-.0135,-.0055,-.0115),(-.0085,.0055,.0135),'nylon',bevel=.0012,seg=1),cyl('mozzo',(-.0105,0,0),.0062,.0052,'alu',seg=16,axis=0),cyl('mozzo',(-.011,0,.0115),.0024,.006,'nylon',seg=10,axis=1),tube('mozzo',[(-.0115,.002,.0125),(-.040,.004,.0145)],.0014,'acc',7),tube('mozzo',[(-.0115,-.0075,.001),(-.040,-.0095,.004)],.0012,'alu',7),box('mozzo',(-.0135,-.0100,-.0008),(-.0095,-.0040,.0030),'nylon',bevel=.0006,seg=1)])
node('albero',[cyl('albero',(-.0400,0,0),.0014,.0300,'acciaio',seg=8,axis=0,bevel=0),cyl('albero',(-.0430,0,0),.0034,.0060,'acciaio',seg=12,axis=0),cyl('albero',(-.0135,0,0),.0030,.0040,'acciaio',seg=12,axis=0)])
# ---------------------------------------------------------------- ruota: asse x, esterno +x
def wheel(w,r=WR):
    o=[]; h=w/2; ri=.0205
    prof=[(ri,-h+.0010),(ri+.0022,-h-.0002),(r-.0056,-h+.0004),(r-.0024,-h+.0032),(r-.0010,-h+.0075),(r-.0006,0),(r-.0010,h-.0075),(r-.0024,h-.0032),(r-.0056,h-.0004),(ri+.0022,h+.0002),(ri,h-.0010)]
    t=lathe('gomma',[(a,b) for a,b in prof],'gomma',52); move(t,(0,0,0),(0,90,0)); o.append(t)
    bm=bmesh.new()
    def knob(a,x,sx,sy,hh,tw=0,lean=0):
        M=Matrix.Rotation(a,4,'X')@Matrix.Translation(Vector((x,0,r-.0014-abs(x)**2*4.2)))@Matrix.Rotation(lean,4,'Y')@Matrix.Rotation(tw,4,'Z'); v=[bm.verts.new(M@Vector((ix*sx/2*(1-.16*k),iy*sy/2*(1-.16*k),k*hh))) for k in(0,1) for ix,iy in((-1,-1),(1,-1),(1,1),(-1,1))]
        for q in((4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)): bm.faces.new([v[i] for i in q])
    n=24
    for i in range(n):
        a=2*math.pi*i/n; knob(a,0,.0060,.0036,.0030,.5 if i%2 else -.5); 
        for s in(-1,1): knob(a+math.pi/n,s*h*.46,.0050,.0040,.0030,s*.35); knob(a+(0 if i%2 else .02),s*h*.86,.0044,.0046,.0026,0,s*.45)
    o.append(kit._finish('tasselli',bm,'gomma')); 
    # cerchio a dieci razze, dado esagonale
    rim=lathe('cerchio',[(.0205,-h+.0008),(.0214,-h+.0002),(.0200,-h+.0016),(.0186,-h+.004),(.0182,h-.0062),(.0192,h-.0022),(.0214,h+.0004),(.0205,h-.0002),(.0186,h-.0030),(.0176,h-.0070),(.0170,h-.0110)],'cerchio',48); move(rim,(0,0,0),(0,90,0)); o.append(rim)
    x0=h-.0085; hub=lathe('cerchio',[(0,x0+.0046),(.0052,x0+.0044),(.0066,x0+.0030),(.0072,x0-.001),(.0072,x0-.007),(0,x0-.007)],'cerchio',30); move(hub,(0,0,0),(0,90,0)); o.append(hub)
    for i in range(5):
        for d in(-.20,.20):
            a=2*math.pi*i/5+d; p0=Vector((x0+.0022,math.sin(a*1.0)*.0062,math.cos(a)*.0062)); a2=2*math.pi*i/5+d*1.25; p1=Vector((h-.0052,math.sin(a2)*.0182,math.cos(a2)*.0182)); o.append(tube('cerchio',[p0,(p0+p1)/2+Vector((.0012,0,0)),p1],lambda t:.0016+.0003*t,'cerchio',7))
    disk=cyl('fondo',(x0-.0085,0,0),.0178,.0010,'nero',seg=30,axis=0,bevel=0); o.append(disk)
    nut=cyl('dado',(x0+.0042,0,0),.0036,.0028,'acc',seg=6,axis=0,bevel=.0004); o+=[nut,cyl('dado',(x0+.0070,0,0),.0014,.0016,'acciaio',seg=8,axis=0,bevel=0)]; return o
node('ruota_a',wheel(.0265)); node('ruota_p',wheel(.0305))
# ---------------------------------------------------------------- tabelle e occlusione
dg=bpy.context.evaluated_depsgraph_get(); dg.update(); T=[]
for o in bpy.context.collection.objects:
    if 'node' not in o: continue
    for m,P,N,U,F in grab(o,dg): T.append((o['node'],PAL.index(m),*tess(P,N,U,F,lambda q:np.full(len(q),.020))))
nodes=['corpo','antenna','braccio','ammo','mozzo','albero','ruota_a','ruota_p']; V=dict(P=[],N=[],U=[],M=[],F=[],K=[]); off=0
for n in nodes:
    for t in T:
        if t[0]!=n: continue
        V['P'].append(t[2]);V['N'].append(t[3]);V['U'].append(t[4]);V['M'].append(np.full(len(t[2]),t[1]));V['F'].append(t[5]+off);V['K'].append(np.full(len(t[5]),nodes.index(n))); off+=len(t[2])
V={k:np.concatenate(v) for k,v in V.items()}
# foto della carrozzeria: tre viste (alto, sinistra, destra) in un quadrato
lf=np.where(V['M'][V['F'][:,0]]==0)[0]; f=V['F'][lf]; fn=np.cross(V['P'][f[:,1]]-V['P'][f[:,0]],V['P'][f[:,2]]-V['P'][f[:,0]]); fn/=np.maximum(np.linalg.norm(fn,axis=1,keepdims=True),1e-12); isl=np.where(fn[:,2]>.50,0,np.where(fn[:,0]>=0,1,2)); key=(f.astype('i8')*3+isl[:,None]).ravel(); uk,inv=np.unique(key,return_inverse=True); ov=uk//3; iv=uk%3; n0=len(V['P'])
for k in('P','N','U','M'): V[k]=np.concatenate([V[k],V[k][ov]])
y=(V['P'][n0:,1]+.140)/.275; x=(V['P'][n0:,0]+.060)/.120; z=(V['P'][n0:,2]-.012)/.100; V['U'][n0:]=np.stack([y,np.where(iv==0,.52+x*.46,np.where(iv==1,.01+z*.235,.26+z*.235))],1); V['F'][lf]=n0+inv.reshape(-1,3)
def place(P,N,F,K):
    """posa di riposo completa per l'occlusione"""
    Ps,Ns,Fs,own=[],[],[],[]; o=0; mir=np.array([-1,1,1])
    def add(k,M,t,first): 
        nonlocal o; f=F[K==k]; u,inv=np.unique(f,return_inverse=True); p=P[u]@np.array(M).T+t; n=N[u]@np.array(M).T; g=inv.reshape(-1,3); g=g if np.linalg.det(M)>0 else g[:,::-1]; Ps.append(p);Ns.append(n);Fs.append(g+o);own.append(u if first else np.full(len(u),-1)); o+=len(u)
    I=np.eye(3); X=np.diag([-1.,1,1]); R180=np.diag([-1.,-1,1])
    add(0,I,np.zeros(3),1); add(1,I,np.array([.020,-.052,.045]),1)
    for i,(sx,y) in enumerate(((1,WB),(-1,WB),(1,-WB),(-1,-WB))):
        D=I if sx>0 else R180; add(2,D,np.array([sx*.022,y,.0195]),i==0); c=np.array([sx*TR,y,WR]); add(4,I if sx>0 else X,c,i==0); add(5,D,c,i==0); add(6 if y>0 else 7,D,c,sx>0)
        a=np.array([sx*.0440,y+(.0195 if y>0 else -.0215),.0235]); b=np.array([sx*.0295,y+(.0195 if y>0 else -.0215),.0705]); d=(b-a); L=np.linalg.norm(d); z=d/L; x=np.cross([0,1,0],z); x/=np.linalg.norm(x); yv=np.cross(z,x); add(3,np.stack([x,yv,z],1)*np.array([1,1,L/.046]),a,i==0)
    return np.concatenate(Ps),np.concatenate(Ns),np.concatenate(Fs),np.concatenate(own)
P2,N2,F2,own=place(V['P'],V['N'],V['F'],V['K']); N2/=np.maximum(np.linalg.norm(N2,axis=1,keepdims=True),1e-9); g0=len(P2); q=.6; P2=np.concatenate([P2,[[-q,-q,0],[q,-q,0],[q,q,0],[-q,q,0]]]); N2=np.concatenate([N2,[[0,0,1]]*4]); F2=np.concatenate([F2,[[g0,g0+1,g0+2],[g0,g0+2,g0+3]]]); P2=P2+np.array([0,-6,0])
nv,nt=len(P2),len(F2)
with open(B+'ao.in','wb') as f:
    np.array([nv,nt,nv,4,4,4,2,0,0,1,1,1,0,0,0,0],'i4').tofile(f); [a.astype('f4').tofile(f) for a in(P2,N2)]; F2.astype('i4').tofile(f); np.full((nt,3),.22,'f4').tofile(f); np.zeros((nt,3),'f4').tofile(f); np.full(nt,8,'u1').tofile(f); np.ones((2,4,3),'f4').tofile(f); np.array([0,0,1,0,0,0,.01],'f4').tofile(f); np.array([0,-6,1],'f4').tofile(f)
subprocess.run([B+'bake',B+'ao.in',B+'ao.out','256','2'],check=True,stdout=subprocess.DEVNULL); ao=np.fromfile(B+'ao.out','f4',nv*3).reshape(-1,3)[:g0].mean(1); A=np.ones(len(V['P'])); s=own>=0; A[own[s]]=np.clip(ao[s],0,1)
np.savez(B+'car.npz',P=V['P'].astype('f4'),N=V['N'].astype('f4'),U=V['U'].astype('f4'),M=V['M'].astype('u1'),F=V['F'].astype('i4'),K=V['K'].astype('i4'),AO=A.astype('f4')); json.dump(dict(nodes=nodes,pal=PAL),open(B+'car.json','w')); print('auto: vertici',len(V['P']),'triangoli',{n:int((V['K']==i).sum()) for i,n in enumerate(nodes)},'occlusione media',A.mean().round(2))
