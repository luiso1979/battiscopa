"""la pianta di ogni casa vista dall'alto, senza soffitto, per scegliere dove mettersi col telecomando.
python piante.py <casa> [punti per metro=90] [campioni=48]  ->  game/assets/mappe/<casa>_pianta_<n>.jpg  (n: piano, dal basso)"""
from radice import RADICE
from caso import scelto
import bpy, sys, math, os, json
import numpy as np
from mathutils import Vector
C=scelto(); PM=int(sys.argv[2]) if len(sys.argv)>2 else 90; SPP=int(sys.argv[3]) if len(sys.argv)>3 else 48
# piano: quota a cui si taglia, quota sotto la quale non si disegna piu nulla
PIANI=dict(casa=[(2.1,-1)],loft=[(3.2,-1)],cantiere=[(2.1,-1)],villetta=[(2.55,-1),(4.75,-1)],casale=[(2.0,-2)],baita=[(2.0,-1)],villa=[(-.42,-3),(2.0,-1.0)])
ALTI=dict(loft=2.6) # cio che sta appeso piu su di cosi non si disegna: lampade, travi
bpy.ops.wm.open_mainfile(filepath=C.B+'house.blend'); sc=bpy.context.scene; dim=C.DIM if C.ID!='casa' else (0,0,12,9)
geo=[]
for o in list(sc.objects):
    if o.type!='MESH': 
        if o.type in('LIGHT','CAMERA'): bpy.data.objects.remove(o)
        continue
    m=o.data; n=len(m.vertices)
    if not n: continue
    co=np.empty(n*3,'f4'); m.vertices.foreach_get('co',co); M=np.array(o.matrix_world,'f4'); z=co.reshape(-1,3)@M[2,:3]+M[2,3]; geo.append((o,float(z.min()),float(z.max())))
sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=SPP; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=5; c.diffuse_bounces=3; c.glossy_bounces=2; c.transparent_max_bounces=12; c.sample_clamp_indirect=4; c.use_adaptive_sampling=True; c.adaptive_threshold=.04
sc.render.resolution_x=int(round(dim[2]*PM)); sc.render.resolution_y=int(round(dim[3]*PM)); sc.render.resolution_percentage=100; sc.render.film_transparent=False; sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'; sc.view_settings.exposure=float(os.environ.get('EXP','.35')); sc.render.image_settings.file_format='PNG'
wd=bpy.data.worlds.new('alto'); sc.world=wd; wd.use_nodes=True; b=wd.node_tree.nodes['Background']; b.inputs[0].default_value=(.86,.93,1,1); b.inputs[1].default_value=.75
s=bpy.data.lights.new('sole','SUN'); s.energy=1.7; s.angle=.35; s.color=(1,.95,.86); so=bpy.data.objects.new('sole',s); sc.collection.objects.link(so); so.rotation_euler=Vector((-.45,.55,1)).to_track_quat('Z','Y').to_euler()
cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=max(dim[2],dim[3]); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; co.rotation_euler=(0,0,0)
for i,(zt,zb) in enumerate(PIANI[C.ID]):
    for o,a,b_ in geo: o.hide_render=bool(a>min(zt-.02,ALTI.get(C.ID,1.5)+(zt-2.1 if i else 0)) or b_<zb)
    co.location=(dim[0]+dim[2]/2,dim[1]+dim[3]/2,zt+3); cam.clip_start=3.0; cam.clip_end=3+zt-zb+3
    p=C.B+f'pianta_{i}.png'; sc.render.filepath=p; bpy.ops.render.render(write_still=True); print(p,sc.render.resolution_x,sc.render.resolution_y,flush=True)
