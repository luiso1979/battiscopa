"""costruisce la casa e la salva in build/house.blend. python house.py"""
from radice import RADICE
import sys, time, bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
from kit import *
import arch, furn, pista
def step(n,f,*a):
    t=time.time(); f(*a); print(f'{n}: {time.time()-t:.1f}s, {len(bpy.context.collection.objects)} oggetti',flush=True)
step('architettura',arch.build); step('soggiorno',furn.soggiorno); step('cucina',furn.cucina); step('corridoio',furn.corridoio); step('camera',furn.camera); step('pista',pista.build)
bpy.ops.wm.save_as_mainfile(filepath=RADICE+'build/house.blend',compress=False)
