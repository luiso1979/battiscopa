"""prove con Cycles: python preview.py uscita.png larghezza campioni cam1 cam2 ... ; cam = x,y,z,tx,ty,tz,fov"""
from radice import RADICE
import bpy, sys, math, os
from mathutils import Vector
out,w,spp=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); cams=[tuple(map(float,c.split(','))) for c in sys.argv[4:]]
bpy.ops.wm.open_mainfile(filepath=RADICE+'build/house.blend'); sc=bpy.context.scene
sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=spp; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=7; c.diffuse_bounces=5; c.glossy_bounces=3; c.sample_clamp_indirect=6; c.use_adaptive_sampling=True; c.adaptive_threshold=.05
sc.render.resolution_x=w; sc.render.resolution_y=int(w*9/16); sc.render.threads_mode='AUTO'; sc.view_settings.view_transform='AgX'; sc.view_settings.exposure=float(os.environ.get('EXP','1.2'))
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; nt=wd.node_tree; e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(RADICE+'assets_src/hdri/palermo_square_2k.hdr'); nt.links.new(e.outputs[0],nt.nodes['Background'].inputs[0]); nt.nodes['Background'].inputs[1].default_value=1.0
s=bpy.data.lights.new('sole','SUN'); s.energy=9; s.angle=.0093; s.color=(1,.86,.68); so=bpy.data.objects.new('sole',s); sc.collection.objects.link(so); d=Vector((-.42,-.80,.42)); so.rotation_euler=d.to_track_quat('Z','Y').to_euler()
import arch
for a,b,z0,z1 in (arch.FW1,arch.FW2,arch.KW):
    l=bpy.data.lights.new('p','AREA'); l.shape='RECTANGLE'; l.size=b-a; l.size_y=z1-z0; l.cycles.is_portal=True; o=bpy.data.objects.new('p',l); o.location=((a+b)/2,-.40,(z0+z1)/2); o.rotation_euler=(math.radians(90),0,0); sc.collection.objects.link(o)
for m in bpy.data.materials:
    if m.name=='curtain' and m.use_nodes:
        nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeBsdfTranslucent'); mx=nt.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.5; nt.links.new(b.outputs[0],mx.inputs[1]); nt.links.new(t.outputs[0],mx.inputs[2]); t.inputs[0].default_value=(.85,.80,.72,1); nt.links.new(mx.outputs[0],nt.nodes['Material Output'].inputs[0])
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; cam.clip_start=.005
for i,k in enumerate(cams):
    co.location=k[:3]; co.rotation_euler=(Vector(k[3:6])-Vector(k[:3])).to_track_quat('-Z','Y').to_euler(); cam.angle=math.radians(k[6] if len(k)>6 else 65); sc.render.filepath=out.replace('.png',f'_{i}.png'); bpy.ops.render.render(write_still=True)
