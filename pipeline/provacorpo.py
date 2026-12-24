import sys; from radice import RADICE
import bpy, math, numpy as np; bpy.ops.wm.read_factory_settings(use_empty=True)
import corpo; from mathutils import Vector
def mesh(n,P,F,col,liscia=True,sub=0):
    m=bpy.data.meshes.new(n); m.from_pydata(P.tolist(),[],F.tolist()); m.update(); o=bpy.data.objects.new(n,m); bpy.context.scene.collection.objects.link(o); mt=bpy.data.materials.new(n); mt.use_nodes=True; mt.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*col,1); mt.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.6; m.materials.append(mt); m.shade_smooth()
    if sub: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=sub
    return o
def scena(out,cam,verso,W=700,H=1000,lens=50,spp=24):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=spp; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=4; sc.render.resolution_x=W; sc.render.resolution_y=H; sc.view_settings.view_transform='AgX'
    wd=bpy.data.worlds.get('w') or bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; nt=wd.node_tree
    if not any(n.type=='TEX_ENVIRONMENT' for n in nt.nodes): e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(RADICE+'assets_src/hdri/palermo_square_2k.hdr'); nt.links.new(e.outputs[0],nt.nodes['Background'].inputs[0]); nt.nodes['Background'].inputs[1].default_value=.6
    if 'c' not in bpy.data.objects: ca=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',ca); sc.collection.objects.link(co)
    co=bpy.data.objects['c']; sc.camera=co; co.data.lens=lens; co.data.clip_start=.01; co.location=cam; co.rotation_euler=(Vector(verso)-Vector(cam)).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=out; bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    V=corpo.forma('female',.88,.4,.62,.25); B=corpo.ossa(V); R=corpo.telecomando_in_mano(B); O,mat=corpo.posa(V,B,R); F,G=corpo.base()[1],corpo.base()[3]; P=corpo.mondo(O); b=F[G=='body']; P-=[0,0,P[np.unique(b)][:,2].min()]; print(P[np.unique(b)].min(0),P[np.unique(b)].max(0))
    mesh('corpo',P,b,(.75,.5,.4),sub=1); mesh('pav',np.array([[-3,-3,0],[3,-3,0],[3,3,0],[-3,3,0.]]),np.array([[0,1,2,3]]),(.4,.3,.2))
    scena('/tmp/f/co1.png',(1.3,2.6,1.2),(0,0,.75)); scena('/tmp/f/co2.png',(.35,1.0,1.35),(0,.25,.92),W=900,H=1000,lens=50)
