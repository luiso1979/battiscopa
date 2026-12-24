"""guarda una macchinina con Cycles: python provauto.py uscita.png nome [gomma=serie] [viste 3/4,dietro,alto] [larghezza] [campioni]"""
from radice import RADICE
import bpy, sys, math, os
bpy.ops.wm.read_factory_settings(use_empty=True)
import kit; from kit import *; import macchine, ruote, vernici
from mathutils import Vector
out,nome=sys.argv[1],sys.argv[2]; gomma=sys.argv[3] if len(sys.argv)>3 else 'serie'; viste=(sys.argv[4] if len(sys.argv)>4 else '34,dietro').split(','); W=int(sys.argv[5]) if len(sys.argv)>5 else 720; SPP=int(sys.argv[6]) if len(sys.argv)>6 else 40
f,r=macchine.AUTO[nome]; S=f(); macchine.ruote_prova(nome,gomma,r); vernici.cicli(nome)
sc=bpy.context.scene; sc.render.engine='CYCLES'; c=sc.cycles; c.device='CPU'; c.samples=SPP; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6
sc.render.resolution_x=W; sc.render.resolution_y=int(W*.62); sc.view_settings.view_transform='AgX'; sc.view_settings.exposure=.3
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; nt=wd.node_tree; e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(RADICE+'assets_src/hdri/palermo_square_2k.hdr'); nt.links.new(e.outputs[0],nt.nodes['Background'].inputs[0]); nt.nodes['Background'].inputs[1].default_value=.7
MATS['piano']=T_((.30,.20,.12),'oak_veneer_01',.8,rough=.6); kit._tinte(); quad('piano',[(-3,-3,0),(3,-3,0),(3,3,0),(-3,3,0)],'piano')
l=bpy.data.lights.new('a','AREA'); l.energy=9; l.size=.8; o=bpy.data.objects.new('a',l); o.location=(-.6,.5,1.0); o.rotation_euler=(Vector((0,0,0))-Vector(o.location)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co; cam.clip_start=.005; cam.lens=60
V={'34':((.34,.42,.20),(0,.0,.035)),'dietro':((-.20,-.44,.19),(0,0,.04)),'alto':((0,-.02,.75),(0,-.019,0)),'lato':((.62,0,.09),(0,0,.04)),'muso':((.08,.52,.09),(0,0,.04)),'giu':((.22,.30,.06),(0,.02,.04))}
import cv2, numpy as np; L=[]
for v in viste:
    a,b=V[v]; co.location=a; co.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler(); sc.render.filepath=f'/tmp/f/_{nome}_{v}.png'; bpy.ops.render.render(write_still=True); L.append(cv2.imread(f'/tmp/f/_{nome}_{v}.png'))
cv2.imwrite(out,np.vstack(L) if len(L)<3 else np.vstack([np.hstack(L[i:i+2]) for i in range(0,len(L)-1,2)]))
