"""casa -> scene.npz (tabelle per il calcolo della luce e per il gioco). python export.py <casa>"""
from caso import scelto
import bpy, numpy as np, json, sys, time, xatlas
from kit import MATS, texdir
from geo import grab, tess
from PIL import Image
C=scelto(); C.m; B=C.B; t0=time.time()
bpy.ops.wm.open_mainfile(filepath=B+'house.blend'); dg=bpy.context.evaluated_depsgraph_get()
lim=lambda m,k=1:C.dettaglio(m)*k
VL=[]; LM=[]; GL=[]; mats={}
def mid(n):
    if n not in mats: mats[n]=len(mats)
    return mats[n]
for o in bpy.data.objects:
    if o.type!='MESH' or o.hide_render: continue
    for m,P,N,U,F in grab(o,dg):
        info=dict(name=o.name.split('.')[0],mat=mid(m),col=int(o.get('col',1)),rug=int(o.get('rug',0)),tape=int(o.get('tape',0)),lamp=int(o.get('lamp',0)),lampobj=int(o.get('lampobj',0)),lm=float(o.get('lm',0))*C.LMK,oid=len(VL)+len(LM)+len(GL))
        if m=='glass' or m.endswith('_glass') or m.endswith('_Glass'): GL.append((info,P,N,U,F)); continue
        if info['lm']>0: LM.append((info,P,N,U,F))
        else: tl=float(o.get('tl',1)); VL.append((info,)+tess(P,N,U,F,lambda m:lim(m,tl)))
print('oggetti',len(VL),len(LM),len(GL),'vertici VL',sum(len(a[1]) for a in VL),'tri VL',sum(len(a[4]) for a in VL),'tri LM',sum(len(a[4]) for a in LM),f'{time.time()-t0:.1f}s',flush=True)
# ---- coordinate della luce: i pezzi dello stesso oggetto restano insieme
RES=C.RES; at=xatlas.Atlas(); co=xatlas.ChartOptions(); co.max_iterations=2; co.normal_deviation_weight=1.2; co.normal_seam_weight=.6; co.max_cost=3.0; po=xatlas.PackOptions(); po.resolution=RES; po.texels_per_unit=1.0; po.padding=3; po.bilinear=True; po.create_image=True; po.bruteForce=False; po.rotate_charts=True
groups={}
for a in LM: groups.setdefault((a[0]['name'],) if a[0]['name'] in('floor','suolo') else (a[0]['oid'],),[]).append(a)
packs=[]
for k,g in groups.items():
    P=np.concatenate([a[1] for a in g]); off=np.cumsum([0]+[len(a[1]) for a in g]); F=np.concatenate([a[4]+off[i] for i,a in enumerate(g)])
    # fonde per posizione+normale: le cuciture delle foto non devono tagliare la luce
    N=np.concatenate([a[2] for a in g]); key=np.concatenate([np.round(P*20000).astype('i8'),np.round(N*40).astype('i8')],1); _,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True)
    at.add_mesh((P[ix]*g[0][0]['lm']).astype('f4'),inv.reshape(-1)[F].astype('u4'),N[ix].astype('f4')); packs.append((g,off,F,P,N))
at.generate(co,po); print('atlante',at.width,at.height,'pagine',at.atlas_count,'isole',at.chart_count,'uso',[round(at.get_utilization(i),2) for i in range(at.atlas_count)],f'{time.time()-t0:.1f}s',flush=True); assert at.atlas_count==1,'la mappa della luce non ci sta in una pagina: abbassare lm'
outLM=[]
for gi,(g,off,F,P,N) in enumerate(packs):
    vm,ind,uv=at[gi]; asg=at.get_mesh_vertex_assignment(gi) if hasattr(at,'get_mesh_vertex_assignment') else None
    pages=np.asarray(asg[0]) if asg is not None else np.zeros(len(vm),'i4'); chart=np.asarray(asg[1]) if asg is not None else np.zeros(len(vm),'i4')
    fo=np.concatenate([[i]*len(a[4]) for i,a in enumerate(g)]); 
    for i,a in enumerate(g):
        s=fo==i; f0=F[s].ravel(); f1=np.asarray(ind)[s].ravel(); key=f0.astype('i8')*(1<<32)+f1; _,ix,inv=np.unique(key,return_index=True,return_inverse=True); v0=f0[ix]; v1=f1[ix]
        U=np.concatenate([b[3] for b in g]); outLM.append((a[0],P[v0],N[v0],U[v0],inv.reshape(-1,3).astype('i4'),np.asarray(uv)[v1].astype('f4'),pages[v1].astype('i4'),chart[v1].astype('i4')))
# ---- tabella unica
def cat(L,i): return np.concatenate([a[i] for a in L]) if L else np.zeros((0,3))
def catF(L):
    off=np.cumsum([0]+[len(a[1]) for a in L]); return np.concatenate([a[4]+off[i] for i,a in enumerate(L)]) if L else np.zeros((0,3),'i4')
infos=[a[0] for a in VL]+[a[0] for a in outLM]+[a[0] for a in GL]; allL=[a[1:5] for a in VL]+[a[1:5] for a in outLM]+[a[1:5] for a in GL]; allL=[(None,)+a for a in allL]
objT=np.concatenate([[i]*len(a[4]) for i,a in enumerate(allL)]).astype('i4'); objV=np.concatenate([[i]*len(a[1]) for i,a in enumerate(allL)]).astype('i4'); nVL=sum(len(a[1]) for a in VL); nLM=sum(len(a[1]) for a in outLM)
np.savez(B+'scene.npz',P=cat(allL,1).astype('f4'),N=cat(allL,2).astype('f4'),U=cat(allL,3).astype('f4'),F=catF(allL).astype('i4'),objT=objT,objV=objV,nVL=nVL,nLM=nLM,L=np.concatenate([a[5] for a in outLM]).astype('f4'),page=np.concatenate([a[6] for a in outLM]).astype('i4'),chart=np.concatenate([a[7]+100000*k for k,a in enumerate(outLM)]).astype('i4'))
# ---- materiali: foto dei modelli scansionati ricavate dai nodi
def img(sock):
    while sock and sock.is_linked:
        n=sock.links[0].from_node
        if n.type=='TEX_IMAGE': return bpy.path.abspath(n.image.filepath_raw or n.image.filepath)
        nx=[i for i in n.inputs if i.is_linked]
        if not nx: return None
        sock=nx[0]
M={}
for n,i in mats.items():
    if n in MATS:
        d=dict(MATS[n]); d['files']=texdir(d['tex']) if d['tex'] else None
        if d.get('foglia'): d['alpha']=True; d['files']['alpha']=d['files']['diff'].replace('diff.jpg','alpha.png')
    else:
        m=bpy.data.materials[n]; b=next((x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'),None); d=dict(tex='ph',size=1,tint=(1,1,1),rough=1,nor=1,metal=1)
        if b:
            al=b.inputs['Alpha']; d['files']=dict(diff=img(b.inputs['Base Color']),nor=img(b.inputs['Normal']),rough=img(b.inputs['Roughness']),metal=img(b.inputs['Metallic'])); d['alpha']=bool(al.is_linked) or al.default_value<1; d['files']['alpha']=img(al) if al.is_linked else None; d['alphav']=al.default_value; d['transm']=b.inputs['Transmission Weight'].default_value
            if not b.inputs['Base Color'].is_linked: d['tint']=tuple(b.inputs['Base Color'].default_value)[:3]
            if not b.inputs['Roughness'].is_linked: d['rough']=b.inputs['Roughness'].default_value
            d['metalv']=b.inputs['Metallic'].default_value; e=b.inputs['Emission Color']; d['emitfile']=img(e) if e.is_linked else None
    d['id']=i; M[n]=d
json.dump(dict(objs=infos,mats=M,res=RES,pages=at.atlas_count,w=at.width,h=at.height),open(B+'scene.json','w'),default=lambda x:float(x) if hasattr(x,'__float__') else str(x)); print(f'fatto {time.time()-t0:.1f}s, triangoli',sum(len(a[4]) for a in allL),'materiali',len(M))
import collections
c=collections.Counter()
for a in VL: c[a[0]['name']]+=len(a[4])
print('piu pesanti:',', '.join(f'{k} {v//1000}k' for k,v in c.most_common(45)))
