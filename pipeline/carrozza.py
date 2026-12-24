"""attrezzi per i gusci delle macchinine: sezioni raccordate, passaruota, vetri dipinti, foto delle carrozzerie in tre viste. Usato da macchine.py"""
from radice import RADICE
import bpy, bmesh, math, numpy as np
from mathutils import Vector, Matrix
import kit
from kit import *
WB,TR,WR=.086,.066,.032
def cr(x,X,V):
    """spline di Catmull-Rom non uniforme (Hermite con pendenze limitate): niente gobbe fra una stazione e l'altra"""
    X=np.asarray(X,float); V=np.asarray(V,float); i=int(np.clip(np.searchsorted(X,x)-1,0,len(X)-2)); h=np.diff(X); d=np.diff(V)/h
    m=np.empty(len(X)); m[0]=d[0]; m[-1]=d[-1]
    for k in range(1,len(X)-1): m[k]=0 if d[k-1]*d[k]<=0 else 3*(h[k-1]+h[k])/((2*h[k]+h[k-1])/d[k-1]+(h[k]+2*h[k-1])/d[k])
    t=(x-X[i])/h[i]; return ((1+2*t)*(1-t)**2*V[i]+t*(1-t)**2*h[i]*m[i]+t*t*(3-2*t)*V[i+1]+t*t*(t-1)*h[i]*m[i+1])
def sezione(g):
    """mezza sezione da sotto al centro del tetto. zb fondo, zs spalla, zt tetto, wb ws wc wt mezze larghezze a fondo, spalla, attacco dei vetri, tetto; co bombatura"""
    zb,zs,zt,wb,ws,wc,wt,co=[g[k] for k in('zb','zs','zt','wb','ws','wc','wt','co')]
    return [(wb,zb),((wb+ws)/2+.001,zb+.22*(zs-zb)),(ws,zb+.58*(zs-zb)),(ws-.0006,zs-.0040),(ws-.0030,zs-.0006),(wc+.0014,zs+.0006),(wc,zs+.0018),(wc*.5+wt*.5,zs*.5+zt*.5),(wt,zt-.0022),(wt-.0032,zt),(wt*.5,zt+co*.75),(0,zt+co)]
def guscio(nome,Y,D,mat='livrea',ns=34,sub=1,spess=.0010,chiudi=True,sez=sezione):
    """D: valori alle stazioni Y (crescenti = verso il muso) per ogni misura di sezione()"""
    bm=bmesh.new(); rows=[]
    for k in range(ns+1):
        y=Y[0]+(Y[-1]-Y[0])*(k/ns); P=sez({a:cr(y,Y,v if hasattr(v,'__len__') else [v]*len(Y)) for a,v in D.items()}); rows.append([bm.verts.new((x,y,z)) for x,z in P]+[bm.verts.new((-x,y,z)) for x,z in P[-2::-1]])
    for a,b in zip(rows,rows[1:]):
        for i in range(len(a)-1): bm.faces.new((a[i],a[i+1],b[i+1],b[i]))
    if chiudi: bm.faces.new(rows[0]); bm.faces.new(rows[-1][::-1])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); o=kit._finish(nome,bm,mat,smooth=True)
    if sub: m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=sub
    if spess: m=o.modifiers.new('t','SOLIDIFY'); m.thickness=spess; m.offset=-1
    return o
def taglia(o,ferri):
    """toglie a o i solidi in ferri (che spariscono)"""
    for f in ferri:
        m=o.modifiers.new('b','BOOLEAN'); m.object=f; m.operation='DIFFERENCE'; m.solver='EXACT'
    applica(o)
    for f in ferri: bpy.data.objects.remove(f,do_unlink=True)
    return o
def applica(o):
    dg=bpy.context.evaluated_depsgraph_get(); dg.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); old=o.data; o.data=me; bpy.data.meshes.remove(old); return o
def ferro_cil(p,r,l,axis=0,seg=48): return cyl('ferro_',p,r,l,'nero',seg=seg,axis=axis,bevel=0)
def ferro_box(a,b,bev=.004,seg=4): return box('ferro_',a,b,'nero',bevel=bev,seg=seg)
def passaruota(o,r=.0365,y=(WB,-WB),z=WR,x0=.030):
    """quattro archi per le ruote"""
    return taglia(o,[ferro_cil((x0 if s>0 else -x0-.10,q,z),r,.10) for q in y for s in(-1,1)])
def parafango(y,r=.0372,x=.0705,mat='livrea',w=.0045,a0=-12,a1=192,z=WR,l=.010,nome='parafango'):
    """orlo sporgente attorno alla ruota, dai due lati"""
    out=[]
    for s in(-1,1):
        bm=bmesh.new(); n=26; R=[]
        for i in range(n+1):
            a=math.radians(a0+(a1-a0)*i/n); c,q=math.cos(a),math.sin(a); k=min(1,min(i,n-i)/4); R.append([bm.verts.new((s*(x-l+dx*(.55+.45*k)),y+c*(r+dr),z+q*(r+dr))) for dx,dr in((0,.0052),(l*.55,.0046),(l*.92,.0026),(l,.0006),(l*.90,-.0004),(0,-.0004))])
        for a,b in zip(R,R[1:]):
            for i in range(len(a)-1): bm.faces.new((a[i],a[i+1],b[i+1],b[i]))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); q=sum((f.normal.dot(f.calc_center_median()-Vector((s*(x-l*.5),y,z))) for f in bm.faces)); 
        if q<0: bmesh.ops.reverse_faces(bm,faces=bm.faces[:])
        out.append(kit._finish(nome,bm,mat,smooth=True))
    return out
def uv_viste(o):
    """coordinate della foto della carrozzeria: vista dall'alto, fianco destro, fianco sinistro in un quadrato (come vernici.py)"""
    if o.modifiers: applica(o)
    bm=bmesh.new(); bm.from_mesh(o.data); L=bm.loops.layers.uv.verify(); M=o.matrix_world; R=M.to_3x3()
    for f in bm.faces:
        n=(R@f.normal).normalized(); v=0 if n.z>.50 else 1 if n.x>=0 else 2
        for l in f.loops:
            p=M@l.vert.co; u=(p.y+.160)/.320; l[L].uv=(u,.52+(p.x+.080)/.160*.46 if v==0 else (.01 if v==1 else .26)+(p.z-.010)/.115*.235)
    bm.to_mesh(o.data); bm.free(); return o
def parafango_pieno(y,x,z0=.018,r=.0385,w=.0235,mat='nero',a0=-20,a1=200,cod=.0):
    """parafango bombato, staccato dalla carrozzeria (macchine d'epoca)"""
    bm=bmesh.new(); n=30; m=9; R=[]
    for i in range(n+1):
        a=math.radians(a0+(a1-a0)*i/n); c,q=math.cos(a),math.sin(a); rr=r+cod*max(0,-c)**2; k=min(1,min(i,n-i)/3.5+.15); R.append([bm.verts.new((x+w/2*k*math.cos(math.pi*j/(m-1)),y+c*(rr+.0045*k*math.sin(math.pi*j/(m-1))),max(z0-.004,WR+q*(rr+.0045*k*math.sin(math.pi*j/(m-1)))))) for j in range(m)])
    for a,b in zip(R,R[1:]):
        for i in range(m-1): bm.faces.new((a[i],a[i+1],b[i+1],b[i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); 
    if sum(f.normal.dot(f.calc_center_median()-Vector((x,y,WR))) for f in bm.faces)<0: bmesh.ops.reverse_faces(bm,faces=bm.faces[:])
    o=kit._finish('parafango',bm,mat,smooth=True); k=o.modifiers.new('t','SOLIDIFY'); k.thickness=.0010; k.offset=-1; return o
def disco(p,r,l,mat,axis=1,seg=22,bevel=.0004): return cyl('disco',p,r,l,mat,seg=seg,axis=axis,bevel=bevel)
def nodo(n,L):
    for o in L: o['node']=n
    return L
def spec(L): # copia speculare a sinistra di cio che sta a destra
    out=[]
    for o in L:
        q=o.copy(); q.data=o.data.copy(); bpy.context.collection.objects.link(q); q.matrix_world=Matrix.Scale(-1,4,(1,0,0))@o.matrix_world; out.append(q)
    return L+out
