"""da Blender a tabelle numpy: vertici unici, suddivisione, coordinate della luce"""
import numpy as np, bpy
def grab(o,dg):
    """-> lista di (materiale, P, N, UV, F) in coordinate del mondo"""
    ev=o.evaluated_get(dg); me=ev.to_mesh(); me.calc_loop_triangles(); nt=len(me.loop_triangles)
    if nt==0: ev.to_mesh_clear(); return []
    nv,nl=len(me.vertices),len(me.loops)
    co=np.empty(nv*3,'f4'); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); M=np.array(o.matrix_world,'f8'); co=(co@M[:3,:3].T+M[:3,3]).astype('f4')
    cn=np.empty(nl*3,'f4'); me.corner_normals.foreach_get('vector',cn); IT=np.linalg.inv(M[:3,:3]).T; cn=(cn.reshape(-1,3)@IT.T); cn/=np.maximum(np.linalg.norm(cn,axis=1,keepdims=True),1e-9)
    lv=np.empty(nl,'i4'); me.loops.foreach_get('vertex_index',lv); uv=np.zeros((nl,2),'f4')
    if me.uv_layers: a=np.empty(nl*2,'f4'); (me.uv_layers.active or me.uv_layers[0]).data.foreach_get('uv',a); uv=a.reshape(-1,2)
    tl=np.empty(nt*3,'i4'); me.loop_triangles.foreach_get('loops',tl); tl=tl.reshape(-1,3); tm=np.empty(nt,'i4'); me.loop_triangles.foreach_get('material_index',tm)
    names=[s.material.name if s.material else 'trim' for s in o.material_slots] or ['trim']; flip=np.linalg.det(M[:3,:3])<0; out=[]
    for m in np.unique(tm):
        L=tl[tm==m]; 
        if flip: L=L[:,::-1]
        l=L.ravel(); key=np.concatenate([lv[l][:,None].astype('i8'),np.round(cn[l]*200).astype('i8'),np.round(uv[l]*20000).astype('i8')],1); _,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); s=l[ix]
        F=inv.reshape(-1,3).astype('i4'); P=co[lv[s]]; a=np.linalg.norm(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]),axis=1); F=F[a>1e-12]
        if len(F): out.append((names[min(m,len(names)-1)],P,cn[s].astype('f4'),uv[s].astype('f4'),F))
    ev.to_mesh_clear(); return out
def tess(P,N,U,F,limit,maxpass=9):
    """divide i lati piu lunghi di limit(punto medio); i vicini si dividono allo stesso modo perche conta solo la posizione"""
    for _ in range(maxpass):
        E=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); mid=(P[E[:,0]]+P[E[:,1]])/2; ln=np.linalg.norm(P[E[:,0]]-P[E[:,1]],axis=1); sp=ln>limit(mid)
        if not sp.any(): break
        k=np.sort(E,axis=1); key=k[:,0].astype('i8')*len(P)+k[:,1]; uk,ix,inv=np.unique(key[sp],return_index=True,return_inverse=True); e=E[sp][ix]; n0=len(P)
        P=np.concatenate([P,(P[e[:,0]]+P[e[:,1]])/2]); q=N[e[:,0]]+N[e[:,1]]; q/=np.maximum(np.linalg.norm(q,axis=1,keepdims=True),1e-9); N=np.concatenate([N,q.astype('f4')]); U=np.concatenate([U,(U[e[:,0]]+U[e[:,1]])/2])
        m=np.full(len(E),-1,'i8'); m[sp]=n0+inv; m=m.reshape(3,-1).T; a,b,c=F.T; ab,bc,ca=m.T; out=[]
        cnt=(m>=0).sum(1); out.append(F[cnt==0])
        for r in range(3):
            A,B,Cc=[(a,b,c),(b,c,a),(c,a,b)][r]; x,y,z=[(ab,bc,ca),(bc,ca,ab),(ca,ab,bc)][r]
            s=(x>=0)&(y<0)&(z<0); out+= [np.stack([A,x,Cc],1)[s],np.stack([x,B,Cc],1)[s]]
            s=(x>=0)&(y>=0)&(z<0); out+= [np.stack([x,B,y],1)[s],np.stack([A,x,y],1)[s],np.stack([A,y,Cc],1)[s]]
        s=cnt==3; out+=[np.stack(t,1)[s] for t in ((a,ab,ca),(ab,b,bc),(ca,bc,c),(ab,bc,ca))]; F=np.concatenate(out).astype('i4')
    return P,N,U,F
