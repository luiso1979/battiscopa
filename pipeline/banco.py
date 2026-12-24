"""il banco da lavoro visto dall'alto: fondo e ritagli dei pezzi, tutti con la stessa camera e la stessa luce. -> game/assets/banco/
python banco.py [prova|tutto] [solo i nomi...]     prova: mezza misura e pochi campioni"""
from radice import RADICE
import bpy, bmesh, sys, os, math, json, random, numpy as np
bpy.ops.wm.read_factory_settings(use_empty=True)
import kit; from kit import *
import macchine, ruote, vernici
from carrozza import *
from mathutils import Vector, Matrix
from PIL import Image, ImageDraw, ImageFont, ImageFilter
PROVA=len(sys.argv)<2 or sys.argv[1]=='prova'; SOLO=sys.argv[2:]; O=RADICE+'game/assets/banco/'; TMP=RADICE+'build/banco/'; os.makedirs(O,exist_ok=True); os.makedirs(TMP,exist_ok=True)
LX,LY=1.0,.5625; PX=1920; FT=RADICE+'assets_src/fonts/'
# ---------------------------------------------------------------- fogli disegnati: tappetino da taglio, carta a quadretti
def tappetino():
    w,h=2600,1350; im=Image.new('RGB',(w,h),(16,70,60)); d=ImageDraw.Draw(im); m=60; f=ImageFont.truetype(FT+'BarlowCondensed-SemiBold.ttf',34)
    for i in range(int((w-2*m)/50)+1): x=m+i*50; d.line([(x,m),(x,h-m)],fill=(62,128,112) if i%5==0 else (28,88,76),width=3 if i%5==0 else 1); (d.text((x-9,14),str(i),font=f,fill=(150,196,180)) if i%5==0 else None)
    for i in range(int((h-2*m)/50)+1): y=m+i*50; d.line([(m,y),(w-m,y)],fill=(62,128,112) if i%5==0 else (28,88,76),width=3 if i%5==0 else 1); (d.text((14,y-20),str(i),font=f,fill=(150,196,180)) if i%5==0 else None)
    d.rectangle([m,m,w-m,h-m],outline=(150,196,180),width=5); d.line([(m,h-m),(m+h-2*m,m)],fill=(62,128,112),width=2); d.line([(w-m,h-m),(w-m-(h-2*m)*.577,m)],fill=(62,128,112),width=2)
    r=random.Random(2)
    for _ in range(170): x,y,a,l=r.uniform(m,w-m),r.uniform(m,h-m),r.choice((0,0,1.57,1.57,r.uniform(0,3))),r.uniform(20,260); d.line([(x,y),(x+l*math.cos(a),y+l*math.sin(a))],fill=(11,54,46) if r.random()<.6 else (30,92,80),width=1)
    p=TMP+'tappetino.png'; im.save(p); return p
def carta():
    w,h=1100,2520; im=Image.new('RGB',(w,h),(240,234,216)); d=ImageDraw.Draw(im)
    for x in range(0,w,50): d.line([(x,0),(x,h)],fill=(206,212,214),width=2)
    for y in range(0,h,50): d.line([(0,y),(w,y)],fill=(206,212,214),width=2)
    n=np.random.default_rng(3).normal(0,2.2,(h,w,1)); im=Image.fromarray((np.asarray(im)+n).clip(0,255).astype('u1')); d=ImageDraw.Draw(im,'RGBA'); d.ellipse([640,2050,960,2370],outline=(120,82,40,60),width=16); d.ellipse([650,2064,952,2362],outline=(120,82,40,34),width=8); p=TMP+'carta.png'; im.save(p); return p
def foto_mat(nome,p,rough=.8,coat=0):
    m=bpy.data.materials.new(nome); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(p,check_existing=True); nt.links.new(im.outputs[0],b.inputs['Base Color']); b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat; return m
def foglio(nome,x0,y0,x1,y1,z,mat,rot=0):
    bm=bmesh.new(); U=bm.loops.layers.uv.verify(); f=bm.faces.new([bm.verts.new((x,y,z)) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]); [setattr(l[U],'uv',c) for l,c in zip(f.loops,((0,0),(1,0),(1,1),(0,1)))]; o=kit._finish(nome,bm,'plastic_white',uv=False); o.data.materials.clear(); o.data.materials.append(mat); c=Vector(((x0+x1)/2,(y0+y1)/2,0)); o.matrix_world=Matrix.Translation(c)@Matrix.Rotation(math.radians(rot),4,'Z')@Matrix.Translation(-c); return o
kit.nuovi(banco=T_((.115,.066,.036),'old_wooden_floor_01',.95,rough=.9,nor=.7),piombo=C((.30,.31,.33),.55,.8),nastro_g=C((.80,.46,.03),.55),carbonio=C((.022,.023,.026),.28),etich=C((.62,.05,.04),.4),ceram=C((.72,.45,.12),.5),treccia=C((.62,.32,.16),.42,1),schermo=C((.02,.10,.12),.2),plastica_n=C((.022,.023,.026),.45),plastica_g=C((.42,.41,.38),.4),blu_p=C((.02,.16,.55),.3),caucciu=C((.02,.02,.02),.9),verde_l=C((.02,.9,.2),.4,emit=(.4,6,1.2)))
for k,v in vernici.PAL.items(): MATS.setdefault(k,C((.5,.5,.5),.5))
def gruppo(f,*a,**k):
    n=set(bpy.data.objects); f(*a,**k); return [o for o in bpy.data.objects if o not in n]
def metti(L,x,y,rot=0,z=0,s=1): return group(L,(x,y,z),(0,0,rot),s)
# ---------------------------------------------------------------- pezzi, tutti attorno all'origine, distesi
def motore(t):
    """in piedi verso +x, disteso: cassa, collettore, pignone, fili"""
    r=.0145; z=r; cassa,fondo=dict(serie=('alu','plastica_n'),spinto=('nero','etich'),schermato=('treccia','plastica_n'))[t]
    cyl('m',(-.022,0,z),r,.036,cassa,seg=40,axis=0,bevel=.0022); cyl('m',(-.031,0,z),r*.96,.010,fondo,seg=40,axis=0,bevel=.0014); cyl('m',(.0140,0,z),.0052,.0035,cassa,seg=24,axis=0); cyl('m',(.0170,0,z),.0016,.013,'acciaio',seg=12,axis=0,bevel=0)
    bm=bmesh.new(); n=12; P=[]
    for i in range(n*2): a=math.pi*i/n; rr=.0062 if i%2 else .0046; P.append((rr*math.cos(a),rr*math.sin(a)))
    f=bm.faces.new([bm.verts.new((0,x,y)) for x,y in P]); e=bmesh.ops.extrude_face_region(bm,geom=[f]); [setattr(v,'co',v.co+Vector((.0060,0,0))) for v in e['geom'] if isinstance(v,bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); o=kit._finish('m',bm,'ottone'); move(o,(.0215,0,z))
    if t=='serie': cyl('m',(-.010,0,z),r+.0002,.014,'crema',seg=40,axis=0,bevel=0); [box('m',(x-.0022,-.0044,z+r-.0020),(x+.0022,.0044,z+r+.0002),'plastica_n',bevel=.0004) for x in(-.017,.008)]
    if t=='spinto': [cyl('m',(-.019+i*.0046,0,z),r+.0040,.0014,'etich',seg=44,axis=0,bevel=.0003) for i in range(7)]; box('m',(-.018,-.0050,z+r+.0034),(.010,.0050,z+r+.0046),'nero',bevel=.0004)
    if t=='schermato':
        for i in range(17): tube('m',[(-.0205+i*.0020+.0010*math.sin(a*3+i),(r+.0003)*math.cos(a),z+(r+.0003)*math.sin(a)) for a in np.linspace(0,2*math.pi,33)[:-1]],.00045,'treccia',4,closed=True)
        for x,y,a in((-.028,.0075,20),(-.028,-.0075,-20),(-.033,0,0)): g=gruppo(lambda:(cyl('m',(0,0,0),.0042,.0018,'ceram',seg=20,axis=2,bevel=.0007),tube('m',[(.001,0,.0009),(.007,0,.0006)],.0004,'acciaio',5),tube('m',[(-.001,0,.0009),(-.007,0,.0006)],.0004,'acciaio',5))); move_=[move(o,(x,y,2*r-.004+.0035),(0,0,a)) for o in g]
    for s,m in((1,'ledr'),(-1,'plastica_n')): tube('m',spline([(-.030,s*.006,z+.006),(-.036,s*.010,.012),(-.040,s*.016,.0030),(-.032,s*.020,.0018),(-.022,s*.0195,.0018)],6),.0016 if t!='spinto' else .0022,m,8)
def telaio(t):
    z=.0025; mat=dict(serie='plastica_n',zavorra='plastica_n',forato='carbonio')[t]; P=[(-.082,-.017),(-.070,-.024),(-.046,-.026),(-.030,-.030),(.030,-.030),(.046,-.026),(.070,-.024),(.082,-.017),(.082,.017),(.070,.024),(.046,.026),(.030,.030),(-.030,.030),(-.046,.026),(-.070,.024),(-.082,.017)]
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new((x,y,0)) for x,y in P]); e=bmesh.ops.extrude_face_region(bm,geom=[f]); [setattr(v,'co',v.co+Vector((0,0,z))) for v in e['geom'] if isinstance(v,bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); o=kit._finish('t',bm,mat); m=o.modifiers.new('b','BEVEL'); m.width=.0006; m.segments=2; m.limit_method='ANGLE'
    buchi=[(-.074,.010,.0018),(-.074,-.010,.0018),(.074,.010,.0018),(.074,-.010,.0018)]
    if t=='forato': buchi+=[(x,y,.0052) for x in(-.052,-.034,-.016,.002,.020,.038,.056) for y in(-.0125,.0125)]+[(x,0,.0036) for x in(-.061,-.043,-.025,-.007,.011,.029,.047)]
    for x,y,r in buchi:
        k=cyl('ferro_',(x,y,-.01),r,.03,'nero',seg=28,bevel=0); q=o.modifiers.new('c','BOOLEAN'); q.object=k; q.operation='DIFFERENCE'; q.solver='EXACT'; k.hide_render=True; k['ferro']=1
    if t!='forato':
        for y in(-.0275,.0275): box('t',(-.044,y-.0012,z),(.044,y+.0012,z+.0085),mat,bevel=.0006)
        for x in(-.040,-.020,0,.020,.040): box('t',(x-.0008,-.0265,z),(x+.0008,.0265,z+.0028),mat,bevel=.0003)
        for x in(-.068,.068): box('t',(x-.0085,-.0145,z),(x+.0085,.0145,z+.0100),mat,bevel=.0020,seg=2)
    else:
        for x in(-.068,.068): box('t',(x-.0070,-.0110,z),(x+.0070,.0110,z+.0040),'alu',bevel=.0010)
    if t=='zavorra':
        for x in(-.030,0,.030): 
            for y in(-.0150,.0150): box('t',(x-.0125,y-.0085,z+.0002),(x+.0125,y+.0085,z+.0078),'piombo',bevel=.0014,seg=2)
        for x in(-.0300,.0300): box('t',(x-.0040,-.0262,z+.0078),(x+.0040,.0262,z+.0084),'nastro_g',bevel=0)
def gomme(t):
    a=ruote.gomma(t,.0305)+ruote.cerchio('buggy',.0305); [move(o,(0,0,0),(0,-90,0)) for o in a]; [move(o,(-.024,.002,.0155)) for o in a]; b=ruote.gomma(t,.0305)+ruote.cerchio('buggy',.0305); [move(o,(.033,.001,.032),(0,0,8)) for o in b]
def antenna(t):
    l=dict(serie=.125,lunga=.244,corta=.058)[t]; r=.0013 if t!='corta' else .0028; x0=-l/2; tube('a',spline([(x0+l*u,.0040*math.sin(u*3.1)*(1 if t=='lunga' else .4),.0030) for u in np.linspace(0,1,7)],6),r,'plastica_n',10); lathe('a',[(0,-.002),(.0030,-.0012),(.0036,.0012),(.0024,.0036),(0,.0040)],'etich',16); move(bpy.data.objects[-1] if 0 else [o for o in bpy.data.objects if o.name.startswith('a')][-1],(x0+l,0,.0036),(0,90,0)); cyl('a',(x0-.004,0,.0035),.0034,.009,'ottone' if t!='corta' else 'plastica_n',seg=20,axis=0,bevel=.0006)
    if t=='lunga': tube('a',[(x0+.006+.0011*k/3.2,.0030*math.cos(k*.9),.0035+.0030*math.sin(k*.9)) for k in range(0,62)],.0006,'cromo',5)
def levetta(x,y,z,r=.0125,anello='cromo',col='plastica_n'):
    cyl('l',(x,y,z),r,.0014,'nero',seg=36,bevel=.0004); lathe('l',[(r*.96,.0004),(r*1.08,.0018),(r*1.14,.0006),(r*1.14,-.001)],anello,40,(x,y,z)); lathe('l',[(0,.0080),(r*.50,.0062),(r*.62,.0030),(r*.70,.0008)],col,30,(x,y,z+.0004)); cyl('l',(x+.0016,y+.0010,z+.0070),.0017,.0120,'cromo',seg=14); lathe('l',[(0,.0060),(.0030,.0056),(.0036,.0030),(.0030,.0004),(0,.0)],'plastica_n',18,(x+.0016,y+.0010,z+.0180))
def radio(t):
    if t=='bassa': # la vecchia scatola a due leve con l'antenna a cannocchiale
        box('r',(-.062,-.040,0),(.062,.034,.026),'plastica_g',bevel=.0050,seg=4); box('r',(-.056,-.034,.0258),(.056,.028,.0272),'crema',bevel=.0008); [levetta(x,-.010,.0272) for x in(-.034,.034)]; box('r',(-.013,-.026,.0270),(.013,-.008,.0290),'nero',bevel=.0010); box('r',(-.0115,-.0245,.0286),(.0115,-.0095,.0294),'crema',bevel=.0002); tube('r',[(0,-.0235,.0297),(.0055,-.0125,.0297)],.0004,'ledr',5); box('r',(-.0060,.004,.0270),(.0060,.0085,.0300),'etich',bevel=.0008); cyl('r',(.018,.0065,.0270),.0022,.0022,'ledr',seg=14); box('r',(-.056,.0175,.0272),(.056,.0235,.0278),'etich',bevel=0)
        p=[(0,.030,.018)]; L=[.050,.045,.040,.036]; y=.030
        for i,l in enumerate(L): cyl('r',(0,y,.018),.0042-.0008*i,l,'cromo',seg=18,axis=1,bevel=.0003); y+=l-.002
        lathe('r',[(0,.0040),(.0026,.0030),(.0030,.0010),(.0020,-.0004),(0,-.0006)],'cromo',14); move([o for o in bpy.data.objects if o.name.startswith('r')][-1],(0,y,.018),(-90,0,0)); tube('r',spline([(-.050,.034,.020),(-.040,.044,.030),(0,.047,.034),(.040,.044,.030),(.050,.034,.020)],6),.0020,'cromo',10)
    elif t=='media':
        bm=bmesh.new(); P=[(-.066,-.030),(-.060,-.044),(-.042,-.046),(-.030,-.034),(.030,-.034),(.042,-.046),(.060,-.044),(.066,-.030),(.062,.022),(.050,.034),(-.050,.034),(-.062,.022)]; f=bm.faces.new([bm.verts.new((x,y,0)) for x,y in P]); e=bmesh.ops.extrude_face_region(bm,geom=[f]); [setattr(v,'co',v.co+Vector((0,0,.024))) for v in e['geom'] if isinstance(v,bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); o=kit._finish('r',bm,'plastica_n',smooth=True); m=o.modifiers.new('b','BEVEL'); m.width=.0055; m.segments=4
        [levetta(x,-.004,.0242,.0120,'alu') for x in(-.036,.036)]; box('r',(-.015,-.010,.0238),(.015,.012,.0252),'schermo',bevel=.0008); box('r',(-.0125,-.0075,.0250),(.0125,.0095,.0256),'verde_l',bevel=0) if 0 else None; [box('r',(-.0110+i*.0062,-.0265,.0238),(-.0068+i*.0062,-.0220,.0256),'blu_p',bevel=.0008) for i in range(4)]; box('r',(-.030,.0200,.0238),(.030,.0240,.0246),'blu_p',bevel=0); cyl('r',(.024,.030,.013),.0052,.012,'plastica_n',seg=22,axis=1,bevel=.0012); cyl('r',(.024,.040,.013),.0036,.052,'plastica_n',seg=20,axis=1,bevel=.0016); [cyl('r',(x,.0275,.0236),.0018,.0044,'cromo',seg=12) for x in(-.044,-.030,.044)]
    else: # a pistola col volantino, coricata sul fianco
        box('r',(-.050,.004,0),(.030,.044,.034),'bianco',bevel=.0085,seg=4); box('r',(-.030,-.060,.004),(-.002,.012,.030),'plastica_n',bevel=.0090,seg=4); box('r',(-.036,-.070,.002),(.004,-.054,.032),'plastica_n',bevel=.0060,seg=3); tube('r',spline([(.004,.002,.017),(.012,-.010,.017),(.009,-.024,.017)],6),.0030,'alu',10); box('r',(-.044,.012,.0335),(-.012,.036,.0348),'schermo',bevel=.0008); [box('r',(-.041,.0145+i*.0062,.0346),(-.041+w,.0175+i*.0062,.0351),'verde_l',bevel=0) for i,w in enumerate((.018,.024,.012))]
        cyl('r',(.028,.024,.017),.0050,.012,'alu',seg=20,axis=0); lathe('r',[(.0235,-.0090),(.0262,-.0076),(.0268,0),(.0262,.0076),(.0235,.0090),(.0190,.0086),(.0190,-.0086),(.0235,-.0090)],'caucciu',48); q=[o for o in bpy.data.objects if o.name.startswith('r')][-1]; move(q,(.047,.024,.0285),(0,90,0)); [tube('r',[(.047,.024,.0285),(.047,.024+.021*math.cos(a),.0285+.021*math.sin(a))],.0020,'alu',8) for a in np.linspace(0,2*math.pi,6)[:-1]]; cyl('r',(-.040,.043,.017),.0046,.034,'plastica_n',seg=18,axis=1,bevel=.0016); box('r',(-.008,.0125,.0338),(.0185,.0165,.0344),'etich',bevel=0)
def vettura(n):
    """n: buggy_<livrea> o il nome di una macchina dei boss"""
    if n.startswith('buggy'):
        z=np.load(RADICE+'build/car.npz'); J=json.load(open(RADICE+'build/car.json')); P,N,U,M,F,K=[z[k] for k in('P','N','U','M','F','K')]; I=np.eye(3); D=np.diag([-1.,-1,1]); X=np.diag([-1.,1,1]); pose=[('corpo',I,(0,0,0))]
        for sx,y in((1,WB),(-1,WB),(1,-WB),(-1,-WB)):
            H=I if sx>0 else D; c=np.array([sx*TR,y,WR]); pose+=[('braccio',H,np.array([sx*.022,y,.0195])),('mozzo',H,c),('albero',H,c)]; a=np.array([sx*.0440,y+(.0195 if y>0 else -.0215),.0235]); b=np.array([sx*.0295,y+(.0195 if y>0 else -.0215),.0705]); d=b-a; L=np.linalg.norm(d); q=d/L; x=np.cross([0,1,0],q); x/=np.linalg.norm(x); pose.append(('ammo',np.stack([x,np.cross(q,x),q],1)*np.array([1,1,L/.046]),a))
        for k,(nodo,R,t) in enumerate(pose):
            f=F[K==J['nodes'].index(nodo)]; u,inv=np.unique(f,return_inverse=True); inv=inv.reshape(-1,3); inv=inv if np.linalg.det(R)>0 else inv[:,::-1]; me=bpy.data.meshes.new('v'); me.from_pydata((P[u]@R.T+np.array(t)).tolist(),[],inv.tolist()); ul=me.uv_layers.new(); ul.data.foreach_set('uv',U[u][inv.ravel()].astype('f4').ravel()); mt=M[u][inv[:,0]]; ids=np.unique(mt); [me.materials.append(kit.material(J['pal'][i])) for i in ids]; me.polygons.foreach_set('material_index',np.searchsorted(ids,mt).astype('i4')); nn=(N[u]@np.linalg.inv(R)); nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9); me.normals_split_custom_set_from_vertices(nn.tolist()); o=bpy.data.objects.new('v',me); bpy.context.collection.objects.link(o)
        r='buggy'
    else: f,r=macchine.AUTO[n]; f()
    if r: macchine.ruote_prova(n.split('_')[0],'serie',r)
# posti sul banco: nome -> (funzione, argomento, x, y, giro, scala)
V={'motore_serie':(motore,'serie',.250,.500,0,1.12),'motore_spinto':(motore,'spinto',.341,.500,0,1.12),'motore_schermato':(motore,'schermato',.432,.500,0,1.12),
 'antenna_lunga':(antenna,'lunga',.612,.537,0,1),'antenna_serie':(antenna,'serie',.553,.497,0,1),'antenna_corta':(antenna,'corta',.690,.497,0,1),
 'gomme_serie':(gomme,'serie',.250,.082,0,1),'gomme_lisce':(gomme,'lisce',.348,.082,0,1),'gomme_tasselli':(gomme,'tasselli',.446,.082,0,1),'gomme_chiodi':(gomme,'chiodi',.544,.082,0,1),
 'telaio_serie':(telaio,'serie',.680,.128,0,.78),'telaio_zavorra':(telaio,'zavorra',.680,.077,0,.78),'telaio_forato':(telaio,'forato',.680,.026,0,.78),
 'radio_media':(radio,'media',.095,.452,0,.94),'radio_bassa':(radio,'bassa',.095,.232,0,.90),'radio_alta':(radio,'alta',.100,.090,0,.84)}
AUTO_XY=(.470,.296)
def scena():
    d=tappetino(); foglio('banco',-.3,-.3,1.3,.9,0,kit.material('banco')); o=bpy.data.objects['banco']; bm=bmesh.new(); bm.from_mesh(o.data); U=bm.loops.layers.uv.verify(); [setattr(l[U],'uv',(l.vert.co.x/.95,l.vert.co.y/.95)) for f in bm.faces for l in f.loops]; bm.to_mesh(o.data); bm.free()
    foglio('tappetino',.205,.170,.735,.425,.0016,foto_mat('tappetino',d,.72)); box('bordo_t',(.2045,.1695,0),(.7355,.4255,.0015),'plastica_n',bevel=.0005); foglio('carta',.772,.028,.988,.532,.0008,foto_mat('carta',carta(),.92),-.7)
    for x,y,a in((.880,.5335,3),(.790,.030,38)): q=foglio('scotch',x-.030,y-.009,x+.030,y+.009,.0012,kit.material('nastro_g'),a)
    def attrezzo(i,x,y,rot,s=1,skip=None): L=model(i,(0,0,0),skip=skip); dg=bpy.context.evaluated_depsgraph_get(); dg.update(); B=np.array([o.matrix_world@Vector(c) for o in L for c in o.bound_box]); d=B.max(0)-B.min(0); giu=[(0,0,0),(90,0,0),(0,90,0)][int(np.argmin(d[[2,1,0]]))]; group(L,(0,0,0),giu); dg=bpy.context.evaluated_depsgraph_get(); dg.update(); B=np.array([o.matrix_world@Vector(c) for o in L for c in o.bound_box]); c=(B.max(0)+B.min(0))/2; group(L,(-c[0],-c[1],-B[:,2].min())); group(L,(x,y,.0017),(0,0,rot),s); return L
    attrezzo('screwdriver',.236,.300,2,.92); attrezzo('pliers',.690,.292,8); attrezzo('combination_wrench',.7535,.300,4,.80); attrezzo('measuring_tape_01',.036,.352,24,.9); attrezzo('small_oil_can_01',.180,.345,40,.5) if 0 else None
    r=random.Random(5)
    for i in range(9): x,y=r.uniform(.625,.660),r.uniform(.190,.215); cyl('vite',(x,y,.0018),.0022,.0016,'acciaio',seg=14); cyl('vite',(x,y,.0032),.0011,.0004,'nero',seg=6,bevel=0)
    for i in range(5): x,y=r.uniform(.222,.250),r.uniform(.190,.212); g=gruppo(lambda:(cyl('vite',(0,0,.0012),.0010,.0085,'acciaio',seg=10,axis=0,bevel=0),cyl('vite',(-.0016,0,.0012),.0020,.0018,'acciaio',seg=12,axis=0,bevel=.0003))); [move(o,(x,y,.0017),(0,0,r.uniform(0,360))) for o in g]
def luce():
    sc=bpy.context.scene; sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=24 if PROVA else 160; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.use_adaptive_sampling=True; c.adaptive_threshold=.03 if PROVA else .015; k=PX/(2 if PROVA else 1); sc.render.resolution_x=int(k); sc.render.resolution_y=int(k*LY/LX); sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=.35; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; nt=w.node_tree; e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(RADICE+'assets_src/hdri/palermo_square_2k.hdr'); nt.links.new(e.outputs[0],nt.nodes['Background'].inputs[0]); nt.nodes['Background'].inputs[1].default_value=.16
    def area(p,q,e,s,c): l=bpy.data.lights.new('l','AREA'); l.energy=e; l.size=s; l.color=c; o=bpy.data.objects.new('l',l); o.location=p; o.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
    area((.16,.62,.62),(.46,.27,0),7.5,.13,(1,.84,.64)); area((.9,-.2,.9),(.55,.3,0),2.0,.6,(.72,.84,1))
    cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=LX; co=bpy.data.objects.new('c',cam); co.location=(LX/2,LY/2,2); sc.collection.objects.link(co); sc.camera=co; return sc
def ritaglio(sc,nome,L,fondo,alt=.030):
    """solo gli oggetti L, con la loro ombra sul banco: un'immagine con la trasparenza e il suo posto"""
    for o in bpy.data.objects:
        if o.type=='MESH': o.hide_render=o not in L and o.name not in('banco','tappetino'); o.is_shadow_catcher=o in fondo
    for o in L: o.hide_render=bool(o.get('ferro',0))
    dg=bpy.context.evaluated_depsgraph_get(); dg.update(); B=np.array([o.matrix_world@Vector(c) for o in L if not o.get('ferro') for c in o.bound_box]); a,b=B.min(0),B.max(0); h=b[2]; x0,x1,y0,y1=a[0]-.008,b[0]+.012+h*.75,a[1]-.012-h*.95,b[1]+.008; x0,y0=max(0,x0),max(0,y0); x1,y1=min(LX,x1),min(LY,y1); r=sc.render; r.film_transparent=True; r.use_border=True; r.use_crop_to_border=True; r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=x0/LX,x1/LX,y0/LY,y1/LY; r.filepath=TMP+nome+'.png'; bpy.ops.render.render(write_still=True)
    im=Image.open(TMP+nome+'.png'); im.save(O+nome+'.webp',quality=86,method=6,alpha_quality=88); k=r.resolution_x; return [round(round(x0/LX*k)/k*100,3),round((1-round(y1/LY*r.resolution_y)/r.resolution_y)*100,3),round(im.width/k*100,3),round(im.height/r.resolution_y*100,3)]
if __name__=='__main__':
    scena(); sc=luce(); posti=json.load(open(O+'posti.json')) if os.path.exists(O+'posti.json') else {}; base=[o for o in bpy.data.objects if o.type=='MESH']; fondo=[bpy.data.objects['banco'],bpy.data.objects['tappetino']]; vernici.cicli('')
    if not SOLO or 'banco' in SOLO:
        sc.render.filepath=TMP+'banco.png'; sc.render.use_border=False; sc.render.film_transparent=False; bpy.ops.render.render(write_still=True); Image.open(TMP+'banco.png').convert('RGB').save(O+'banco.jpg',quality=84); print('banco',flush=True)
    for n,(f,a,x,y,rot,s) in V.items():
        if SOLO and n not in SOLO: continue
        L=gruppo(f,a); vernici.cicli('nessuna'); metti(L,x,y,rot,.0004,s); posti[n]=ritaglio(sc,n,L,fondo); [bpy.data.objects.remove(o,do_unlink=True) for o in L]; print(n,posti[n],flush=True)
    for n in ['buggy_%d'%i for i in range(16)]+list(macchine.AUTO):
        if SOLO and n not in SOLO: continue
        L=gruppo(vettura,n); metti(L,*AUTO_XY,-90,.0018); m=bpy.data.materials.get('livrea'); 
        if m: # la foto della carrozzeria giusta
            nt=m.node_tree; b=nt.nodes['Principled BSDF']; [nt.nodes.remove(q) for q in list(nt.nodes) if q.type=='TEX_IMAGE']; p=RADICE+f"game/assets/tex/livrea_{n.split('_')[1] if n.startswith('buggy') else n}.jpg"
            if os.path.exists(p): im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(p,check_existing=True); uv=nt.nodes.new('ShaderNodeUVMap'); nt.links.new(uv.outputs[0],im.inputs[0]); nt.links.new(im.outputs[0],b.inputs['Base Color'])
        vernici.SQUADRA=[(.62,.06,.05),(.70,.22,.03),(.72,.43,.02),(.05,.34,.13),(.62,.14,.02),(.05,.20,.62),(.60,.05,.05),(.70,.48,.15),(.75,.47,.02),(.80,.20,.01),(.05,.20,.58),(.72,.70,.64),(.04,.24,.09),(.05,.28,.06),(.45,.03,.03),(.20,.08,.52)][int(n.split('_')[1])] if n.startswith('buggy') else (.35,.75,.02) if n=='prototipo' else (.62,.06,.05); liv=[q for q in bpy.data.materials if q.name=='livrea']; vernici.cicli('nessuna'); posti[n]=ritaglio(sc,n,L,fondo); [bpy.data.objects.remove(o,do_unlink=True) for o in L]; print(n,posti[n],flush=True)
    json.dump(posti,open(O+'posti.json','w'),separators=(',',':'))
