"""costruisce una casa e la salva in build/. python house.py <casa>"""
import time, bpy
from caso import scelto
bpy.ops.wm.read_factory_settings(use_empty=True)
C=scelto()
for n,f in C.passi():
    t=time.time(); f(); print(f'{n}: {time.time()-t:.1f}s, {len(bpy.context.collection.objects)} oggetti',flush=True)
import registro; registro.salva(C.B+'registro.json')
bpy.ops.wm.save_as_mainfile(filepath=C.B+'house.blend',compress=False)
