"""stoffa: capi ricavati dalla calzamaglia di MakeHuman, gonfiati e lasciati cadere con la stoffa simulata di Blender"""
import bpy, bmesh, math, os, hashlib, numpy as np
from radice import RADICE
import corpo
def ogg(n,P,F,mat=None):
    m=bpy.data.meshes.new(n); m.from_pydata(np.asarray(P).tolist(),[],[list(map(int,f)) for f in F]); m.update(); o=bpy.data.objects.new(n,m); bpy.context.scene.collection.objects.link(o)
    if mat: m.materials.append(mat)
    m.shade_smooth(); return o
def suddividi(P,F,k,semplice=False):
    """Catmull-Clark (o semplice), tenendo solo i vertici usati"""
    F=np.asarray(F); u,inv=np.unique(F,return_inverse=True); P=np.asarray(P)[u]; F=inv.reshape(F.shape)
    if not k: return P,F,u
    o=ogg('_s',P,F); s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=k; s.subdivision_type='SIMPLE' if semplice else 'CATMULL_CLARK'; s.boundary_smooth='PRESERVE_CORNERS'; dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg).to_mesh(); Q=np.zeros(len(e.vertices)*3); e.vertices.foreach_get('co',Q); G=np.array([list(p.vertices) for p in e.polygons]); bpy.data.objects.remove(o,do_unlink=True); return Q.reshape(-1,3),G,u
def normali(P,F):
    F=np.asarray(F); a,b,c,d=(P[F[:,i]] for i in range(4)) if F.shape[1]==4 else (*(P[F[:,i]] for i in range(3)),P[F[:,2]]); n=np.cross(c-a,d-b) if F.shape[1]==4 else np.cross(b-a,c-a); N=np.zeros_like(P); [np.add.at(N,F[:,i],n) for i in range(F.shape[1])]; return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
def vicini(F,n):
    F=np.asarray(F); E=np.concatenate([np.stack([F[:,i],F[:,(i+1)%F.shape[1]]],1) for i in range(F.shape[1])]); E=np.unique(np.sort(E,1),axis=0); return E
def liscia(V,E,n,k=.5,fissi=None):
    """media con i vicini, n volte; V puo essere un campo qualsiasi per vertice"""
    V=np.array(V,float); d=np.zeros(len(V)); np.add.at(d,E[:,0],1); np.add.at(d,E[:,1],1); d=np.maximum(d,1)
    for _ in range(n):
        S=np.zeros_like(V); np.add.at(S,E[:,0],V[E[:,1]]); np.add.at(S,E[:,1],V[E[:,0]]); q=V+(S/(d[:,None] if V.ndim>1 else d)-V)*k
        if fissi is not None: q[fissi]=V[fissi]
        V=q
    return V
def bordi(F):
    F=np.asarray(F); E=np.concatenate([np.stack([F[:,i],F[:,(i+1)%F.shape[1]]],1) for i in range(F.shape[1])]); S=np.sort(E,1); u,c=np.unique(S,axis=0,return_counts=True); return np.unique(u[c==1])
def cadi(P,F,fissi,urti,passi=50,massa=.3,rigido=15,piega=.5,cresci=0.0,gonfia=0.0,spesso=.003,qualita=7,auto=True,aria=1.0,forza_fissi=1.0,attrito=5,spinta=None):
    """lascia cadere la stoffa. fissi: indici (o pesi per vertice) tenuti fermi; urti: [(P,F)] corpi solidi; cresci: quanta stoffa in piu (fa le pieghe). Il risultato resta in build/stoffe/cuciti: rifare una scarpa non ricuce i vestiti"""
    h=hashlib.md5(repr((passi,massa,rigido,piega,cresci,gonfia,spesso,qualita,auto,aria,forza_fissi,attrito,bpy.app.version)).encode())
    for q in (P,fissi,*[x for u in urti for x in u[:1]]): h.update(np.round(np.asarray(q,float),6).tobytes())
    ck=RADICE+f'build/stoffe/cuciti/{h.hexdigest()[:16]}.npy'
    if os.path.exists(ck): return np.load(ck)
    sc=bpy.context.scene; sc.frame_start=1; sc.frame_end=passi; ob=[]
    for i,(p,f) in enumerate(urti): c=ogg(f'_u{i}',p,f); m=c.modifiers.new('c','COLLISION'); c.collision.thickness_outer=spesso; c.collision.thickness_inner=.02; c.collision.cloth_friction=attrito; c.collision.damping=.6; ob.append(c)
    o=ogg('_t',P,F); g=o.vertex_groups.new(name='f'); w=np.asarray(fissi); 
    if w.dtype==bool: w=np.flatnonzero(w)
    if w.dtype.kind=='i': g.add([int(i) for i in w],1.0,'REPLACE')
    else: [g.add([int(i)],float(v),'REPLACE') for i,v in enumerate(w) if v>.001]
    m=o.modifiers.new('t','CLOTH'); s=m.settings; s.quality=qualita; s.mass=massa; s.tension_stiffness=s.compression_stiffness=s.shear_stiffness=rigido; s.bending_model='ANGULAR'; s.bending_stiffness=piega; s.tension_damping=s.compression_damping=s.shear_damping=8; s.bending_damping=.5; s.air_damping=aria; s.vertex_group_mass='f'; s.pin_stiffness=forza_fissi; s.shrink_min=-cresci
    if gonfia: s.use_pressure=True; s.uniform_pressure_force=gonfia
    k=m.collision_settings; k.use_collision=True; k.collision_quality=3; k.distance_min=spesso; k.use_self_collision=auto; k.self_distance_min=spesso*.8; k.self_friction=5; m.point_cache.frame_start=1; m.point_cache.frame_end=passi
    for f in range(1,passi+1): sc.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get(); e=o.evaluated_get(dg).to_mesh(); Q=np.zeros(len(e.vertices)*3); e.vertices.foreach_get('co',Q); Q=Q.reshape(-1,3).copy(); [bpy.data.objects.remove(x,do_unlink=True) for x in ob+[o]]; sc.frame_set(1); os.makedirs(os.path.dirname(ck),exist_ok=True); np.save(ck,Q); return Q
