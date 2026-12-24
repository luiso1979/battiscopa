"""Piccola officina: pezzi costruiti a mano, importazione dei modelli scansionati, materiali."""
from radice import RADICE
import bpy, bmesh, math, os, random, numpy as np
from mathutils import Vector, Matrix, Euler
SRC=os.environ.get('SRC_DIR',RADICE+'assets_src')
R=random.Random(7)
# ---------------------------------------------------------------- materiali
# tex: cartella; size: metri per ripetizione; tint: colore moltiplicato; grain: 'v' o 'u' = verso della venatura nella foto
def T(tex,size,tint=(1,1,1),rough=1.0,nor=1.0,metal=0.0,grain='v',**k): return dict(tex=tex,size=size,tint=tint,rough=rough,nor=nor,metal=metal,grain=grain,**k)
def T_(to,tex,size,**k): k.pop('tint',None); return T(tex,size,to=to,**k)
def C(c,rough=.5,metal=0.0,**k): return dict(tex=None,size=1,tint=c,rough=rough,nor=1,metal=metal,grain='v',**k)
MATS={
 'floor_parquet':T('oak_veneer_01',1.83,special=1), 'floor_tile':T('terrazzo_tiles',2.0,special=2), 'floor_balcony':T('patterned_terracotta_tiling',2.15),
 'wall_white':T_((.78,.765,.735),'beige_wall_001',1.5,tint=(1.42,1.52,1.68),nor=.8,rough=1), 'wall_sage':T_((.36,.42,.355),'beige_wall_001',1.5,tint=(.78,.98,.92),nor=.8), 'wall_blue':T_((.40,.52,.62),'beige_wall_001',1.5,tint=(.62,.90,1.24),nor=.8),
 'wall_ochre':T_((.70,.52,.27),'beige_wall_001',1.5,tint=(1.30,.98,.55),nor=.8),'ceiling':C((.86,.85,.83),.95), 'facade':T_((.62,.52,.38),'beige_wall_001',1.5,tint=(1.5,1.3,1.0)),
 'trim':C((.80,.79,.76),.38), 'tiles_wall':T_((.70,.69,.65),'long_white_tiles',.9), 'door_wood':C((.78,.77,.74),.4),
 'oak':T('oak_veneer_01',1.83,grain='v'), 'oak_light':T_((.56,.43,.29),'oak_veneer_01',1.83,tint=(1.25,1.28,1.32),grain='v'), 'walnut':T_((.155,.088,.052),'natural_walnut_veneer',1.0,tint=(.62,.45,.34),grain='u'),
 'ply':T_((.52,.37,.225),'plywood',.5,tint=(1.55,1.45,1.35),grain='u'), 'ash':T_((.60,.49,.37),'ash_veneer',1.0,tint=(1.25,1.2,1.12),grain='u'),
 'sofa':T_((.50,.475,.43),'poly_wool_herringbone',.27,tint=(1.42,1.36,1.24),nor=1.2), 'sofa_dark':T_((.10,.10,.11),'poly_wool_herringbone',.27,tint=(.55,.55,.58)),
 'curtain':T_((.80,.785,.74),'rough_linen',.27,tint=(1.62,1.24,.95),trans=.55), 'duvet':T_((.13,.24,.36),'cotton_jersey',.26,tint=(.36,.60,.95)), 'sheet':T_((.74,.73,.70),'cotton_jersey',.26,tint=(1.18,1.36,1.42)),
 'pillow_mustard':T_((.62,.38,.06),'waffle_pique_cotton',.28,tint=(.95,.9,.9)), 'pouf':T_((.60,.52,.42),'curly_teddy_natural',.33,tint=(.95,.93,.9)), 'rug_base':T_((.42,.37,.30),'hessian_230',.27,tint=(.9,.85,.8)),
 'steel':C((.62,.61,.59),.28,1), 'chrome':C((.75,.75,.76),.09,1), 'brass':C((.80,.58,.28),.25,1), 'black_metal':C((.025,.025,.027),.42,0), 'alu':C((.80,.80,.81),.35,1),
 'plastic_white':C((.78,.78,.77),.35), 'plastic_black':C((.018,.018,.02),.35), 'plastic_grey':C((.18,.18,.19),.42), 'plastic_red':C((.55,.035,.03),.3), 'plastic_yellow':C((.75,.45,.03),.3), 'plastic_blue':C((.03,.14,.48),.3), 'plastic_orange':C((.80,.20,.02),.34), 'plastic_green':C((.05,.32,.10),.3),
 'soil':C((.035,.024,.016),.95), 'rubber':C((.022,.022,.022),.75), 'kitchen':C((.33,.40,.36),.32), 'kitchen_white':C((.80,.79,.76),.28), 'counter':T_((.60,.575,.53),'marble_01',1.5,tint=(1.15,1.25,1.5),rough=.35,nor=.3), 'plinth':C((.10,.10,.10),.45),
 'screen':C((.008,.008,.010),.06), 'glass_dark':C((.012,.012,.014),.05), 'ceramic':C((.82,.81,.78),.12), 'milk':C((.90,.89,.86),.06), 'paper':C((.82,.79,.72),.85), 'pages':C((.78,.72,.60),.9),
 'cardboard':dict(tex='acg:Cardboard004',size=.5,tint=(1,1,1),rough=1,nor=1,metal=0,grain='v'), 'tape_blue':C((.035,.22,.50),.6), 'tape_yellow':C((.80,.52,.05),.6), 'tape_white':C((.80,.79,.75),.6), 'tape_red':C((.62,.05,.04),.6), 'tape_black':C((.03,.03,.03),.6),
 'books':dict(tex='books',size=1,tint=(1,1,1),rough=1,nor=1,metal=0,grain='v'), 'radiator':C((.82,.81,.79),.3), 'glass':dict(tex=None,size=1,tint=(1,1,1),rough=.02,nor=1,metal=0,grain='v',glass=1),
 'lamp_warm':C((1,1,1),.5,emit=(9.0,6.2,3.6)), 'lamp_soft':C((1,1,1),.5,emit=(5.5,4.1,2.7)), 'led_green':C((1,1,1),.5,emit=(.2,3.0,.6)), 'led_blue':C((1,1,1),.5,emit=(.3,1.2,4.0)), 'led_red':C((1,1,1),.5,emit=(4.0,.15,.1)),
 'wood_red':T('ash_veneer',.6,tint=(.80,.10,.07),rough=.8,grain='u'),'wood_blue':T('ash_veneer',.6,tint=(.08,.30,.72),rough=.8,grain='u'),'wood_yellow':T('ash_veneer',.6,tint=(1.35,.92,.14),rough=.8,grain='u'),'wood_green':T('ash_veneer',.6,tint=(.16,.52,.20),rough=.8,grain='u'),'wood_plain':T('ash_veneer',.6,tint=(1.3,1.22,1.12),rough=.9,grain='u'),
 'leather_tan':dict(tex='acg:Leather037',size=.4,tint=(1,1,1),rough=1,nor=1,metal=0,grain='v'),
}
_cache={}
def _mean(p,_m={}):
    if p not in _m:
        from PIL import Image
        a=np.asarray(Image.open(p).convert('RGB').resize((64,64),Image.BOX),'f8')/255; _m[p]=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4).mean((0,1))
    return _m[p]
def texdir(name):
    if name=='books': return None
    if name.startswith('acg:'):
        n=name[4:]; b=f'{SRC}/acg/{n}/{n}_1K-JPG_'; return dict(diff=b+'Color.jpg',nor=b+'NormalGL.jpg',rough=b+'Roughness.jpg')
    b=f'{SRC}/tex/{name}/'; return dict(diff=b+'diff.jpg',nor=b+'nor.jpg',rough=b+'rough.jpg')
def _tinte():
    """to = colore medio voluto: la tinta e il rapporto con la media della foto"""
    for d in MATS.values():
        if 'to' in d: d['tint']=tuple(float(a/b) for a,b in zip(d['to'],_mean(texdir(d['tex'])['diff'])))
_tinte()
def nuovi(**k): MATS.update(k); _tinte()
def material(name):
    """nodi Cycles per le prove; il gioco legge la stessa tabella"""
    if name in _cache: return _cache[name]
    d=MATS[name]; m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; _cache[name]=m
    if d.get('emit'):
        b.inputs['Emission Color'].default_value=(*[c/max(d['emit']) for c in d['emit']],1); b.inputs['Emission Strength'].default_value=max(d['emit'])
    if d.get('glass'): b.inputs['Alpha'].default_value=.08; b.inputs['Roughness'].default_value=.0; return m
    b.inputs['Metallic'].default_value=d['metal']; b.inputs['Roughness'].default_value=min(d['rough'],1) if not d['tex'] else .5
    if name=='books':
        im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(f'{SRC}/../build/books.jpg',check_existing=True); nt.links.new(im.outputs[0],b.inputs['Base Color']); return m
    if d['tex']:
        p=texdir(d['tex']); uv=nt.nodes.new('ShaderNodeUVMap')
        im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(p['diff'],check_existing=True); nt.links.new(uv.outputs[0],im.inputs[0])
        mx=nt.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.clamp_result=False; mx.inputs[0].default_value=1; nt.links.new(im.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(*d['tint'],1); nt.links.new(mx.outputs[2],b.inputs['Base Color'])
        ro=nt.nodes.new('ShaderNodeTexImage'); ro.image=bpy.data.images.load(p['rough'],check_existing=True); ro.image.colorspace_settings.name='Non-Color'; nt.links.new(uv.outputs[0],ro.inputs[0]); nt.links.new(ro.outputs[0],b.inputs['Roughness'])
        no=nt.nodes.new('ShaderNodeTexImage'); no.image=bpy.data.images.load(p['nor'],check_existing=True); no.image.colorspace_settings.name='Non-Color'; nt.links.new(uv.outputs[0],no.inputs[0])
        nm=nt.nodes.new('ShaderNodeNormalMap'); nm.inputs[0].default_value=d['nor']; nt.links.new(no.outputs[0],nm.inputs[1]); nt.links.new(nm.outputs[0],b.inputs['Normal'])
    else: b.inputs['Base Color'].default_value=(*d['tint'],1)
    if d.get('trans'): b.inputs['Transmission Weight'].default_value=0
    return m
# ---------------------------------------------------------------- oggetti
def _finish(name,bm,mat,lm=0,col=1,uvscale=None,uv=True,smooth=False,grain=2,**k):
    me=bpy.data.meshes.new(name)
    if uv: _boxuv(bm,mat,grain)
    bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); me.materials.append(material(mat))
    if smooth: me.shade_smooth()
    o['lm']=float(lm); o['col']=int(col)
    for a,b in k.items(): o[a]=b
    return o
def _boxuv(bm,mat,grain=2):
    """proiezione a scatola in metri; grain = asse locale (0,1,2) lungo cui corre la venatura"""
    d=MATS[mat]; s=1/d['size']; uvl=bm.loops.layers.uv.verify(); ou,ov=R.random(),R.random()
    if mat.startswith(('wall','floor','tiles','ceiling')): ou=ov=0
    for f in bm.faces:
        n=f.normal; a=max(range(3),key=lambda i:abs(n[i])); ax=[i for i in range(3) if i!=a]
        # v segue la venatura
        if grain in ax: v=grain; u=[i for i in ax if i!=grain][0]
        else: u,v=ax
        if d['grain']=='u': u,v=v,u
        for l in f.loops: c=l.vert.co; l[uvl].uv=(c[u]*s+ou,c[v]*s+ov)
def box(name,a,b,mat,bevel=.002,seg=2,**k):
    bm=bmesh.new(); a=Vector(a); b=Vector(b); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=Vector([(a[i]+b[i])/2+v.co[i]*(b[i]-a[i]) for i in range(3)])
    if bevel>0: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(bevel,.45*min(abs(b[i]-a[i]) for i in range(3))),segments=seg,affect='EDGES',profile=.5)
    if 'grain' not in k:
        k['grain']=max(range(3),key=lambda i:abs(b[i]-a[i]))
    o=_finish(name,bm,mat,smooth=bevel>0,**k)
    if bevel>0: _wn(o)
    return o
def _wn(o,ang=40):
    m=o.modifiers.new('wn','WEIGHTED_NORMAL'); m.keep_sharp=False; m.weight=100
def cyl(name,p,r,h,mat,seg=24,axis=2,bevel=.0015,r2=None,**k):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=h)
    if bevel>0: bmesh.ops.bevel(bm,geom=[e for e in bm.edges if abs(e.verts[0].co.z-e.verts[1].co.z)<1e-6],offset=bevel,segments=2,affect='EDGES')
    M=Matrix.Translation(Vector((0,0,h/2)))
    if axis==0: M=Matrix.Rotation(math.pi/2,4,'Y')@M
    if axis==1: M=Matrix.Rotation(-math.pi/2,4,'X')@M
    bm.transform(Matrix.Translation(Vector(p))@M); o=_finish(name,bm,mat,smooth=True,**k); o.data.set_sharp_from_angle(angle=math.radians(50)); return o
def lathe(name,prof,mat,seg=32,at=(0,0,0),**k):
    bm=bmesh.new(); rings=[]
    for r,z in prof: rings.append([bm.verts.new((r*math.cos(2*math.pi*i/seg),r*math.sin(2*math.pi*i/seg),z)) for i in range(seg)] if r>1e-6 else [bm.verts.new((0,0,z))])
    for A,B in zip(rings,rings[1:]):
        for i in range(seg):
            j=(i+1)%seg
            if len(A)==1 and len(B)==1: continue
            if len(A)==1: bm.faces.new((A[0],B[j],B[i]) if 0 else (A[0],B[i],B[j]))
            elif len(B)==1: bm.faces.new((A[i],A[j],B[0]))
            else: bm.faces.new((A[i],A[j],B[j],B[i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bm.transform(Matrix.Translation(Vector(at)))
    o=_finish(name,bm,mat,smooth=True,**k); o.data.set_sharp_from_angle(angle=math.radians(40)); return o
def tube(name,pts,r,mat,seg=8,closed=False,**k):
    """tubo lungo una linea; pts in metri"""
    P=[Vector(p) for p in pts]; n=len(P); bm=bmesh.new(); rings=[]; prev=None
    for i in range(n):
        a=P[i-1] if (i>0 or closed) else P[i]; b=P[(i+1)%n] if (i<n-1 or closed) else P[i]; t=(b-a).normalized()
        if prev is None: x=t.orthogonal().normalized()
        else: x=(prev-t*prev.dot(t)).normalized()
        prev=x; y=t.cross(x); rr=r(i/(n-1)) if callable(r) else r
        rings.append([bm.verts.new(P[i]+x*rr*math.cos(2*math.pi*j/seg)+y*rr*math.sin(2*math.pi*j/seg)) for j in range(seg)])
    for i in range(n if closed else n-1):
        A,B=rings[i],rings[(i+1)%n]
        for j in range(seg): bm.faces.new((A[j],A[(j+1)%seg],B[(j+1)%seg],B[j]))
    if not closed: bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    return _finish(name,bm,mat,smooth=True,**k)
def spline(pts,n=8):
    """Catmull-Rom"""
    P=[Vector(p) for p in pts]; P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; out=[]
    for i in range(1,len(P)-2):
        for j in range(n):
            t=j/n; a,b,c,d=P[i-1],P[i],P[i+1],P[i+2]; out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return out+[P[-2]]
def plane_grid(name,axis,c,ua,ub,holes,mat,flip=False,extra_u=(),extra_v=(),matfn=None,mats=None,**k):
    """parete, pavimento o soffitto in un solo pezzo con aperture. axis = asse normale; ua, ub = intervalli sugli altri due assi"""
    us=sorted({ua[0],ua[1],*[h[0] for h in holes],*[h[1] for h in holes],*extra_u}); vs=sorted({ub[0],ub[1],*[h[2] for h in holes],*[h[3] for h in holes],*extra_v})
    us=[u for u in us if ua[0]-1e-6<=u<=ua[1]+1e-6]; vs=[v for v in vs if ub[0]-1e-6<=v<=ub[1]+1e-6]
    ax=[i for i in range(3) if i!=axis]; bm=bmesh.new(); V={}
    def vert(i,j):
        if (i,j) not in V:
            co=[0,0,0]; co[axis]=c; co[ax[0]]=us[i]; co[ax[1]]=vs[j]; V[i,j]=bm.verts.new(co)
        return V[i,j]
    want=Vector([0,0,0]); want[axis]=-1 if flip else 1; idx=[]
    for i in range(len(us)-1):
        for j in range(len(vs)-1):
            u,v=(us[i]+us[i+1])/2,(vs[j]+vs[j+1])/2
            if any(h[0]<u<h[1] and h[2]<v<h[3] for h in holes): continue
            f=bm.faces.new((vert(i,j),vert(i+1,j),vert(i+1,j+1),vert(i,j+1))); f.normal_update()
            if f.normal.dot(want)<0: f.normal_flip()
            if matfn: f.material_index=mats.index(matfn(u,v))
    o=_finish(name,bm,mats[0] if mats else mat,uv=True,**k)
    if mats:
        for m in mats[1:]: o.data.materials.append(material(m))
    return o
def quad(name,p,mat,flip=False,**k):
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new(q) for q in p]); f.normal_update()
    if flip: f.normal_flip()
    return _finish(name,bm,mat,**k)
def move(o,loc=(0,0,0),rot=(0,0,0),scale=1):
    s=scale if isinstance(scale,(tuple,list)) else (scale,)*3
    o.matrix_world=Matrix.Translation(Vector(loc))@Euler([math.radians(a) for a in rot]).to_matrix().to_4x4()@Matrix.Diagonal((*s,1))@o.matrix_world; return o
def group(objs,loc,rot=(0,0,0),scale=1):
    for o in objs: move(o,loc,rot,scale)
    return objs
# ---------------------------------------------------------------- modelli scansionati
_models={}
def load(i):
    if i in _models: return _models[i]
    before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{SRC}/models/{i}/{i}.gltf',loglevel=50); new=[o for o in bpy.data.objects if o not in before]; out={}
    for o in new:
        if o.type!='MESH' or o.name.startswith('Icosphere'): continue
        M=o.matrix_world.copy(); me=o.data; me.transform(M); out[o.name.split('.')[0]]=me
        for s in me.materials:
            if s and not s.name.startswith('ph:'): s.name=f'ph:{i}:{s.name.split(".")[0]}'
    for o in new: bpy.data.objects.remove(o)
    _models[i]=out; return out
def model(i,loc,rot=(0,0,0),scale=1,only=None,skip=None,tris=None,drop=False,**k):
    """copia di un modello; tris = triangoli massimi in tutto; drop = appoggia a terra il punto piu basso"""
    src=load(i); parts=[(n,m) for n,m in src.items() if (only is None or any(q in n for q in only)) and not (skip and any(q in n for q in skip))]; tot=0; outs=[]
    for n,m in parts: m.calc_loop_triangles(); tot+=len(m.loop_triangles)
    for n,m in parts:
        o=bpy.data.objects.new(n,m); bpy.context.collection.objects.link(o)
        if tris and tot>tris:
            key=(n,tris)
            if key not in _cache:
                q=o.modifiers.new('d','DECIMATE'); q.ratio=tris/tot; q.use_collapse_triangulate=True; dg=bpy.context.evaluated_depsgraph_get(); dg.update(); _cache[key]=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear()
            o.data=_cache[key]
        o['lm']=0.0; o['col']=1; o['ph']=1
        for a,b in k.items(): o[a]=b
        outs.append(o)
    group(outs,(0,0,0),rot,scale); lo=0
    if drop: lo=min((o.matrix_world@v.co).z for o in outs for v in o.data.vertices)
    group(outs,(loc[0],loc[1],loc[2]-lo)); return outs
