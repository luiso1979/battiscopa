"""quello che sbarra i passaggi negli altri giri, e la freccia di nastro. Centro in basso a terra, larghezza lungo x. -> packauto.py chiusure"""
import math, random, bpy, bmesh
from mathutils import Vector, Matrix
import kit; from kit import *
def cancelletto():
    w,h=.42,.55; o=[]
    for z in(.045,.50): o.append(box('c',(-w,-.011,z-.014),(w,.011,z+.014),'bianco_l',bevel=.003))
    for i in range(12): x=-w+.012+i*(2*w-.024)/11; o.append(cyl('c',(x,0,.03),.0068,.485 if 0<i<11 else .50,'bianco_l',seg=14,bevel=.002))
    for s in(-1,1): o+=[box('c',(s*w-.012,-.014,0),(s*w+.012,.014,h),'bianco_l',bevel=.004),cyl('c',(s*w+(.012 if s>0 else -.030),0,.12),.0095,.018,'nero',seg=16,axis=0),cyl('c',(s*w+(.012 if s>0 else -.030),0,.44),.0095,.018,'nero',seg=16,axis=0)]
    return o+[box('c',(.20,-.018,.48),(.27,.018,.53),'nero',bevel=.006),box('c',(.215,-.012,.53),(.255,.012,.542),'rosso_l',bevel=.003)]
def transenna():
    w=.50; o=[]
    for z0,z1 in((.030,.120),(.185,.300)):
        n=9
        for i in range(n): # strisce oblique
            a,b=-w+2*w*i/n,-w+2*w*(i+1)/n; k=.03; P=[(max(-w,a-k),z0),(min(w,b-k),z0),(min(w,b+k),z1),(max(-w,a+k),z1)]; P=[(max(-w,min(w,x)),z) for x,z in P]; bm=bmesh.new(); f=bm.faces.new([bm.verts.new((x,-.008,z)) for x,z in P]); e=bmesh.ops.extrude_face_region(bm,geom=[f]); [setattr(v,'co',v.co+Vector((0,.016,0))) for v in e['geom'] if isinstance(v,bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); o.append(kit._finish('t',bm,'rosso_l' if i%2 else 'bianco_l'))
    for s in(-1,1): o+=[box('t',(s*.36-.018,-.013,.0),(s*.36+.018,.013,.36),'nero',bevel=.004),box('t',(s*.36-.022,-.150,0),(s*.36+.022,.150,.026),'nero',bevel=.006)]
    return o+[lathe('t',[(0,.060),(.018,.054),(.024,.034),(.024,.006),(.020,0)],'lampa',20,(-.36,0,.36))]
def pannello():
    w,h=.735,1.66; o=[box('p',(-w,-.0065,0),(w,.0065,h),'gesso_c',bevel=.001,seg=1)]
    for x in(-.68,-.23,.23,.68): o+=[cyl('p',(x,-.0072,z),.005,.0012,'nero',seg=10,axis=1,bevel=0) for z in(.12,.52,.92,1.32,1.58)]
    o+=[box('p',(-.26,-.0068,0),(-.20,-.0064,h),'bianco',bevel=0),box('p',(-.735,.0064,0),(-.70,.0070,h),'celeste',bevel=0)]
    r=random.Random(3); return o+[tube('p',[(-.55+i*.09+r.uniform(-.004,.004),-.0074,1.02),(-.51+i*.09+r.uniform(-.004,.004),-.0074,1.18)],.0035,'rosso_l',5) for i in range(5)]+[tube('p',[(-.60,-.0074,1.06),(-.14,-.0074,1.09)],.0035,'rosso_l',5)] # tacche segnate a matita grossa
def cassa(x,y,z,l=.34,p=.26,h=.22,bott=6,rot=0):
    o=[]; t=.009
    for i in range(3): z0=.008+i*(h-.01)/3; o+=[box('k',(-l/2,s*p/2-t/2,z0),(l/2,s*p/2+t/2,z0+(h-.03)/3),'legno_c',bevel=.0015) for s in(-1,1)]+[box('k',(s*l/2-t/2,-p/2,z0),(s*l/2+t/2,p/2,z0+(h-.03)/3),'legno_c',bevel=.0015) for s in(-1,1)]
    o+=[box('k',(sx*(l/2-.012)-.011,sy*(p/2-.012)-.011,.0),(sx*(l/2-.012)+.011,sy*(p/2-.012)+.011,h),'legno_s',bevel=.002) for sx in(-1,1) for sy in(-1,1)]+[box('k',(-l/2,-p/2,.0),(l/2,p/2,.008),'legno_s',bevel=.001)]
    for i in range(bott): bx,by=-l/2+.062+(i%3)*(l-.124)/2,-.062+(i//3)*.124; o+=[lathe('b',[(0,0),(.039,.002),(.041,.012),(.041,.165),(.034,.200),(.0165,.250),(.0150,.285),(.0165,.287),(.0165,.296),(0,.296)],'bottiglia',22,(bx,by,.010)),lathe('b',[(.0170,.246),(.0168,.300),(.0150,.312),(0,.316)],'oro',18,(bx,by,.010))]
    return group(o,(x,y,z),(0,0,rot))
def casse(): return cassa(-.19,0,0,rot=2)+cassa(.19,.01,0,rot=-3)
def balla():
    r=random.Random(7); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=13,use_grid_fill=True)
    for v in bm.verts: q=Vector((v.co.x*.90,v.co.y*.42,v.co.z*.36+.18)); e=.012; v.co=q+Vector((r.uniform(-e,e),r.uniform(-e,e),r.uniform(-e,e)*(.3 if q.z<.02 else 1)))
    U=bm.loops.layers.uv.verify(); bm.normal_update()
    for f in bm.faces:
        n=f.normal; a=max(range(3),key=lambda i:abs(n[i])); ax=[i for i in range(3) if i!=a]
        for l in f.loops: c=l.vert.co; l[U].uv=((c[ax[0]]/.90+.5)*.98+.01,((c[ax[1]]/(.42 if ax[1]==1 else .36))%1)*.98+.01)
    o=[kit._finish('h',bm,'foto_c',uv=False)]
    for _ in range(260):
        s=r.choice((0,1,2)); p=Vector((r.uniform(-.44,.44),r.choice((-.212,.212)) if s else r.uniform(-.2,.2),r.uniform(.02,.35) if s else .362)); d=Vector((r.uniform(-1,1),(r.uniform(.1,.6) if p.y>0 else -r.uniform(.1,.6)) if s else r.uniform(-1,1),r.uniform(-.3,.5))).normalized(); o.append(tube('s',[p,p+d*r.uniform(.02,.055)],.0009,'fieno',3))
    return o+[tube('spago',spline([(x,-.216,.004),(x+.004,-.220,.18),(x+.002,-.205,.366),(x,.0,.372),(x-.002,.205,.366),(x,.220,.18),(x,.216,.004)],4),.0024,'crema',6) for x in(-.24,.24)]
def staccionata():
    o=[]; r=random.Random(9)
    for i in range(9): x=-.60+i*.15; h=.46+r.uniform(-.02,.02); q=box('s',(-.048,-.009,0),(.048,.009,h),'legno_c' if i%2 else 'legno_s',bevel=.003); move(q,(x,0,0),(0,r.uniform(-1.4,1.4),0)); o.append(q)
    for z in(.12,.34): o.append(box('s',(-.66,.009,z-.028),(.66,.028,z+.028),'legno_s',bevel=.004))
    return o+[cyl('s',(-.60+i*.15,-.0105,z),.0042,.003,'acciaio',seg=8,axis=1,bevel=0) for i in range(9) for z in(.12,.34)]
def cancello():
    o=[]; w=.66
    for z in(.05,.30,.66): o.append(box('g',(-w,-.009,z-.008),(w,.009,z+.008),'ferro_n',bevel=.002))
    for i in range(15):
        x=-w+.02+i*(2*w-.04)/14; h=.74+.10*math.sin(math.pi*i/14); o+=[cyl('g',(x,0,.0),.0062,h,'ferro_n',seg=10,bevel=0),lathe('g',[(0,.052),(.0050,.034),(.0125,.018),(.0065,.006),(.0095,0)],'ferro_n',10,(x,0,h))]
    for i in range(7): # riccioli fra le sbarre
        c=-w+.02+(2*i+1)*(2*w-.04)/14; P=[(c+.038*(1-t*.75)*math.cos(t*9),0,.48+.055*(1-t*.75)*math.sin(t*9)) for t in [k/26 for k in range(27)]]; o.append(tube('g',P,.0042,'ferro_n',6))
    return o+[box('g',(-.05,-.020,.33),(.05,.020,.40),'ottone',bevel=.006),cyl('g',(0,-.0215,.365),.008,.003,'nero',seg=14,axis=1,bevel=0)]
def freccia(l=.30,w=.048,z=.0010):
    """due strisce di nastro a punta verso +x"""
    o=[]
    for s in(-1,1):
        d=Vector((-.80,s*.60,0)); n=Vector((-d.y,d.x,0)); a=Vector((0,0,z)); q=a+d*l; bm=bmesh.new(); P=[a-n*w/2,a+n*w/2]; r=random.Random(5+s); k=9; L=[]
        for i in range(k+1): L.append([bm.verts.new(a+d*(l*i/k)+n*(w/2*u)+Vector((0,0,.0004*((i%3)==1)))) for u in(-1,1)])
        for A,B in zip(L,L[1:]): bm.faces.new((A[0],A[1],B[1],B[0]))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bm.normal_update()
        if sum(f.normal.z for f in bm.faces)<0: bmesh.ops.reverse_faces(bm,faces=bm.faces[:])
        o.append(kit._finish('f',bm,'tinta_c'))
    return o
TUTTE=dict(cancelletto=cancelletto,transenna=transenna,pannello=pannello,casse=casse,balla=balla,staccionata=staccionata,cancello=cancello,freccia=freccia)
