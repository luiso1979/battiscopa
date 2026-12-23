from radice import RADICE
import bpy, glob, os, json, numpy as np
from mathutils import Vector
S=RADICE+'assets_src/models/'
for i in sorted(os.listdir(S)):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=f'{S}{i}/{i}.gltf',loglevel=50)
    obs=[o for o in bpy.data.objects if o.type=='MESH']; tot=0; lo=np.full(3,9e9); hi=-lo; parts=[]
    for o in obs:
        me=o.data; me.calc_loop_triangles(); n=len(me.loop_triangles); tot+=n
        c=np.array([list(o.matrix_world@Vector(b)) for b in o.bound_box]); lo=np.minimum(lo,c.min(0)); hi=np.maximum(hi,c.max(0))
        parts.append(f"{o.name}:{n}:{'/'.join((s.material.name if s.material else '-') for s in o.material_slots)}@{c.min(0).round(2).tolist()}-{c.max(0).round(2).tolist()}")
    print(f'## {i} tris={tot} lo={lo.round(3).tolist()} hi={hi.round(3).tolist()} n={len(obs)}')
    for p in parts[:9]: print('   ',p)
    if len(parts)>9: print('    ...',len(parts))
