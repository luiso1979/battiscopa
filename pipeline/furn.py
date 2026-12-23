"""arredi, oggetti a terra, pista"""
from kit import *
import arch
def sim(o,frames=24,colliders=(),pressure=None,mass=.3,stiff=15,bend=.5,shrink=0,gravity=1,dist=.004,quality=6):
    sc=bpy.context.scene; sc.gravity=(0,0,-9.81*gravity); sc.frame_set(1)
    c=o.modifiers.new('c','CLOTH'); s=c.settings; s.quality=quality; s.mass=mass; s.tension_stiffness=stiff; s.compression_stiffness=stiff; s.shear_stiffness=stiff*.5; s.bending_stiffness=bend; s.air_damping=3; s.shrink_min=shrink
    if pressure is not None: s.use_pressure=True; s.uniform_pressure_force=pressure
    c.collision_settings.distance_min=dist; c.point_cache.frame_end=frames+1
    mods=[]
    for k in colliders: m=k.modifiers.new('col','COLLISION'); k.collision.thickness_outer=dist; mods.append((k,m))
    for f in range(1,frames+1): sc.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data=me
    for k,m in mods: k.modifiers.remove(m)
    sc.frame_set(1); me.shade_smooth(); return o
def subbox(name,size,n,mat,**k):
    """scatola suddivisa, spigoli vivi, uv in metri"""
    x,y,z=size; bm=bmesh.new(); V={}
    def v(i,j,l):
        key=(i,j,l)
        if key not in V: V[key]=bm.verts.new((x*(i/n[0]-.5),y*(j/n[1]-.5),z*(l/n[2]-.5)))
        return V[key]
    for l in (0,n[2]):
        for i in range(n[0]):
            for j in range(n[1]): bm.faces.new((v(i,j,l),v(i+1,j,l),v(i+1,j+1,l),v(i,j+1,l)))
    for j in (0,n[1]):
        for i in range(n[0]):
            for l in range(n[2]): bm.faces.new((v(i,j,l),v(i+1,j,l),v(i+1,j,l+1),v(i,j,l+1)))
    for i in (0,n[0]):
        for j in range(n[1]):
            for l in range(n[2]): bm.faces.new((v(i,j,l),v(i,j+1,l),v(i,j+1,l+1),v(i,j,l+1)))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); return _f(name,bm,mat,**k)
import kit
def _f(name,bm,mat,**k): return kit._finish(name,bm,mat,**k)
def cushion(name,size,mat,puff=2.2,seed=0,res=.035,**k):
    n=[max(4,round(s/res)) for s in size]; n[2]=max(3,round(size[2]/.04)); o=subbox(name,size,n,mat,smooth=True,**k); r=random.Random(seed)
    for v in o.data.vertices: v.co+=Vector((r.uniform(-1,1),r.uniform(-1,1),r.uniform(-1,1)))*.0015
    sim(o,18,pressure=puff,mass=.25,stiff=30,bend=.8,shrink=-.015,gravity=0,quality=5); return o
def sofa(x0,x1,y0,y1,mat='sofa'):
    """divano a tre posti su piedini alti: sotto ci si corre"""
    c=.145; L=x1-x0; D=y1-y0; aw=.17
    box('divano',(x0+.02,y0+.03,c),(x1-.02,y1,c+.17),mat,bevel=.025,seg=4,lm=55,grain=0)
    for a in (x0,x1-aw): box('divano',(a,y0+.02,c+.02),(a+aw,y1-.01,.60),mat,bevel=.045,seg=5,lm=55,grain=2)
    box('divano',(x0+.05,y1-.20,c+.10),(x1-.05,y1+.0,.80),mat,bevel=.055,seg=5,lm=55,grain=2)
    w=(L-2*aw)/3
    for i in range(3):
        cx=x0+aw+w*(i+.5); s=cushion('cuscino',(w-.006,D-.24,.155),mat,2.6,i,lm=70); move(s,(cx,y0+(D-.24)/2+.012,c+.17+.075),(0,0,(-.6,.4,.3)[i])); b=cushion('schienale',(w-.03,.17,.44),mat,2.4,10+i,lm=70); move(b,(cx,y1-.31,c+.17+.155+.205),(-13+i,0,(1.5,-1,.6)[i]))
    for x in (x0+.10,x0+L/2,x1-.10):
        for y in (y0+.10,y1-.09): cyl('piedino',(x,y,0),.013,c+.005,'oak',seg=16,r2=.021,lm=0)
def curtain(x0,x1,y,z0,z1,mat='curtain',folds=9,amp=.045,seed=1):
    r=random.Random(seed); nx,nz=folds*10,26; ph=[r.uniform(0,6.28) for _ in range(6)]; bm=bmesh.new(); V=[]
    for j in range(nz+1):
        t=j/nz; z=z1+(z0-z1)*t; row=[]
        for i in range(nx+1):
            u=i/nx; a=amp*(.55+.45*t)*(1+.25*math.sin(3*u*6.28+ph[0])); w=folds*6.28*u+.5*math.sin(2*6.28*u+ph[1])+.35*t*math.sin(5*u*6.28+ph[2])
            row.append(bm.verts.new((x0+(x1-x0)*u+.012*math.sin(2*w+ph[3])*t, y+a*math.sin(w)+.012*t*math.sin(7*t+9*u+ph[4]), z)))
        V.append(row)
    for j in range(nz):
        for i in range(nx): bm.faces.new((V[j][i],V[j][i+1],V[j+1][i+1],V[j+1][i]))
    uvl=bm.loops.layers.uv.verify(); s=1/MATS[mat]['size']; wide=(x1-x0)*2.1
    for j,f in enumerate(bm.faces):
        for l in f.loops: pass
    o=_f('tenda',bm,mat,smooth=True,lm=0,col=0); me=o.data; uv=me.uv_layers[0].data
    for p in me.polygons:
        for li in p.loop_indices:
            vi=me.loops[li].vertex_index; j,i=divmod(vi,nx+1); uv[li].uv=(i/nx*wide*s,j/nz*(z1-z0)*s)
    return o
def tende():
    for (a,b,_,_) in (arch.FW1,arch.FW2):
        tube('bastone',[(a-.42,.115,2.52),(b+.42,.115,2.52)],.012,'black_metal',12,col=0)
        for s in (a-.44,b+.44): lathe('pomolo',[(0,-.02),(.018,-.012),(.022,0),(.018,.012),(0,.02)],'black_metal',12,(0,0,0),col=0); move(bpy.data.objects[-1] if 0 else bpy.context.collection.objects[-1],(s,.115,2.52),(0,90,0))
        curtain(a-.38,a+.12,.115,.012,2.505,folds=6,seed=int(a*10)); curtain(b-.10,b+.38,.115,.012,2.505,folds=6,seed=int(b*10)+1)
    a,b=arch.KW[:2]; tube('bastone',[(a-.25,.10,2.50),(b+.25,.10,2.50)],.010,'trim',10,col=0); curtain(a-.22,a+.06,.10,.80,2.49,'curtain',4,.035,5); curtain(b-.06,b+.22,.10,.80,2.49,'curtain',4,.035,6)
def radiator(c,ax,w,z0=.13,h=.60):
    """termosifone a colonne; c = punto a muro, ax = verso della stanza"""
    n=round(w/.046); o=[]
    for i in range(n):
        x=-w/2+(i+.5)*w/n
        for y in (.050,.102): o.append(tube('termosifone',[(x,y,z0+.03),(x,y,z0+h-.03)],.0135,'radiator',7,col=1 if y==.102 else 0,tl=2.2))
        for z in (z0+.03,z0+h-.03): o.append(box('termosifone',(x-.019,.030,z-.028),(x+.019,.120,z+.028),'radiator',bevel=.010,seg=2,col=0))
    o+=[tube('termosifone',spline([(w/2+.02,.075,z0+.03),(w/2+.06,.075,z0+.03),(w/2+.075,.075,z0+.0),(w/2+.075,.075,0)],5),.009,'chrome',10,col=1),cyl('termosifone',(w/2+.02,.075,z0+.03),.016,.045,'plastic_white',axis=0,col=0)]
    group(o,c,(0,0,ax)); return o
_book=[0]
def book(w,h,t,n,hard=True):
    """libro coricato con dorso lungo -x... copertina dall'atlante n"""
    cu,cv=(n%5)/5,1-(n//5+1)/6; du,dv=1/5,1/6; o=[]; ct=.0022 if hard else .0008; over=.003 if hard else 0
    cov=box('libro',(-w/2,-h/2,0),(w/2,h/2,t),'books',bevel=.0008,seg=1); uv=cov.data.uv_layers[0].data; me=cov.data
    for p in me.polygons:
        for li in p.loop_indices:
            c=me.vertices[me.loops[li].vertex_index].co; nn=p.normal; tw=2*w+t
            if nn.z>.7: u=(w+t+(c.x+w/2))/tw
            elif nn.z<-.7: u=(w/2-c.x)/tw
            elif nn.x<-.7: u=(w+c.z)/tw
            else: u=.02 if c.x>0 else .5
            v=(c.y+h/2)/h; uv[li].uv=(cu+du*(.01+.98*u),cv+dv*(.01+.98*v))
    # blocco pagine sporgente dai tre lati liberi, copertina ridotta a guscio
    pg=box('pagine',(-w/2+.004,-h/2-.0004+over*0,ct),(w/2+.0005,h/2+.0004,t-ct),'pages',bevel=0,col=0); return [cov,pg]
def bookstack(at,items,rot=0,seed=0):
    r=random.Random(seed); z=0; out=[]
    for n,w,h,t in items: g=book(w,h,t,n); group(g,(r.uniform(-.008,.008),r.uniform(-.008,.008),z),(0,0,r.uniform(-9,9))); z+=t; out+=g
    return group(out,at,(0,0,rot))
def bookrow(at,length,rot=0,seed=0,hmax=.25,depth=.17):
    r=random.Random(seed); x=0; out=[]
    while x<length:
        t=r.uniform(.014,.038); h=r.uniform(.19,hmax); w=r.uniform(.125,depth); g=book(w,h,t,r.randrange(28)); group(g,(0,0,0),(0,0,0)); 
        for o in g: move(o,(0,0,0),(90,0,0)); move(o,(0,0,h/2),(0,0,0)); move(o,(0,0,0),(0,0,90)); move(o,(x+0,-.0+w/2-.16/2,0),(0,0,0))
        x+=t+.0006; out+=g
    return group(out,at,(0,0,rot))
def tape(name,pts,w,mat,z=.00035):
    """nastro adesivo steso sul pavimento"""
    P=[Vector((*p,0)) for p in pts]; bm=bmesh.new(); L=[]
    for i,p in enumerate(P):
        t=((P[min(i+1,len(P)-1)]-P[max(i-1,0)])).normalized(); n=Vector((-t.y,t.x,0)); L.append((bm.verts.new(p+n*w/2+Vector((0,0,z))),bm.verts.new(p-n*w/2+Vector((0,0,z)))))
    for (a,b),(c,d) in zip(L,L[1:]):
        f=bm.faces.new((a,b,d,c)); f.normal_update()
        if f.normal.z<0: f.normal_flip()
    return _f(name,bm,mat,lm=0,col=0,tape=1)
def pianta1(at,rot,sc,n,col=1):
    model('potted_plant_01',at,(0,0,rot),sc,only=['leaves'],tris=n,col=0); model('potted_plant_01',at,(0,0,rot),sc,only=['_pot','stem'],tris=6000,skip=['leaves','pebbles'],col=col,tl=1.6); terra(at,.150*sc,.455*sc)
def pianta2(at,rot,sc,n,col=1):
    model('potted_plant_02',at,(0,0,rot),sc,only=['leaves'],tris=n,col=0); model('potted_plant_02',at,(0,0,rot),sc,only=['02_pot'],tris=3600,col=col,tl=1.6); terra(at,.185*sc,.305*sc)
def terra(at,r,z):
    bm=bmesh.new(); bmesh.ops.create_circle(bm,cap_ends=True,segments=28,radius=r); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=1); rr=random.Random(int(r*1e4))
    for v in bm.verts: v.co.z=rr.uniform(-.006,.006)
    bmesh.ops.triangulate(bm,faces=bm.faces[:]); o=_f('terra',bm,'soil',col=0); move(o,(at[0],at[1],at[2]+z))
def soggiorno():
    sofa(6.40,8.70,2.56,3.50)
    group(model('throw_pillows_01',(0,0,0),tris=5000,only=None,col=0),(6.95,2.92,.44),(0,0,-8),.62)
    model('modern_coffee_table_01',(7.1,1.4,.006),(0,0,90)); model('modern_wooden_cabinet',(7.9,4.92,0),tris=12000,tl=2.4)
    model('mid_century_lounge_chair',(5.74,3.60,0),(0,0,62)); model('modern_arm_chair_01',(11.42,.72,0),(0,0,-222),.98)
    t=model('wooden_table_02',(0,0,0)); group(t,(0,0,0),(0,0,0),(1.30,1.20,.95)); group(t,(10.3,2.55,0),(0,0,90))
    for x,y,r in ((9.70,2.18,90),(9.62,2.93,97),(10.90,2.16,-90),(11.03,2.98,-82)): model('dining_chair_02',(x,y,0),(0,0,r),tris=7000)
    s=model('wooden_display_shelves_01',(11.80,3.98,0),tl=1.8); 
    pianta1((11.55,4.85,0),40,1,34000); pianta2((8.05,.36,0),20,.95,12000); pianta2((6.0,-1.05,-.02),140,1.05,6000,0); pianta1((9.75,-1.2,-.02),200,.95,14000,0)
    # sopra il mobile
    model('ceramic_vase_01',(7.05,4.93,.68),tris=4000,col=0); model('ceramic_vase_04',(7.30,4.97,.68),(0,0,70),.8,tris=4000,col=0); model('standing_picture_frame_01',(8.72,4.98,.68),(0,0,-75),col=0); model('alarm_clock_01',(8.40,4.90,.68),(0,0,8),tris=5000,col=0); model('carved_wooden_elephant',(7.70,4.90,.68),(0,0,30),1.3,col=0)
    bookstack((8.05,4.93,.68),[(8,.20,.27,.022),(6,.17,.24,.030),(3,.15,.22,.018)],12,3)
    model('hanging_picture_frame_01',(7.25,5.2,1.55),(0,0,0),col=0); model('hanging_picture_frame_02',(8.25,5.2,1.62),(0,0,0),1.05,col=0); model('fancy_picture_frame_01',(5.55,5.2,1.55),(0,0,0),1.15,col=0)
    # tavolino: oggetti sul bordo nord, corsia libera a sud
    model('potted_plant_04',(7.65,1.652,.396),(0,0,30),.52,tris=7000)
    # tappeto: base; il pelo lo disegna il gioco
    box('tappeto',(5.95,.72,0),(8.95,2.42,.007),'rug_base',bevel=.002,lm=90,col=0,rug=1)
    # rampa: asse di compensato, bordo basso smussato
    bm=bmesh.new(); x0,x1,zt=5.08,6.56,.408; p=[(x0,0,.0005),(x1,0,zt),(x1+.004,0,zt-.018),(x0+.075,0,.0005)]; ya,yb=1.155,1.645
    A=[bm.verts.new((a,ya,c)) for a,_,c in p]; B=[bm.verts.new((a,yb,c)) for a,_,c in p]
    for i in range(4): j=(i+1)%4; bm.faces.new((A[i],A[j],B[j],B[i]))
    bm.faces.new(A[::-1]); bm.faces.new(B); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bmesh.ops.subdivide_edges(bm,edges=[e for e in bm.edges if e.calc_length()>1],cuts=24); _f('rampa',bm,'ply',lm=110,grain=0,ramp=1)
    bookstack((6.02,1.40,0),[(24,.17,.24,.040),(26,.20,.26,.045),(20,.18,.25,.034),(5,.17,.24,.040),(11,.16,.23,.036)],4,8)   # sostegno
    for y in (ya+.030,yb-.030): tape_on_ramp(x0+.05,x1,y,zt,x0)
    ang=math.degrees(math.atan2(zt,x1-x0)); Lr=math.hypot(zt,x1-x0)      # sponde: due listelli avvitati, cosi non si cade di lato
    for y in (ya+.009,yb-.009): b_=box('sponda',(.055,-.009,0),(Lr-.012,.009,.030),'oak_light',bevel=.0015,lm=70); move(b_,(x0,y,.0005),(0,-ang,0))
    # invito alla rampa: due listelli appoggiati a terra, fermati col nastro
    for ya_,yb_ in ((.985,1.158),(1.715,1.642)):
        dx,dy=.50,yb_-ya_; a_=math.degrees(math.atan2(dy,dx)); b_=box('invito',(0,-.010,0),(math.hypot(dx,dy),.010,.045),'oak_light',bevel=.002,lm=70); move(b_,(4.655,ya_,.0004),(0,0,a_))
        for t_ in (.12,.86): c_=box('nastro',(-.012,-.055,.0450),(.012,.055,.0456),'tape_yellow',bevel=0,col=0,tape=1,lm=0); move(c_,(4.655+dx*t_,ya_+dy*t_,.0003),(0,0,a_))
    # lampada da terra
    lathe('lampada',[(0,0),(.135,0),(.138,.008),(.12,.018),(.012,.026),(.011,1.45),(0,1.45)],'black_metal',32,(8.98,2.28,0)); lathe('paralume',[(.115,1.72),(.175,1.40),(.172,1.40),(.112,1.72)],'curtain',40,(8.98,2.28,0),col=0); lathe('lampadina',[(0,1.60),(.028,1.58),(.035,1.55),(.025,1.51),(.013,1.48),(0,1.48)],'lamp_warm',16,(8.98,2.28,0),col=0,lamp=1)
    radiator((12,2.4,0),90,1.05); tende()
    pouf=cushion('pouf',(.46,.46,.34),'pouf',3.4,30,.03,lm=60); move(pouf,(5.02,2.35,.165),(0,0,15))
    # zona box: attrezzi del meccanico lungo lo schienale del divano
    model('screwdriver',(7.35,3.66,.014),(90,0,70)); model('screwdrivers_02',(7.05,3.68,.014),(0,0,80)); model('pliers',(7.62,3.67,.009),(90,0,-60)); model('measuring_tape_01',(8.52,3.70,0),(0,0,95),.8); radio((8.05,3.71,0),97)
    batteria((7.72,3.80,0),12); batteria((8.30,3.66,0),-12); rc_box((6.72,3.68,0),4)
    # prese e fili
    for x,y,a in ((9.5,5.2,0),(6.2,5.2,0),(4.6,2.6,90)): socket((x,y,.30),a)
    tube('filo',spline([(9.5,5.185,.30),(9.5,5.13,.29),(9.46,5.10,.10),(9.35,5.10,.006),(9.2,5.06,.004),(9.05,5.02,.004)],8),.0032,'plastic_black',6,col=0)
def tape_on_ramp(xa,xb,y,zt,x0):
    bm=bmesh.new(); f=lambda x:(x-x0)/(6.56-x0)*zt+.0009; n=14; V=[(bm.verts.new((xa+(xb-xa)*i/n,y-.0095,f(xa+(xb-xa)*i/n))),bm.verts.new((xa+(xb-xa)*i/n,y+.0095,f(xa+(xb-xa)*i/n)))) for i in range(n+1)]
    for (a,b),(c,d) in zip(V,V[1:]):
        q=bm.faces.new((a,c,d,b)); q.normal_update()
        if q.normal.z<0: q.normal_flip()
    _f('nastro',bm,'tape_yellow',col=0,tape=1)
def socket(p,a):
    o=[box('presa',(-.06,-.009,-.04),(.06,0,.04),'plastic_white',bevel=.003,col=0),box('presa',(-.045,-.011,-.022),(.045,-.008,.022),'plastic_white',bevel=.002,col=0)]
    for x in (-.022,.022):
        for z in (-.0095,0,.0095): o.append(cyl('presa',(x,-.0116,z),.0024,.001,'plastic_black',seg=10,axis=1,bevel=0,col=0))
    group(o,p,(0,0,a))
def radio(at,rot):
    """radiocomando a due stick coricato"""
    o=[box('radio',(-.088,-.075,0),(.088,.055,.042),'plastic_black',bevel=.014,seg=4),box('radio',(-.030,-.066,.042),(.030,-.030,.0435),'screen',bevel=.001,col=0),box('radio',(-.07,.04,.02),(-.03,.066,.036),'plastic_grey',bevel=.004,col=0),box('radio',(.03,.04,.02),(.07,.066,.036),'plastic_grey',bevel=.004,col=0)]
    for x in (-.048,.048): o+=[cyl('radio',(x,.005,.041),.024,.003,'alu',col=0),lathe('radio',[(0,.018),(.0115,.017),(.013,.009),(.018,0),(0,0)],'plastic_grey',20,(x,.005,.043),col=0),cyl('radio',(x,.005,.055),.004,.020,'alu',seg=12,col=0),cyl('radio',(x,.005,.073),.0075,.004,'plastic_red',seg=16,col=0)]
    o+=[tube('radio',[(.0,.050,.030),(.0,.085,.034),(.002,.24,.040)],.0032,'plastic_black',8),cyl('radio',(0,-.012,.042),.006,.003,'plastic_red',col=0),box('radio',(-.075,-.052,.042),(-.062,-.046,.0445),'led_green',bevel=.0005,col=0)]
    group(o,at,(0,0,rot))
def batteria(at,rot):
    o=[box('batteria',(-.034,-.012,0),(.034,.012,.017),'plastic_blue',bevel=.003,seg=3),box('batteria',(-.026,-.0123,.004),(.012,-.0118,.013),'tape_yellow',bevel=0,col=0),tube('batteria',spline([(.033,.004,.010),(.05,.006,.012),(.062,.002,.004),(.085,.008,.0022)],5),.0016,'plastic_red',6,col=0),tube('batteria',spline([(.033,-.004,.010),(.052,-.004,.010),(.066,-.006,.004),(.084,.002,.0022)],5),.0016,'plastic_black',6,col=0),box('batteria',(.083,-.001,0),(.095,.012,.007),'tape_white',bevel=.0015,col=0)]
    group(o,at,(0,0,rot))
def rc_box(at,rot):
    """scatola aperta della macchinina"""
    a,b,h,t=.17,.10,.115,.0035; o=[box('scatola',(-a,-b,0),(a,b,t),'cardboard',bevel=0),box('scatola',(-a,-b,0),(-a+t,b,h),'cardboard',bevel=0),box('scatola',(a-t,-b,0),(a,b,h),'cardboard',bevel=0),box('scatola',(-a,-b,0),(a,-b+t,h),'cardboard',bevel=0),box('scatola',(-a,b-t,0),(a,b,h),'cardboard',bevel=0)]
    l=box('scatola',(-a,0,-t/2),(a,.10,t/2),'cardboard',bevel=0,col=0); move(l,(0,b,h),(62,0,0)); m=box('scatola',(-a+.02,-.06,-t/2),(a-.02,0,t/2),'cardboard',bevel=0,col=0); move(m,(0,-b,h),(38,0,0)); group(o+[l,m],at,(0,0,rot))
def cucina():
    x0,x1,y0,y1=arch.ROOMS['kitchen']; D=.60; z0,z1=.10,.87; g=.0015
    def front(ax,c,a,b,za,zb,mat='kitchen',handle='v',s=-1):
        """frontale con maniglia; c = piano della faccia; s = verso della stanza"""
        t=.019; p,q=sorted((c,c+s*t)); f=(lambda u0,u1,w0,w1,p=p,q=q:((p,u0,w0),(q,u1,w1))) if ax==0 else (lambda u0,u1,w0,w1,p=p,q=q:((u0,p,w0),(u1,q,w1)))
        box('frontale',*f(a+g,b-g,za+g,zb-g),mat,bevel=.0018,lm=50,grain=2)
        hy=c+s*(t+.026)
        if handle:
            if handle=='h': u=(a+b)/2; w=zb-.055; P=[(u-.07,w),(u+.07,w)]
            else: u=(b-.045 if handle=='v' else a+.045); w=zb-.09; P=[(u,w-.14),(u,w)]
            pts=[(hy,*q2) if ax==0 else (q2[0],hy,q2[1]) for q2 in P]; tube('maniglia',pts,.0055,'steel',10,col=0)
            for q2 in P:
                e=(c+s*t,*q2) if ax==0 else (q2[0],c+s*t,q2[1]); f2=(hy,*q2) if ax==0 else (q2[0],hy,q2[1]); tube('maniglia',[e,f2],.0045,'steel',8,col=0)
    # fila est
    fx=x1-D+.02; box('zoccolo',(fx+.05,y0,0),(fx+.066,y1,z0),'plinth',bevel=0,lm=60); box('base',(fx+.02,y0,z0),(x1,y1,z1),'kitchen_white',bevel=0,lm=10,col=0)
    ys=[y0,5.92,6.52,7.12,7.72,8.30]
    for i,(a,b) in enumerate(zip(ys,ys[1:])):
        if i==0:
            for w0,w1 in ((z0,.36),(.36,.62),(.62,z1)): front(0,fx,a,b,w0,w1,handle='h')
        elif i==3:   # lavastoviglie
            front(0,fx,a,b,z0,z1,handle='h')
        else: front(0,fx,a,b,z0,z1,handle='v' if i%2 else 'w')
    box('piano',(x1-D-.02,y0,z1),(x1,y1,z1+.038),'counter',bevel=.003,lm=50)
    # lavello e rubinetto
    box('lavello',(11.52,6.62,z1+.0385),(11.94,7.32,z1+.041),'steel',bevel=.001,col=0); box('lavello',(11.56,6.66,z1+.0412),(11.86,7.0,z1+.0416),'plastic_grey',bevel=0,col=0); box('lavello',(11.56,7.02,z1+.0412),(11.86,7.28,z1+.0416),'plastic_grey',bevel=0,col=0)
    tube('rubinetto',spline([(11.91,6.97,z1+.04),(11.91,6.97,z1+.30),(11.88,6.97,z1+.36),(11.78,6.97,z1+.37),(11.71,6.97,z1+.33),(11.70,6.97,z1+.27)],6),.011,'chrome',14,col=0); cyl('rubinetto',(11.91,6.97,z1+.04),.024,.05,'chrome',col=0); tube('rubinetto',[(11.91,7.0,z1+.075),(11.90,7.06,z1+.10)],.006,'chrome',8,col=0)
    # fila nord: frigorifero, cassetti, forno, angolo
    fy=y1-D+.02; bx0=9.02; box('zoccolo',(bx0,fy+.05,0),(fx+.05,fy+.066,z0),'plinth',bevel=0,lm=60); box('base',(bx0,fy+.02,z0),(fx+.03,y1,z1),'kitchen_white',bevel=0,lm=10,col=0); box('fianco',(bx0-.018,fy,0),(bx0,y1,z1),'kitchen',bevel=.001,lm=45)
    for w0,w1 in ((z0,.36),(.36,.62),(.62,z1)): front(1,fy,bx0,9.62,w0,w1,handle='h')
    front(1,fy,9.62,10.22,z0,z1,handle='v'); front(1,fy,10.82,fx,z0,z1,handle='w')
    box('forno',(10.22+g,fy-.021,.26),(10.82-g,fy,z1-.012),'plastic_black',bevel=.003,lm=0); box('forno',(10.26,fy-.024,.31),(10.78,fy-.020,.68),'glass_dark',bevel=.001,col=0); tube('forno',[(10.28,fy-.055,.725),(10.76,fy-.055,.725)],.008,'steel',10,col=0); [tube('forno',[(x,fy-.02,.725),(x,fy-.055,.725)],.006,'steel',8,col=0) for x in (10.30,10.74)]; [cyl('forno',(10.34+.09*i,fy-.021,.80),.017,-.022,'steel',seg=20,axis=1,col=0) for i in range(5)]; front(1,fy,10.22,10.82,z0,.26,handle=None)
    box('piano',(bx0-.02,y1-D-.02,z1),(fx+.0,y1,z1+.038),'counter',bevel=.003,lm=50); box('fornelli',(10.24,8.36,z1+.038),(10.80,8.84,z1+.044),'glass_dark',bevel=.002,col=0)
    # paraschizzi, pensili, luce sotto i pensili, cappa
    plane_grid('piastrelle',1,y1-.004,(bx0,x1),(z1+.038,1.48),[],'tiles_wall',flip=True,lm=50,col=0); plane_grid('piastrelle',0,x1-.004,(y0,y1),(z1+.038,1.48),[(arch.KIW[0]-.04,arch.KIW[1]+.04,1.09,1.6)],'tiles_wall',flip=True,lm=50,col=0)
    box('pensile',(bx0,y1-.34,1.48),(10.22,y1,2.20),'kitchen_white',bevel=0,lm=25,col=0); [front(1,y1-.34,a,a+.40,1.48,2.20,'kitchen_white','v' if i%2 else 'w') for i,a in enumerate((9.02,9.42,9.82))]
    box('luce',(bx0+.05,y1-.30,1.472),(10.18,y1-.27,1.479),'lamp_soft',bevel=0,col=0,lamp=1)
    box('cappa',(10.26,y1-.46,1.55),(10.78,y1,1.61),'steel',bevel=.003,lm=0,col=0); box('cappa',(10.42,y1-.30,1.61),(10.62,y1,H_()),'steel',bevel=.002,lm=0,col=0); box('pensile',(10.82,y1-.34,1.48),(x1,y1,2.20),'kitchen_white',bevel=0,lm=25,col=0); [front(1,y1-.34,a,b,1.48,2.20,'kitchen_white','v') for a,b in ((10.82,11.24),(11.24,11.66))]
    # frigorifero
    box('frigo',(8.37,8.26,.02),(8.97,8.90,1.86),'steel',bevel=.008,seg=3,lm=40); box('frigo',(8.372,8.235,.60),(8.968,8.262,1.85),'steel',bevel=.008,seg=3,lm=40); box('frigo',(8.372,8.235,.05),(8.968,8.262,.592),'steel',bevel=.008,seg=3,lm=40); tube('frigo',[(8.92,8.195,.75),(8.92,8.195,1.25)],.010,'steel',10,col=0); tube('frigo',[(8.92,8.195,.25),(8.92,8.195,.54)],.010,'steel',10,col=0); [tube('frigo',[(8.92,8.195,z),(8.92,8.24,z)],.008,'steel',8,col=0) for z in (.78,1.22,.28,.51)]
    # tavolo e sgabelli
    group(model('round_wooden_table_01',(0,0,0)),(8.72,6.55,0),(0,0,22),(.92,.92,.75)); [model('wooden_stool_01',(x,y,0),(0,0,a),1.04,tris=5000) for x,y,a in ((7.93,6.10,15),(9.36,7.02,70),(9.02,5.78,40))]
    model('wooden_bowl_01',(8.80,6.62,.752),scale=1.0,tris=5000,col=0); [model(m,(8.80+dx,6.62+dy,.752+dz),(a,b,30),tris=2200,col=0) for m,dx,dy,dz,a,b in (('food_apple_01',-.05,.02,.035,10,0),('food_apple_01',.04,.05,.038,-20,8),('lemon',.03,-.05,.085,80,0),('food_lime_01',-.03,-.055,.045,60,20))]
    model('jug_01',(8.50,6.40,.752),(0,0,130),tris=4000,col=0); model('tea_set_01',(8.45,6.80,.752),(0,0,20),1,only=['cup_small_01','saucer'],tris=5000,col=0)
    # sul piano
    model('vintage_electric_kettle',(9.32,8.62,.908),(0,0,-70),.85,tris=6000,col=0); model('wooden_cutting_board',(9.85,8.80,1.05),(78,0,0),1,col=0); model('pot_enamel_01',(10.40,8.60,.914),(0,0,25),1,tris=5000,col=0)
    model('all_purpose_cleaner',(11.70,6.42,.908),(0,0,80),.85,tris=3000,col=0); model('bananas',(11.62,8.10,.945),(0,0,60),1,only=['bunch'],tris=7000,col=0)
    # a terra
    model('plastic_broom',(7.16,8.70,0),(0,0,200),1,tris=7000,drop=True); model('dustpan',(7.42,8.72,0),(0,0,170),1); lathe('cestino',[(0,0),(.12,0),(.125,.01),(.145,.36),(.150,.365),(.146,.37),(.138,.36),(.118,.015),(0,.012)],'plastic_white',40,(7.86,8.66,0))
    latte((9.78,6.98),(9.95,7.36)); lamp((8.72,6.55),2.75)
def H_(): return arch.H
def lamp(xy,z,on=True):
    """globo a sospensione"""
    o=model('modern_ceiling_lamp_01',(xy[0],xy[1],z-1.173),skip=None,col=0); 
    for q in o: q['lampobj']=1
def latte(c,p):
    """cartone di latte rovesciato e pozza"""
    w,h=.036,.17; o=[box('cartone',(-w,-w,0),(w,w,h),'plastic_white',bevel=.002),box('cartone',(-w-.0004,-w-.0004,.05),(w+.0004,w+.0004,.115),'plastic_blue',bevel=.002,col=0)]
    bm=bmesh.new(); A=[bm.verts.new(q) for q in ((-w,-w,h),(w,-w,h),(w,w,h),(-w,w,h),(-w,0,h+.034),(w,0,h+.034),(-w,0,h+.052),(w,0,h+.052))]
    for f in ((0,1,5,4),(2,3,4,5),(3,0,4),(1,2,5),(4,5,7,6)): bm.faces.new([A[i] for i in f])
    o.append(_f('cartone',bm,'plastic_white',col=0)); o.append(cyl('cartone',(0,-.022,h+.012),.0115,.012,'plastic_blue',seg=20,col=0)); group(o,(0,0,0),(-90,0,0)); a=math.degrees(math.atan2(p[1]-c[1],p[0]-c[0])); group(o,(c[0],c[1],w),(0,0,a-90))
def corridoio():
    t=model('small_wooden_table_01',(0,0,0)); group(t,(0,0,0),(0,0,0),(1.0,.78,1.5)); group(t,(4.95,7.70,0),(0,0,180))
    lathe('abatjour',[(0,0),(.055,0),(.058,.01),(.03,.03),(.045,.09),(.05,.14),(.03,.20),(.010,.22),(.010,.27),(0,.27)],'ceramic',32,(4.72,7.68,.80),col=0); lathe('paralume',[(.075,.44),(.125,.25),(.123,.25),(.073,.44)],'curtain',40,(4.72,7.68,.80),col=0); lathe('lampadina',[(0,.37),(.024,.35),(.028,.32),(.012,.27),(0,.27)],'lamp_warm',16,(4.72,7.68,.80),col=0,lamp=1)
    model('ceramic_vase_02',(5.2,7.70,.80),(0,0,0),.7,tris=3500,col=0); bookstack((4.98,7.69,.80),[(20,.13,.20,.018),(22,.13,.20,.014)],20,5)
    model('ornate_mirror_01',(4.95,7.5,1.72),(0,0,180),1.25,tris=9000,col=0); model('wicker_basket_02',(4.88,7.70,0),(0,0,30),1.05,only=None,tris=9000)
    model('rubber_boots',(3.05,7.68,0),(0,0,176),1,only=['boots_l','boots_r'],tris=11000); model('vintage_suitcase',(6.35,7.69,0),(0,0,180),.62,tris=8000)
    model('hanging_picture_frame_02',(2.3,8.9,1.55),(0,0,0),.9,col=0); model('fancy_picture_frame_01',(5.6,8.9,1.6),(0,0,0),1.1,col=0); model('hanging_picture_frame_01',(1.4,5.7,1.55),(0,0,-90),.85,col=0)
    # attaccapanni
    box('attaccapanni',(1.75,7.5,1.62),(2.75,7.522,1.72),'oak',bevel=.004,lm=0,col=0); [tube('gancio',spline([(x,7.52,1.67),(x,7.57,1.655),(x,7.585,1.675),(x,7.59,1.70)],5),.005,'black_metal',8,col=0) for x in (1.9,2.12,2.34,2.56)]; model('fishermans_hat',(2.12,7.60,1.60),(80,0,0),.95,tris=4000,col=0)
    # zerbino, guida, piccola rampa
    box('zerbino',(.14,7.83,0),(.62,8.57,.006),'rug_base',bevel=.002,lm=90,col=0,rug=2); box('guida',(1.75,7.92,0),(4.35,8.50,.0035),'rug_base',bevel=.001,lm=90,col=0,rug=3)
    lamp((3.35,8.2),2.75); lamp((.70,5.9),2.75)
    model('wicker_basket_01',(1.17,6.55,0),(0,0,88),1,tris=9000); pianta2((.30,8.62,0),100,.9,12000)
    box('dock',(6.10,8.80,0),(6.26,8.90,.10),'plastic_white',bevel=.012,seg=3); box('dock',(6.10,8.66,0),(6.26,8.81,.008),'plastic_white',bevel=.003); box('dock',(6.17,8.7985,.075),(6.19,8.8005,.080),'led_blue',bevel=0,col=0)
    for x in (1.6,6.55): socket((x,8.9,.30),0)
    bm=bmesh.new()  # rampa bassa: tagliere appoggiato su un libro
def camera():
    # tunnel di cartone
    a,L,h,t=.315,.66,.34,.004; o=[box('tunnel',(-a,-L/2,0),(-a+t,L/2,h),'cardboard',bevel=0,lm=70),box('tunnel',(a-t,-L/2,0),(a,L/2,h),'cardboard',bevel=0,lm=70),box('tunnel',(-a,-L/2,h-t),(a,L/2,h),'cardboard',bevel=0,lm=70),box('tunnel',(-a,-L/2,0),(a,L/2,.0022),'cardboard',bevel=0,lm=70,col=0)]
    for s in (-1,1):
        for q in (-1,1): f=box('tunnel',(0,-.12,0),(t,0,h-.004),'cardboard',bevel=0,lm=60); move(f,(q*(a-t/2)-t/2,s*L/2,0),(0,0,(180 if s>0 else 0)+q*s*-(20+7*q+4*s))); o.append(f)
        f=box('tunnel',(-a+.004,0,0),(a-.004,.12,t),'cardboard',bevel=0,lm=60,col=0); move(f,(0,s*L/2,h-t),(28 if s>0 else -28,0,0) if s>0 else (0,0,180)); 
        if s<0: move(f,(0,0,0)); 
        o.append(f)
    o.append(box('tunnel',(-.03,-L/2-.001,h),(.03,L/2+.001,h+.0006),'tape_yellow',bevel=0,col=0)); group(o,(.735,2.92,0),(0,0,1))
    # letto
    x0,x1,y0,y1=2.12,4.16,3.18,4.14; 
    for x in (x0+.05,x1-.05):
        for y in (y0+.05,y1-.05): cyl('letto',(x,y,0),.022,.20,'oak_light',seg=20)
    box('letto',(x0,y0,.17),(x1,y1,.30),'oak_light',bevel=.006,lm=45,grain=0); box('letto',(x1-.03,y0,.17),(x1,y1,.78),'oak_light',bevel=.006,lm=45,grain=1); mt=box('materasso',(x0+.03,y0+.03,.30),(x1-.05,y1-.03,.47),'sheet',bevel=.04,seg=5,lm=40,col=1)
    bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=66,y_segments=52,size=.5); [setattr(v,'co',Vector((v.co.x*1.62,v.co.y*1.34,0))) for v in bm.verts]; d=_f('piumone',bm,'duvet',smooth=True,lm=60,col=0); r=random.Random(3)
    for v in d.data.vertices: v.co.z+=r.uniform(0,.004)+.018*math.sin(v.co.x*9)*math.sin(v.co.y*7+1)
    move(d,(x0+.70,(y0+y1)/2-.07,.53),(0,0,4)); bpy.context.view_layer.update(); d.data.transform(d.matrix_world); d.matrix_world.identity()
    fl=box('tmp',(x0-1,y0-1,-.02),(x1+1,y1+1,.0),'trim',bevel=0); sim(d,42,[mt,fl]+[q for q in bpy.context.collection.objects if q.name.startswith('letto')],mass=.35,stiff=12,bend=.25,dist=.006); bpy.data.objects.remove(fl)
    m=d.modifiers.new('s','SOLIDIFY'); m.thickness=.016; m.offset=1
    p=cushion('guanciale',(.42,.66,.10),'sheet',3.0,40,.03,lm=60,col=0); move(p,(x1-.32,(y0+y1)/2,.535),(0,-9,4))
    # scrivania
    box('scrivania',(3.84,1.98,.715),(4.46,3.06,.742),'oak_light',bevel=.003,lm=45,grain=1)
    for x in (3.88,4.42):
        for y in (2.03,3.01): box('scrivania',(x-.016,y-.016,0),(x+.016,y+.016,.715),'black_metal',bevel=.003)
    box('scrivania',(3.875,2.03,.66),(3.885,3.01,.70),'black_metal',bevel=.002,col=0)
    model('desk_lamp_arm_01',(4.22,2.86,.83),(0,0,150),.85,tris=8000,col=0); model('boombox',(4.30,2.40,.742),(0,0,90),.62,tris=6000,col=0); model('stationery_supplies',(4.02,2.62,.80),(0,0,70),1,tris=3500,col=0); bookstack((4.05,2.15,.742),[(6,.17,.24,.028),(4,.18,.25,.032),(14,.15,.22,.02)],85,9)
    model('wooden_stool_01',(3.42,2.46,0),(0,0,10),1.05,tris=5000)
    # libreria con libri e giochi
    model('wooden_display_shelves_01',(.20,1.02,0),(0,0,0),tl=1.8); 
    for z,s,l in ((.425,11,.30),(.80,12,.28),(1.17,13,.31)): bookrow((.23,.545,z),l,90,s)
    for z,s,l,y in ((.80,14,.29,.895),(.425,15,.25,1.24)): bookrow((.23,y,z),l,90,s)
    model('rubber_duck_toy',(.24,1.38,.80),(0,0,70),.55,col=0); model('baseball_01',(.24,.98,.462),(0,0,0),1,tris=3000,col=0)
    model('Ukulele_01',(4.33,.30,0),(-11,0,-52),1.05,tris=5000); model('chess_set',(3.35,.42,0),(0,0,14),.72,tris=26000); model('gamepad',(1.75,.62,0),(0,0,200),.9,tris=6000,col=0)
    radiator((2.1,0,0),0,1.0); castello()
    # tappeto tondo
    cyl('tappeto2',(2.15,1.98,0),.82,.006,'rug_base',seg=72,bevel=.002,lm=90,col=0,rug=4)
    # luci appese sopra il letto
    P=spline([(2.0,4.185,2.05),(2.6,4.17,1.86),(3.2,4.185,2.0),(3.8,4.17,1.84),(4.45,4.185,2.06)],10); tube('lucine',P,.0018,'plastic_black',5,col=0); [lathe('lucina',[(0,-.03),(.011,-.024),(.014,-.012),(.008,0),(0,.002)],'lamp_soft',10,tuple(q-Vector((0,0,.004))),col=0,lamp=0) for q in P[2::3]]
    for x,y,a in ((.0,2.5,90),(1.6,4.2,0)): socket((x,y,.30),a)
    lamp((2.2,2.1),2.75)
def castello():
    """costruzioni di legno fisse che stringono la curva"""
    B=lambda x,y,z,a,b,c,m,r=0:move(box('blocco',(-a/2,-b/2,0),(a/2,b/2,c),m,bevel=.0025,seg=2),(x,y,z),(0,0,r)); m=['wood_red','wood_blue','wood_yellow','wood_green','wood_plain']; o=[]
    for i,(x,y,z,a,b,c,k,r) in enumerate([(0,0,0,.05,.05,.10,1,0),(.12,0,0,.05,.05,.10,0,0),(.06,0,.10,.19,.05,.05,4,0),(.0,.09,0,.05,.05,.15,2,4),(.14,.10,0,.05,.05,.15,3,-3),(.07,.095,.15,.20,.05,.03,0,1),(.06,0,.15,.05,.05,.05,2,20),(.07,.095,.18,.05,.05,.10,1,8),(.22,.03,0,.10,.05,.05,4,30),(-.09,.05,0,.05,.10,.05,3,-12)]): o.append(B(x,y,z,a,b,c,m[k],r))
    for (x,y,h) in ((0,.09,.15),(.07,.095,.28)): o.append(lathe('blocco',[(.026,0),(0,.05)],'wood_red',4,(x,y,h),col=0))
    group(o,(1.72,2.66,.0),(0,0,-28))
