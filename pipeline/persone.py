"""le persone che tengono il telecomando: i sette boss e chi gioca. Corpo di MakeHuman (CC0), vestiti cuciti e lasciati cadere (cucito.py), scarpe costruite (scarpe.py).
Ogni pezzo diventa un oggetto di Blender con materiale e uv; le stoffe si ripetono: uv = giri di stoffa / 8. python provagente.py per guardarle, packgente.py per il gioco"""
from radice import RADICE
import bpy, bmesh, math, random, numpy as np
import corpo, cucito as cu, scarpe as sc
from scipy.spatial import cKDTree
OTTO=8.0
# stoffe: cartella in assets_src/tex, metri per ripetizione, colore medio voluto (None = com'e)
STOFFE={'tartan':('tartan',.16,None),'fiori':('fiorellini',.24,None),'quadretti':('gingham_check',.12,(.42,.055,.05)),'maglia_lilla':('knitted_fleece',.12,(.33,.17,.36)),'camice':('cotton_jersey',.26,(.74,.75,.76)),'lana_nera':('caban',.24,(.045,.047,.055)),
 'damasco':('quatrefoil_jacquard_fabric',.26,(.26,.018,.030)),'velluto_v':('velour_velvet',.22,(.055,.030,.075)),'righe':('rough_linen',.24,(.70,.66,.56)),'coste':('ribbed_corduroy',.13,(.17,.095,.042)),'flanella':('gingham_check',.13,(.42,.10,.05)),'tela':('hessian_230',.16,(.085,.12,.17)),'cuoio':('brown_leather',.30,(.30,.17,.075)),
 'nordica':('norvegese',.30,None),'pelo':('curly_teddy_natural',.22,(.70,.66,.58)),'sci':('cotton_jersey',.26,(.030,.055,.12)),'mantello':('caban',.26,(.022,.020,.026)),'raso':('crepe_satin',.26,(.025,.024,.028)),'jeans':('hessian_230',.09,(.055,.095,.20)),'cute':('cute',.045,None),'felpa':('polar_fleece',.20,(.30,.31,.33)),'scamosciato':('polar_fleece',.10,(.42,.27,.14))}
# colori lisci: r, g, b, ruvidita, metallo, vernice, modo
TINTE={'pelle':(.60,.35,.25,.52,0,0,0),'pelle_v':(.63,.40,.31,.55,0,0,0),'pelle_s':(.42,.22,.13,.52,0,0,0),'labbra':(.45,.14,.12,.45,0,0,0),'capelli_b':(.66,.65,.63,.62,0,0,0),'capelli_n':(.018,.013,.010,.38,0,0,0),'capelli_g':(.25,.23,.21,.6,0,0,0),'capelli_o':(.50,.32,.13,.5,0,0,0),'occhi':(.03,.022,.018,.12,0,1,0),'occhi_b':(.72,.70,.67,.2,0,1,0),'calza':(.36,.25,.18,.72,0,0,0),'gomma_c':(.55,.47,.36,.72,0,0,0),'gomma_n':(.022,.022,.023,.62,0,0,0),'gomma_v':(.035,.085,.040,.30,0,0,0),'gomma_b':(.74,.73,.69,.5,0,0,0),'pelo_b':(.74,.70,.62,.95,0,0,0),
 'nero':(.012,.012,.013,.30,0,0,0),'oro':(.92,.62,.20,.22,.9,0,0),'lente':(.05,.055,.06,.06,0,1,0),'nitrile':(.045,.16,.52,.34,0,0,0),'guanto_b':(.76,.75,.72,.7,0,0,0),'guanto_l':(.42,.28,.13,.8,0,0,0),'paglia':(.62,.45,.19,.75,0,0,0),'casco':(.88,.56,.02,.18,0,1,0),'catari':(.86,.87,.84,.25,.3,0,0),'laccio':(.70,.66,.55,.8,0,0,0),'laccio_n':(.03,.03,.03,.8,0,0,0),'rosso':(.55,.03,.025,.4,0,0,0),'bianco':(.80,.79,.76,.4,0,0,0),'vernice_n':(.010,.010,.011,.08,0,1,0),'grigio':(.18,.18,.19,.45,0,0,0),'alu':(.74,.74,.76,.3,1,0,0),'buio':(.0015,.0015,.002,1,0,0,0),'blu':(.03,.10,.30,.4,0,0,0),'verdone':(.05,.12,.06,.5,0,0,0),'cuoio_l':(.30,.16,.07,.5,0,0,0),'sci_b':(.05,.14,.36,.45,0,0,0),'gilet':(.90,.20,.012,.6,0,0,0),'ottone':(.78,.55,.24,.24,1,0,0)}
_mt={}
def materiale(n):
    if n in _mt: return _mt[n]
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; _mt[n]=m
    if n in TINTE: t=TINTE[n]; b.inputs['Base Color'].default_value=(*t[:3],1); b.inputs['Roughness'].default_value=t[3]; b.inputs['Metallic'].default_value=t[4]; b.inputs['Coat Weight'].default_value=.8 if t[5] else 0
    else:
        import os; p=RADICE+f'build/stoffe/{n}_'; uv=nt.nodes.new('ShaderNodeUVMap'); mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(OTTO,OTTO,OTTO); nt.links.new(uv.outputs[0],mp.inputs[0]); a=nt.nodes.new('ShaderNodeTexImage'); a.image=bpy.data.images.load(p+'a.jpg',check_existing=True); nt.links.new(mp.outputs[0],a.inputs[0]); nt.links.new(a.outputs[0],b.inputs['Base Color']); q=nt.nodes.new('ShaderNodeTexImage'); q.image=bpy.data.images.load(p+'n.png',check_existing=True); q.image.colorspace_settings.name='Non-Color'; nt.links.new(mp.outputs[0],q.inputs[0]); nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(q.outputs[0],nm.inputs['Color']); nt.links.new(nm.outputs[0],b.inputs['Normal']); b.inputs['Roughness'].default_value=.8
    return m
def stoffe(quali):
    """foto delle stoffe tinte: colore e normali (x, y, ruvidita)"""
    import os; from PIL import Image; os.makedirs(RADICE+'build/stoffe',exist_ok=True); lin=lambda a:np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); srg=lambda a:np.where(a<=.0031308,a*12.92,1.055*np.maximum(a,1e-6)**(1/2.4)-.055)
    for n in quali:
        t,s,to=STOFFE[n]; p=RADICE+f'build/stoffe/{n}_'
        if os.path.exists(p+'a.jpg'): continue
        d=RADICE+f'assets_src/tex/{t}/'; a=lin(np.asarray(Image.open(d+'diff.jpg').convert('RGB').resize((1024,1024),Image.LANCZOS),'f8')/255)
        if to:
            g=a.mean(2,keepdims=True); a=a/a.mean((0,1))*np.array(to) if t in('gingham_check','floral_jacquard','knitted_fleece','quatrefoil_jacquard_fabric','brown_leather') else g/g.mean()*np.array(to)
        Image.fromarray((srg(a.clip(0,1))*255).astype('u1')).save(p+'a.jpg',quality=84); q=np.asarray(Image.open(d+'nor.jpg').convert('RGB').resize((512,512),Image.LANCZOS)).copy(); Image.fromarray(q).save(p+'n.png'); r=np.asarray(Image.open(d+'rough.jpg').convert('L').resize((512,512),Image.LANCZOS)); q[...,2]=(np.clip(r/255,.05,1)*.46*255).astype('u1'); Image.fromarray(q).save(p+'nr.png')
# ---------------------------------------------------------------- pezzi
def pezzo(nodo,mat,P,F,U=None,tri=None,liscio=True):
    """U: per vertice (n,2) o per angolo (facce,lati,2), in metri; tri: quanti triangoli al massimo"""
    F=np.asarray(F); m=bpy.data.meshes.new(mat); m.from_pydata(np.asarray(P).tolist(),[],F.tolist()); ul=m.uv_layers.new(name='uv')
    if U is not None:
        U=np.asarray(U,float); s=STOFFE[mat][1] if mat in STOFFE else 1.0; L=U[F.ravel()] if U.ndim==2 else U.reshape(-1,2); L=L/s; c=L.reshape(len(F),-1,2); c-=np.floor(c.min((0,1))) ; ul.data.foreach_set('uv',(c.reshape(-1,2)/OTTO).ravel())
    m.materials.append(materiale(mat)); m.update(); o=bpy.data.objects.new(mat,m); bpy.context.scene.collection.objects.link(o)
    if liscio: m.shade_smooth()
    n=sum(len(f)-2 for f in F) if tri else 0
    if tri and n>tri: d=o.modifiers.new('d','DECIMATE'); d.ratio=tri/n; d.use_collapse_triangulate=True
    o['nodo']=nodo; return o
def rotaz(gradi): a=math.radians(gradi); c,s=math.cos(a),math.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
class Corpo:
    """corpo in posa, con le misure che servono ai sarti"""
    def __init__(s,forma,posa=None,altri=()):
        V=corpo.forma(**forma,altri=altri); s.B=B=corpo.ossa(V); R=corpo.telecomando_in_mano(B,**(posa or {})); O,s.mat=corpo.posa(V,B,R); s.V=O; F,G=corpo.base()[1],corpo.base()[3]; P=corpo.mondo(O); b=F[G=='body']; s.giu=P[np.unique(b)][:,2].min(); s.P=P-[0,0,s.giu]; s.F=F; s.G=G; s.body=b; s.calza=F[G=='helper-tights']; s.alto=s.P[np.unique(b)][:,2].max()
        z=lambda n:s.osso(n)[2]; s.anca=z('upperleg01.L'); s.cav=z('foot.L'); s.gin=z('lowerleg01.L'); s.vita=s.anca+.12; s.spalla=z('upperarm01.L'); s.collo=z('neck01'); s.W=corpo.pesi(len(V)); s.scarpe=[]
    def osso(s,n,fine=False): A,t=s.mat(n); return corpo.mondo((A@s.B[n]['b' if fine else 'a']+t)[None])[0]-[0,0,s.giu]
    def peso(s,nomi):
        w=np.zeros(len(s.P))
        for n in nomi:
            for l in 'LR':
                q=s.W.get(f'{n}.{l}') or []
                if len(q): q=np.array(q); i=q[:,0].astype(int); ok=i<len(w); w[i[ok]]+=q[ok,1]
        return w
    def lato(s,nomi,l):
        w=np.zeros(len(s.P))
        for n in nomi: q=np.array(s.W[f'{n}.{l}']) if len(s.W[f'{n}.{l}']) else np.zeros((0,2)); i=q[:,0].astype(int); w[i]+=q[:,1]
        return w
    def facce(s,quali,cond): c=s.P[quali].mean(1); return quali[cond(c)]
BRACCIA=['upperarm01','upperarm02','lowerarm01','lowerarm02','wrist']; DITA=[f'finger{i}-{j}' for i in range(1,6) for j in (1,2,3)]+[f'metacarpal{i}' for i in range(1,5)]
def cilindro(P,asse):
    """angolo e lunghezza lungo una spezzata; ritorna (theta, s, raggio)"""
    A=np.asarray(asse,float); T=np.diff(A,axis=0); L=np.linalg.norm(T,axis=1); T/=L[:,None]; S=np.r_[0,np.cumsum(L)]; b=np.full(len(P),9e9); th=np.zeros(len(P)); ss=np.zeros(len(P)); rr=np.zeros(len(P)); u=np.cross(T[0],[1.,0,0]); u/=np.linalg.norm(u)
    for i in range(len(T)):
        u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u); v=np.cross(T[i],u); d=P-A[i]; k=d@T[i]; kc=np.clip(k,0 if i else -9,L[i] if i<len(T)-1 else 9); q=d-kc[:,None]*T[i]; e=np.linalg.norm(q,axis=1); m=e<b; b[m]=e[m]; th[m]=np.arctan2(q@v,q@u)[m]; ss[m]=(S[i]+kc)[m]; rr[m]=e[m]
    return th,ss,rr
def uv_giro(P,F,asse,passo,giri=None):
    """uv per angolo, in metri, attorno a un asse; il giro e un numero intero di ripetizioni cosi la cucitura non si vede"""
    th,s,r=cilindro(P,asse); n=giri or max(1,round(2*math.pi*float(np.median(r))/passo)); u=(th/(2*math.pi)+.5)*n*passo; q=u[F]; q=np.where(q.max(1,keepdims=True)-q>n*passo*.5,q+n*passo,q); return np.stack([q,s[F]],2)
def spessore_bordo(P,F,k=.004):
    """orlo: una striscia ripiegata verso l'interno lungo i bordi liberi"""
    return P,F
def scarpa_finta(C,P,F,k=.013): N=cu.liscia(cu.normali(P,F),cu.vicini(F,len(P)),8); return P+N*(k*np.clip((.15-P[:,2])/.05,0,1))[:,None]
def pantaloni(C,mat,largo=1.0,orlo=.070,tri=7000,cresci=.05,urti=(),passi=48,vita=None,dentro=None,nodo='gambe',piega=.6,massa=.35,rigido=20):
    """dentro: quota sotto cui stanno infilati negli stivali"""
    P=C.P; v=vita or C.vita; f=C.facce(C.calza,lambda c:(c[:,2]<v)&(c[:,2]>C.cav+.01)); Q,G,_=cu.suddividi(P,f,2); E=cu.vicini(G,len(Q)); N=cu.liscia(cu.normali(Q,G),E,6); h=np.clip((Q[:,2]-C.cav)/(v-C.cav),0,1); off=np.interp(h,[0,.25,.6,.85,1],np.array([.040,.036,.026,.014,.006])*[largo,largo,largo,1,1]); Q=cu.liscia(Q,E,4)+N*off[:,None]; k=C.cav+.25; Q[:,2]=np.where(Q[:,2]<k,np.interp(Q[:,2],[C.cav,k],[orlo if dentro is None else dentro,k]),Q[:,2])
    lati=[(Q[G].mean(1)[:,0]<0),(Q[G].mean(1)[:,0]>=0)]; U=np.zeros((len(G),4,2)); s=STOFFE[mat][1]
    for l,m in zip('LR',lati): A=[C.osso(f'upperleg01.{l}')+[0,0,.16],C.osso(f'upperleg01.{l}'),C.osso(f'lowerleg01.{l}'),C.osso(f'foot.{l}')-[0,0,.10]]; U[m]=uv_giro(Q,G[m],A,s)
    piedi=C.facce(C.body,lambda c:c[:,2]<C.anca+.35); Pp,Fp,_=cu.suddividi(P,piedi,1); w=np.clip((Q[:,2]-(v-.035))/.03,0,1); Pp=scarpa_finta(C,Pp,Fp) if urti is not None else Pp; urti=urti or ()
    if dentro is not None: w=np.maximum(w,np.clip((dentro+.10-Q[:,2])/.05,0,1))
    Q=cu.cadi(Q,G,w,[(Pp,Fp),PAV,*urti],passi=passi,cresci=cresci,massa=massa,rigido=rigido,piega=piega); return pezzo(nodo,mat,Q,G,U,tri),(Q,G)
PAV=(np.array([[-1.5,-1.5,0],[1.5,-1.5,0],[1.5,1.5,0],[-1.5,1.5,0.]]),np.array([[0,1,2,3]]))
def maglia(C,mat,largo=1.0,sotto=.10,polso=.035,collo=.02,tri=6500,cresci=.035,passi=40,nodo='busto',piega=.8,massa=.35,urti=(),apri=None,maniche=True,rigido=18):
    """sotto: quanto scende oltre l'anca; polso: quanto prima del polso finisce la manica; apri: larghezza dell'apertura davanti"""
    P=C.P; ar=C.peso(BRACCIA+DITA); ma=C.peso(DITA+['wrist']); f=C.calza; c=P[f].mean(1); wa=ar[f].mean(1); z0=C.anca-sotto; ok=((wa>.35)&(ma[f].mean(1)<.02+0*wa))|((wa<=.35)&(c[:,2]>C.anca-.02)&(c[:,2]<C.collo+.09)); ok|=(wa>.35)&(ma[f].mean(1)<.6)
    if not maniche: ok&=(wa<.62)
    f=f[ok]; reg=np.where(ar[f].mean(1)>.45,np.where(P[f].mean(1)[:,0]<0,1,2),0); Q,G,_=cu.suddividi(P,f,2); reg=np.repeat(reg,16); E=cu.vicini(G,len(Q)); N=cu.liscia(cu.normali(Q,G),E,5); al=np.zeros(len(Q)); np.maximum.at(al,G.ravel(),np.repeat(reg>0,4).astype(float)); al=cu.liscia(al,E,10); h=np.clip((Q[:,2]-C.anca)/(C.spalla-C.anca),0,1); off=np.interp(h,[0,.35,.7,1,1.2],np.array([.030,.026,.020,.010,.006]))*largo; off=off*(1-al)+(.018*largo)*al; Q=cu.liscia(Q,E,5)+N*off[:,None]
    giu=(al<.3)&(Q[:,2]<C.anca+.16); Q[giu,2]=np.interp(Q[giu,2],[C.anca-.02,C.anca+.16],[z0,C.anca+.16])
    if polso: # accorcia le maniche
        for l in 'LR': W_=C.osso(f'wrist.{l}'); Ed=C.osso(f'lowerarm01.{l}'); d=(W_-Ed)/np.linalg.norm(W_-Ed); q=(Q-Ed)@d; Lb=np.linalg.norm(W_-Ed); m=(al>.6)&(np.linalg.norm(Q-Ed-q[:,None]*d,axis=1)<.12)&(q>Lb-polso)&((Q[:,0]<0)==(W_[0]<0)); Q[m]-=((q[m]-(Lb-polso))*.85)[:,None]*d
    s=STOFFE[mat][1]; U=np.zeros((len(G),4,2)); m=reg==0; A=[[0,C.osso('spine05')[1],C.anca-.3],[0,C.osso('spine03')[1],C.osso('spine03')[2]],[0,C.osso('neck01')[1],C.collo+.15]]; U[m]=uv_giro(Q,G[m],A,s)
    for l,k in (('L',1),('R',2)): m=reg==k; U[m]=uv_giro(Q,G[m],[C.osso(f'upperarm01.{l}'),C.osso(f'lowerarm01.{l}'),C.osso(f'wrist.{l}')],s) if m.any() else U[m]
    if apri: # taglio davanti, dal collo in giu
        cc=Q[G].mean(1); k=~((reg==0)&(np.abs(cc[:,0])<apri(cc[:,2]))&(cc[:,1]>0)); G=G[k]; U=U[k]
    B=C.facce(C.body,lambda c:(c[:,2]>C.gin)); Pp,Fp,_=cu.suddividi(P,B,0); b=cu.bordi(G); w=np.zeros(len(Q)); w[(Q[:,2]>C.collo-.015)&(al<.4)]=1; hh=(np.abs(Q[:,0])<.16)&(Q[:,2]>C.spalla+.01); w[hh]=np.maximum(w[hh],.5)
    for l in 'LR': W_=C.osso(f'wrist.{l}'); d=np.linalg.norm(Q-W_,axis=1); m=np.zeros(len(Q),bool); m[b]=True; m&=(d<.12+polso)&(al>.6); w[m]=1
    Q=cu.cadi(Q,G,w,[(Pp,Fp),*urti],passi=passi,cresci=cresci,massa=massa,rigido=rigido,piega=piega); return pezzo(nodo,mat,Q,G,U,tri),(Q,G)
def giro_corpo(C,z,altri=(),n=96,sm=5):
    """contorno di corpo e vestiti a una quota: raggio per angolo attorno al centro delle gambe"""
    c=np.array([0,(C.osso('upperleg01.L')[1]+C.osso('foot.L')[1])/2]); Q=np.concatenate([C.P[np.unique(C.body)],*[p for p,_ in altri]]); Q=Q[(np.abs(Q[:,2]-z)<.03)&(np.abs(Q[:,0])<.34)]; a=np.arange(n)/n*2*math.pi-math.pi; d=np.stack([np.cos(a),np.sin(a)],1); return c,a,d,Q
def gonna(C,mat,z0,z1,svaso=.10,aria=.02,apri=0.0,nodo='gambe',tri=6000,cresci=.03,passi=55,urti=(),piega=.5,massa=.3,n=132,righe=70,corpo_=True,ferma=.04,rigido=14):
    """tubo di stoffa dalla vita all'orlo; apri: mezzo angolo aperto davanti (camice, vestaglia)"""
    R=[]; zz=np.linspace(z0,z1,righe); a=np.linspace(apri,2*math.pi-apri,n+1) if apri else np.arange(n)/n*2*math.pi; c=np.array([0,(C.osso('upperleg01.L')[1]*.7+C.osso('foot.L')[1]*.3)]); d=np.stack([np.sin(a),np.cos(a)],1); B=C.P[np.unique(C.body)]; B=B[np.abs(B[:,0])<.30]; B=B[C.peso(BRACCIA+DITA)[np.unique(C.body)][np.abs(C.P[np.unique(C.body)][:,0])<.30]<.3]; pr=None
    for z in zz:
        q=B[np.abs(B[:,2]-z)<.025]; q=np.concatenate([q]+[p[np.abs(p[:,2]-z)<.02] for p,_ in urti]) if urti else q; h=(q[:,:2]@d.T).max(0) if len(q) else pr; h=h-(c@d.T); r=h+aria; pr=h if len(q) else pr; k=(z0-z)/(z0-z1); r=np.maximum(r,(R[0][1]*.92 if R else r))+svaso*k; R.append((z,r))
    P=np.concatenate([np.c_[c+d*r[:,None],np.full(len(a),z)] for z,r in R]); m=len(a); G=[]
    for i in range(righe-1):
        for j in range(m-1 if apri else m): p,q=i*m+j,i*m+(j+1)%m; G.append([p,p+m,q+m,q])
    G=np.array(G); s=STOFFE[mat][1]; giri=max(1,round(2*math.pi*float(np.mean(R[righe//2][1]))/s)); u=a/(2*math.pi)*giri*s; uu=np.tile(u,righe); vv=np.repeat(z0-zz,m); q=uu[G]; q=np.where(q.max(1,keepdims=True)-q>giri*s*.5,q+giri*s,q); U=np.stack([q,vv[G]],2); w=np.clip((P[:,2]-(z0-ferma))/(ferma*.8),0,1); piedi=C.facce(C.body,lambda c:c[:,2]<C.anca+.30); Pp,Fp,_=cu.suddividi(C.P,piedi,1)
    Q=cu.cadi(P,G,w,[(Pp,Fp),PAV,*urti],passi=passi,cresci=cresci,massa=massa,rigido=rigido,piega=piega); N=cu.normali(Q,G); e=Q-[c[0],c[1],0]; e[:,2]=0
    if (N*e).sum()<0: G=G[:,::-1]; U=U[:,::-1]
    return pezzo(nodo,mat,Q,G,U,tri),(Q,G,U,(righe,m,a))
def pelle(C,cond,mat='pelle',nodo='busto',gonfia=0.0,sub=1,tri=None):
    f=C.facce(C.body,cond) if callable(cond) else C.body[cond]; Q,G,_=cu.suddividi(C.P,f,sub)
    if gonfia: Q=Q+cu.normali(Q,G)*gonfia
    return pezzo(nodo,mat,Q,G,None,tri)
def mani(C,mat='pelle',gonfia=0.0,tri=3600,oltre=.06):
    w=C.peso(DITA+['wrist'])[C.body].mean(1); f=[]; P=C.P[C.body].mean(1); k=w>.25
    for l in 'LR': W_=C.osso(f'wrist.{l}'); k|=(np.linalg.norm(P-W_,axis=1)<oltre+.02)&((P[:,0]<0)==(W_[0]<0))&(P[:,2]<C.spalla-.1)&(C.peso(BRACCIA+DITA)[C.body].mean(1)>.6)
    return pelle(C,k,mat,'busto',gonfia,1,tri)
def testa(C,mat='pelle',fino=None,tri=5200,occhi=True):
    z=C.collo-.03 if fino is None else fino; o=[pelle(C,lambda c:(c[:,2]>z)&(np.abs(c[:,0])<.14),mat,'busto',0,1,tri)]
    if occhi:
        for g in('helper-l-eye','helper-r-eye'):
            f=C.F[C.G==g]; Q,G,_=cu.suddividi(C.P,f,1); c=(Q.max(0)+Q.min(0))/2; o.append(pezzo('busto','occhi_b',Q,G)); d=C.osso('head',True)-C.osso('head'); fw=np.cross(d,[1.,0,0]); fw/=np.linalg.norm(fw); fw=-fw if fw[1]<0 else fw; r=(Q.max(0)-Q.min(0)).max()/2; q=Q[np.linalg.norm(Q-(c+fw*r),axis=1)<r*.75]; o.append(disco(c+fw*r*.93,fw,r*.50,'occhi'))
    return o
def disco(c,n,r,mat,nodo='busto',bomba=.25,k=16):
    n=np.asarray(n,float); n/=np.linalg.norm(n); u=np.cross(n,[0,0,1.]); u/=np.linalg.norm(u); v=np.cross(n,u); R=[]
    for q in (0.02,.35,.7,1.0): a=np.arange(k)/k*2*math.pi; R.append(c+n*(bomba*r*(1-q*q))+r*q*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v))
    P,F=sc.griglia(R,True); return pezzo(nodo,mat,P,F if (cu.normali(P,F)@n).sum()>0 else F[:,::-1])
def solido(nodo,mat,rett,sm=.004,seg=2,rot=None,pos=(0,0,0)):
    """scatola smussata: (x0,y0,z0,x1,y1,z1)"""
    a=np.array(rett[:3],float); b=np.array(rett[3:],float); m=bpy.data.meshes.new(mat); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); [setattr(v,'co',((v.co.x+.5)*(b[0]-a[0])+a[0],(v.co.y+.5)*(b[1]-a[1])+a[1],(v.co.z+.5)*(b[2]-a[2])+a[2])) for v in bm.verts]
    if sm: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=sm,segments=seg,profile=.6,affect='EDGES')
    bm.to_mesh(m); bm.free(); P=np.array([v.co[:] for v in m.vertices]); P=P@(np.asarray(rot).T if rot is not None else np.eye(3))+pos; [setattr(v,'co',p) for v,p in zip(m.vertices,P)]; m.uv_layers.new(name='uv'); m.materials.append(materiale(mat)); m.shade_smooth(); m.update(); o=bpy.data.objects.new(mat,m); bpy.context.scene.collection.objects.link(o); o['nodo']=nodo; return o
def tubo(nodo,mat,C_,r,k=8,passi=5): P,F,U=sc.tubo(sc.liscio(C_,passi) if passi>1 else np.asarray(C_,float),r,k); return pezzo(nodo,mat,P,F,U)
def tornio(nodo,mat,prof,asse=(0,0,1),pos=(0,0,0),k=32,U=False):
    """solido di rivoluzione dal profilo (raggio, quota); le facce guardano sempre fuori, da qualunque parte si percorra il profilo"""
    n=np.asarray(asse,float); n/=np.linalg.norm(n); u=np.cross(n,[0,1.,0]); u=u if np.linalg.norm(u)>.1 else np.cross(n,[1.,0,0]); u/=np.linalg.norm(u); v=np.cross(n,u); a=np.arange(k)/k*2*math.pi; R=[np.asarray(pos)+n*z+max(r,1e-5)*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v) for r,z in prof]; P,F=sc.griglia(R,True); z0=prof[0][1] if prof[0][0]<1e-4 else prof[-1][1] if prof[-1][0]<1e-4 else sum(z for _,z in prof)/len(prof); Q_=P[F]; giu=(np.cross(Q_[:,2]-Q_[:,0],Q_[:,3]-Q_[:,1])*(Q_.mean(1)-np.asarray(pos)-n*z0)).sum()<0; s=np.r_[0,np.cumsum([math.hypot(prof[i+1][0]-prof[i][0],prof[i+1][1]-prof[i][1]) for i in range(len(prof)-1)])]; uv=np.stack([np.tile(a*max(r for r,_ in prof),len(prof)),np.repeat(s,k)],1); q=uv[F]; g=2*math.pi*max(r for r,_ in prof); st=STOFFE[mat][1] if mat in STOFFE else 1; q[:,:,0]=np.where(q[:,:,0].max(1,keepdims=True)-q[:,:,0]>g*.5,q[:,:,0]+g,q[:,:,0]); q[:,:,0]*=max(1,round(g/st))*st/g; F,q=(F[:,::-1],q[:,::-1]) if giu else (F,q); return pezzo(nodo,mat,P,F,q)
# ---------------------------------------------------------------- scarpe ai piedi
def ai_piedi(C,fai,rialzo=.0,tallone=.055):
    """fai(destra) -> pezzi della scarpa destra; li mette sotto le caviglie, specchiati per la sinistra"""
    out=[]
    for l in 'LR':
        a=C.osso(f'foot.{l}'); b=C.osso(f'toe2-1.{l}') if f'toe2-1.{l}' in C.B else C.osso(f'foot.{l}',True); d=(b-a)[:2]; d/=np.linalg.norm(d); s=-1 if l=='L' else 1; M=np.array([[d[1]*s,d[0],0],[-d[0]*s,d[1],0],[0,0,1]]); o=np.array([a[0]-d[0]*tallone,a[1]-d[1]*tallone,0]) # a sinistra guardando avanti = x negativo
        for m,P,F,U in fai:
            Q=P@M.T+o; U=None if U is None else np.asarray(U); G=F if s>0 else F[:,::-1]; V=U if U is None or U.ndim==2 or s>0 else U[:,::-1]; out.append(pezzo('gambe',m.rstrip('!'),Q,G,V,LIM.get(m.rstrip('!'))))
            if len(P)>250: C.scarpe.append((Q,G))
    return out
LIM={'pelo_b':700,'gomma_b':2200,'gomma_n':1700,'gomma_c':1500,'gomma_v':2600,'velluto_v':2000,'vernice_n':2000,'scamosciato':2300,'sci_b':2400,'bianco':1500,'nero':700,'rosso':700,'grigio':700,'laccio':160,'laccio_n':150,'oro':300}
def telecomando(C,scocca='nero',fronte='grigio',antenna=.42):
    """radio a due levette fra le mani"""
    a,b=C.osso('finger3-1.L'),C.osso('finger3-1.R'); c=(a+b)/2+[0,.012,.012]; r=np.array([[1,0,0],[0,math.cos(.42),-math.sin(.42)],[0,math.sin(.42),math.cos(.42)]]); q=lambda *v:c+np.array(v)@r.T; o=[solido('busto',scocca,(-.088,-.052,-.022,.088,.062,.020),.012,3,r,c),solido('busto',fronte,(-.066,-.040,.0195,.066,.030,.0225),.002,1,r,c)]
    for s in (-1,1): o.append(tornio('busto',scocca,[(0,0),(.0155,0),(.0165,.002),(.0110,.006),(0,.006)],r@[0,0,1.],q(s*.040,-.004,.0215),20)); o.append(tubo('busto','alu',[q(s*.040,-.004,.024),q(s*.043,-.001,.036),q(s*.045,.001,.046)],.0030,8,3)); o.append(tornio('busto',scocca,[(0,0),(.0052,0),(.0060,.003),(.0048,.0055),(0,.006)],r@[0,0,1.],q(s*.045,.001,.044),14))
    o+= [tubo('busto','alu',[q(0,.058,.008),q(.004,.10,.09),q(.010,.10+antenna*.25,.09+antenna*.9)],.0026,7,4),tornio('busto',scocca,[(0,-.02),(.008,-.02),(.008,.016),(.005,.022),(0,.022)],r@[0,.45,1.],q(0,.058,.010),14),tornio('busto','rosso',[(0,0),(.004,0),(.004,.003),(0,.0035)],r@[0,0,1.],q(0,.018,.0225),12)]; return o
# ================================================================ chi sono
def capelli_cuffia(C,mat,gonfia=.012,fronte=.55,nuca=.02,onda=.0025,freq=70,tri=2600):
    """calotta di capelli sulla nuca e la testa; fronte: dove comincia sulla fronte (0 mento, 1 cima)"""
    a_,b_,d_,w_=asse_testa(C); L_=np.linalg.norm(b_-a_); f=C.facce(C.body,lambda c:(c[:,2]>C.collo-.04)&(np.abs(c[:,0])<.12)); c=C.P[f].mean(1)-a_; h=c@d_/L_; dav=(c@w_)/.10; ok=((h>fronte)&(dav>.30))|((h>.40)&(dav<=.30)&(dav>-.12))|((dav<=-.12)&(h>nuca)); f=f[ok]; Q,G,_=cu.suddividi(C.P,f,2); E=cu.vicini(G,len(Q)); b=cu.bordi(G); d=np.full(len(Q),1.0); d[b]=0; d=cu.liscia(d,E,3); N=cu.normali(Q,G); a=np.arctan2(Q[:,0],(Q-a_)@w_); Q=Q+N*(gonfia*d+onda*np.sin(a*freq*.5+Q[:,2]*60)*d)[:,None]; return pezzo('busto',mat,Q,G,None,tri)
def occhiali(C,mat='nero',r=.021,lente='lente',tondi=True,su=0.0):
    e=[(C.P[np.unique(C.F[C.G==g])].max(0)+C.P[np.unique(C.F[C.G==g])].min(0))/2 for g in('helper-l-eye','helper-r-eye')]; d=C.osso('head',True)-C.osso('head'); d/=np.linalg.norm(d); fw=np.cross([1.,0,0],d); fw=fw if fw[1]>0 else -fw; fw/=np.linalg.norm(fw); o=[]; c=[q+fw*.024-d*.004+d*su for q in e]
    for q in c:
        n=fw; u=np.array([1.,0,0]); v=np.cross(n,u); a=np.arange(28)/28*2*math.pi; k=(np.cos(a)[:,None]*u*r*1.08+np.sin(a)[:,None]*v*r) if tondi else (np.sign(np.cos(a))*np.abs(np.cos(a))**.6)[:,None]*u*r*1.25+(np.sign(np.sin(a))*np.abs(np.sin(a))**.7)[:,None]*v*r*.82; P,F,U=sc.tubo(q+k,.0017,6,True); o.append(pezzo('busto',mat,P,F))
        if lente: P,F=sc.griglia([q+k*w for w in(.05,.5,.97)],True); o.append(pezzo('busto',lente,P,F))
    a,b=sorted(c,key=lambda q:q[0]); o.append(tubo('busto',mat,[a+[r*1.02,0,0],(a+b)/2+d*.004+fw*.003,b-[r*1.02,0,0]],.0016,6,5))
    for q,s in((a,-1),(b,1)): o.append(tubo('busto',mat,[q+[s*r*1.06,0,0],q+[s*(r*1.06+.012),0,0]-fw*.012,q+[s*(r*1.06+.014),0,0]-fw*.075-d*.002,q+[s*(r*1.06+.010),0,0]-fw*.098-d*.022],.0014,6,5))
    return o
def bottoni(Q,G,z,mat,r=.0062,x=0.0,nodo='busto',k=12):
    """bottoni sul davanti di un capo gia cucito"""
    t=cKDTree(Q[:,[0,2]]); N=cu.normali(Q,G); o=[]
    for h in z: i=t.query([x,h],40)[1]; i=i[Q[i,1]>np.median(Q[:,1])]; j=i[np.argmax(Q[i,1])] if len(i) else 0; o.append(tornio(nodo,mat,[(0,.0036),(r*.6,.0034),(r,.0024),(r,.0)],N[j],Q[j],k))
    return o
def stringa_giu(C): pass
def ines():
    """nonna: ciabatte scozzesi col pelo, calze pesanti, vestito a fiori, grembiule, golfino di lana, crocchia"""
    C=Corpo(dict(sesso='female',eta=.90,muscoli=.35,peso=.70,altezza=.22),dict(quota=1.2,avanti=2.7,testa=30,gambe=-2.5,schiena=7)); L,W=.262,.104; O=[]
    def ciabatta():
        q=sc.suola(L,W,[(.026,1.0),(.022,1.035),(.006,1.04),(0,1.0)],'gomma_c'); alto=lambda t:np.interp(t,[.40,.50,.62,.78,.92,1],[.074,.073,.064,.049,.034,.008]); p,_,R=sc.tomaia(L,W,.0255,alto,'tartan',1.0,2.2,None,n=34,m=33,t0=.40); q+=p; q.append(sc.rovescio(p[0],'pelo_b',.004)); q.append(sc.cresta(R[0],.0085,'pelo_b',9,ruvido=.55)); q=[x if not x[0].endswith('!') else ('pelo_b',x[1]+[0,0,.0015],x[2],x[3]) for x in q]; c=R[7][len(R[7])//2]; pon=[]; rr=np.random.default_rng(4) # il ponpon
        for i in range(60): d=rr.normal(size=3); d/=np.linalg.norm(d); d[2]=abs(d[2])*.8+.1; P,F,U=sc.tubo(np.array([c+[0,0,.004],c+[0,0,.004]+d*.013,c+[0,0,.003]+d*rr.uniform(.018,.023)]),[.0024,.0022,.0010],5); pon.append(('pelo_b',P,F,U))
        return q+pon
    O+=ai_piedi(C,ciabatta()); O.append(pelle(C,lambda c:c[:,2]<C.gin+.06,'calza','gambe',.0016,1,3000)); o,g=gonna(C,'fiori',C.vita+.01,.30,svaso=.085,aria=.022,tri=5200,cresci=.035); O.append(o)
    # il grembiule: la parte davanti del vestito, scostata
    Q,G,U,(n,m,a)=g; th=np.minimum(a,2*math.pi-a); k=(th[G[:,0]%m]<.86)&(G[:,0]//m<int(n*.80)); N=cu.normali(Q,G); E=cu.vicini(G,len(Q)); Q2=cu.liscia(Q,E,3)+cu.liscia(N,E,6)*.007; O.append(pezzo('gambe','quadretti',Q2,G[k],U[k],1700)); i=np.arange(m); r=2; cint=Q2[r*m+i]+N[r*m+i]*.001; P,F,_=sc.tubo(cint[::3],.0075,7,True); O.append(pezzo('gambe','bianco',P,F))
    o,h=maglia(C,'maglia_lilla',1.15,sotto=.075,polso=.03,tri=6200,cresci=.04,urti=[(g[0],g[1])]); O.append(o); O+=bottoni(*h,np.linspace(C.anca-.02,C.collo-.05,6),'bianco'); O+=mani(C,'pelle_v') if isinstance(mani(C,'pelle_v'),list) else [mani(C,'pelle_v')]; O+=testa(C,'pelle_v'); O.append(capelli_cuffia(C,'capelli_b',.013,.62,.10)); t=C.osso('head',True); O.append(tornio('busto','capelli_b',[(0,.030),(.018,.027),(.030,.014),(.033,0),(.028,-.014),(.016,-.022),(0,-.024)],(0,-.8,.6),C.osso('head')+[0,-.075,.135],26)); O+=occhiali(C,'oro',.019,None); O+=telecomando(C,'bianco','rosso',.36); return C,O
def asse_testa(C): a=C.osso('head'); b=C.osso('head',True); d=(b-a)/np.linalg.norm(b-a); fw=np.cross([1.,0,0],d); fw=fw if fw[1]>0 else -fw; return a,b,d,fw/np.linalg.norm(fw)
def sul_capo(C,mat,prof,su=0.0,avanti=.012,lungo=1.20,k=36,inclina=0,onda=None):
    """cappello tornito attorno all'asse della testa; prof: (raggio, altezza dalla cima)"""
    a,b,d,fw=asse_testa(C); r=corpo.rot([1.,0,0],inclina); d=r@d; fw=r@fw; o=tornio('busto',mat,prof,d,b+d*su+fw*avanti,k); m=o.data; P=np.array([v.co[:] for v in m.vertices]); q=P-(b+d*su+fw*avanti); f=(q@fw); P=P+np.outer(f*(lungo-1),fw)
    if onda: th=np.arctan2(q[:,0],q@fw); rr=np.hypot(q[:,0],q@fw); P=P+np.outer(onda(th,rr),d)
    m.vertices.foreach_set('co',P.ravel()); m.update(); return o
def davanti(Q,G,pts,dietro=False):
    """punti (x, z) riportati sulla stoffa, davanti o dietro: posizione e normale"""
    N=cu.liscia(cu.normali(Q,G),cu.vicini(G,len(Q)),2); N/=np.linalg.norm(N,axis=1,keepdims=True); ym=np.median(Q[:,1]); t=cKDTree(Q[:,[0,2]]); P=[];M=[]
    for x,z in pts:
        i=t.query([x,z],60)[1]; j=i[(N[i,1]<-.05) if dietro else (N[i,1]>.05)]; j=j if len(j) else i; w=np.linalg.norm(Q[j][:,[0,2]]-[x,z],axis=1); o=np.argsort(w)[:12]; y=Q[j[o],1]; k=o[(y>y.max()-.03) if not dietro else (y<y.min()+.03)][:5]; e=1/(w[k]+.004); P.append((Q[j[k]]*e[:,None]).sum(0)/e.sum()); n=(N[j[k]]*e[:,None]).sum(0); M.append(n/np.linalg.norm(n))
    return np.array(P),np.array(M)
def fascia(nodo,mat,Q,G,pts,largo,alza=.003,dietro=False,passi=5,spesso=.0016):
    """striscia piatta appoggiata sulla stoffa lungo un percorso (x, z)"""
    pts=sc.liscio(np.c_[np.asarray(pts,float),np.zeros(len(pts))],passi)[:,:2]; P,N=davanti(Q,G,pts,dietro); E=np.array([[i,i+1] for i in range(len(P)-1)]); P=cu.liscia(P,E,8,fissi=[0,len(P)-1]); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); L=np.cross(N,T); L/=np.linalg.norm(L,axis=1,keepdims=True); R=[]; l=largo/2
    for k,h in ((-1,0),(-1,1),(-.5,1.25),(0,1.3),(.5,1.25),(1,1),(1,0)): R.append(P+L*l*k+N*(alza+spesso*h))
    P2,F=sc.griglia(R); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; U=np.stack([np.repeat(np.array([-1,-1,-.5,0,.5,1,1])*l,len(P)),np.tile(s,7)],1); return pezzo(nodo,mat,P2,F,U)
def colletto(C,mat,alto=.036,largo=.0,apri=.35,piega=True,r=1.0,nodo='busto',giu=.030,z=None):
    """colletto attorno al collo; apri: mezzo angolo aperto davanti"""
    a=C.osso('neck01'); b=C.osso('neck02'); d=np.array([0,b[1]-a[1],b[2]-a[2]]); d/=np.linalg.norm(d); c=np.array([0,a[1]+.006,(z or C.collo+.035)]); u=np.array([1.,0,0]); v=np.cross(d,u); v=v if v[1]>0 else -v; th=np.linspace(apri,2*math.pi-apri,41); R=[]; S=[(0,0),(.001,alto*.5),(.004,alto)]+([(.012,alto*1.03),(.022,alto*.7),(.029,alto-giu-.012)] if piega else [(.010+largo,alto*1.5)])
    for e,h in S: R.append(np.array([c+d*(h-.010*math.cos(t))+(u*math.sin(t)*(.062*r+e)+v*math.cos(t)*(.066*r+e)) for t in th]))
    P,F=sc.griglia(R); U=np.stack([np.tile(th*.065,len(S)),np.repeat(np.r_[0,np.cumsum([math.hypot(S[i+1][0]-S[i][0],S[i+1][1]-S[i][1]) for i in range(len(S)-1)])],len(th))],1); return pezzo(nodo,mat,P,F,U)
def copri(Q,G,cond,alza=.006,sm=6,orli=14):
    """un capo sopra un altro: la stessa stoffa scostata, tagliata dove serve e con gli orli lisci"""
    c=Q[G].mean(1); N=cu.normali(Q,G); E=cu.vicini(G,len(Q)); P=cu.liscia(Q,E,sm)+cu.liscia(N,E,6)*alza; H=G[cond(c)]; e=np.concatenate([np.stack([H[:,i],H[:,(i+1)%4]],1) for i in range(4)]); s=np.sort(e,1); u,k=np.unique(s,axis=0,return_counts=True); b=u[k==1]; L=cu.liscia(P,b,orli) if len(b) else P; m=np.unique(b); P2=P.copy(); P2[m]=L[m]; f=np.ones(len(P),bool); f[np.setdiff1d(np.unique(H),m)]=False; P2=cu.liscia(P2,cu.vicini(H,len(P)),2,fissi=np.flatnonzero(f)); return P2,H
def cintura(nodo,mat,Q,z0,z1,centro,rmax,alza=.004,n=72,sm=3,apri=0.0,spesso=.0016,meta=0):
    """striscia tutto attorno a una gamba o al busto, a filo della stoffa piu sporgente; apri: mezzo angolo libero davanti"""
    p=Q[(Q[:,2]>z0-.012)&(Q[:,2]<z1+.012)]; d=p[:,:2]-np.asarray(centro)[:2]; r=np.hypot(d[:,0],d[:,1]); k=r<rmax; p=p[k]; d=d[k]; r=r[k]; a=np.arctan2(d[:,0],d[:,1]); th=np.linspace(-math.pi+meta,math.pi+meta,n,endpoint=False) if not apri else np.linspace(apri,2*math.pi-apri,n); RR=[]
    for t in th: e=np.abs((a-t+math.pi)%(2*math.pi)-math.pi); w=e<.16; RR.append(r[w].max() if w.any() else np.nan)
    RR=np.array(RR); ok=~np.isnan(RR); RR=np.interp(np.arange(n),np.flatnonzero(ok),RR[ok]); 
    for _ in range(sm): RR=np.maximum(RR,(np.roll(RR,1)+np.roll(RR,-1))/2) if not apri else np.convolve(np.r_[RR[:1],RR,RR[-1:]],[.25,.5,.25],'valid')
    L=[np.stack([centro[0]+np.sin(th)*(RR+h),centro[1]+np.cos(th)*(RR+h),np.full(n,z)],1) for z,h in ((z0,0),(z0,alza+spesso*.6),(z0*.75+z1*.25,alza+spesso),(z0*.25+z1*.75,alza+spesso),(z1,alza+spesso*.6),(z1,0))]; P,F=sc.griglia(L,not apri); c=np.array([centro[0],centro[1],0]); nn=cu.normali(P,F); e=P-c; e[:,2]=0; F=F if (nn*e).sum()>0 else F[:,::-1]; return pezzo(nodo,mat,P,F)
def baffi(C,mat,largo=.034,k=1.0,giu=.012):
    a,b,d,fw=asse_testa(C); e=[(C.P[np.unique(C.F[C.G==g])].max(0)+C.P[np.unique(C.F[C.G==g])].min(0))/2 for g in('helper-l-eye','helper-r-eye')]; m=(e[0]+e[1])/2; t=C.P[np.unique(C.body)]; q=t[(np.abs(t[:,0])<.006)&(np.abs((t-m)@d+.052)<.007)]; p=m-d*.052+fw*(((q-m)@fw).max()-.002); o=[]
    for s in(-1,1): o.append(tubo('busto',mat,[p+fw*.001,p+[s*largo*.45,0,0]-d*.002+fw*.002,p+[s*largo,0,0]-d*giu-fw*.010,p+[s*largo*1.15,0,0]-d*(giu*1.9)-fw*.017],[.0045*k]*8+[.0060*k]*4+[.0035*k]*3+[.0010] if False else .0052*k,8,5))
    return o
def sopracciglia(C,mat,r=.0026):
    a,b,d,fw=asse_testa(C); o=[]
    for g in('helper-l-eye','helper-r-eye'): q=C.P[np.unique(C.F[C.G==g])]; c=(q.max(0)+q.min(0))/2; s=np.sign(c[0]); o.append(tubo('busto',mat,[c+d*.019+fw*.017+[-s*.013,0,0],c+d*.0235+fw*.0165,c+d*.019+fw*.010+[s*.017,0,0]],r,6,5))
    return o
def capelli_corti(C,mat,fronte=.66,nuca=.03,gonfia=.007): return capelli_cuffia(C,mat,gonfia,fronte,nuca,.0010,110,2200)
def caviglia(C,mat,fino,gonfia=.0012,da=.022,tri=1500):
    """tallone e collo del piede, senza la parte davanti che sta dentro la scarpa"""
    a={l:(C.osso(f'foot.{l}'),C.osso(f'toe2-1.{l}')) for l in 'LR'}
    def ok(c):
        k=np.zeros(len(c),bool)
        for l,(p,q) in a.items(): d=(q-p)[:2]; d=d/np.linalg.norm(d); s=(c[:,:2]-p[:2])@d; k|=((c[:,0]<0)==(p[0]<0))&((s<.030)|(c[:,2]>.105))
        return k&(c[:,2]<fino)&(c[:,2]>da)
    return pelle(C,ok,mat,'gambe',gonfia,1,tri)
def guanti(C,mat,polsino=True,gonfia=.0022,tri=3600):
    o=[mani(C,mat,gonfia,tri,.05)]
    if polsino:
        for l in 'LR': a=C.osso(f'wrist.{l}'); b=C.osso(f'lowerarm01.{l}'); d=(b-a)/np.linalg.norm(b-a); o.append(tornio('busto',mat,[(.0300,-.012),(.0345,-.004),(.0360,.010),(.0375,.030),(.0350,.031)],d,a+d*.022,22))
    return o
# ---------------------------------------------------------------- scarpe di ognuno
def suola_alta(L,W,h,mat,denti=0,k=1.03,tacco=None): return sc.suola(L,W,[(h,1.0),(h*.86,k),(h*.22,k+.005),(0,.985)],mat,denti=denti,tacco=tacco)
def zoccolo():
    L,W=.285,.110; q=suola_alta(L,W,.034,'gomma_b'); alto=lambda t:np.interp(t,[.34,.45,.60,.78,.92,1],[.070,.072,.064,.050,.036,.010]); p,_,R=sc.tomaia(L,W,.0335,alto,'gomma_b',1.0,2.5,None,n=30,m=33,t0=.36); q+=p; q.append(sc.rovescio(p[0],'grigio',.004)); q.append(sc.cresta(R[0],.0042,'gomma_b',8))
    for i in (9,13,17):
        for j in (11,14,18,21):
            c=R[i][j]; n=np.cross(R[i][j+1]-R[i][j-1],R[i+1][j]-R[i-1][j]); n=n/np.linalg.norm(n); n=n if n[2]>0 else -n; u=np.cross(n,[0,1.,0]); u/=np.linalg.norm(u); v=np.cross(n,u); a=np.arange(10)/10*2*math.pi; P,F=sc.griglia([c+n*.0008+r*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v) for r in(.0001,.0042)],True); q.append(('nero',P,F,P[:,:2]))
    a,b,y=sc.bordo(np.array([.36,.24,.12,.03]),L,W); C_=np.r_[np.c_[b,y,[.062,.070,.076,.078]],np.c_[a,y,[.062,.070,.076,.078]][::-1]]; P,F,U=sc.tubo(sc.liscio(C_,6),.0050,8); q.append(('gomma_b',P*[1,1,1],F,U)); return q
def mocassino():
    L,W=.285,.100; q=sc.suola(L,W,[(.018,1.0),(.012,1.03),(.011,1.03),(0,1.0)],'nero',tacco=(.26,.010)); alto=lambda t:np.interp(t,[0,.05,.20,.36,.50,.65,.80,.93,1],[.040,.062,.066,.078,.070,.056,.043,.028,.006]); taglio=lambda t:np.interp(t,[0,.05,.10,.30,.46,.52,.55,1],[.2,.2,.054,.044,.052,.066,.2,.2]) if t>.06 else .055; p,o,R=sc.tomaia(L,W,.0175,alto,'velluto_v',.985,2.2,taglio,n=54,m=35); q+=p; q.append(sc.rovescio(p[0],'rosso',.003)); q.append(sc.cresta(o,.0026,'nero',7)); i=31
    a,b=R[i][11],R[i][23]; m=R[i][17]; q+= [('oro',*sc.tubo(sc.liscio([a+[0,0,.002],(a+m)/2+[0,0,.0075],m+[0,0,.0045],(b+m)/2+[0,0,.0075],b+[0,0,.002]],6),.0022,8))]; q+=[('oro',*sc.tubo([c+[0,.008*math.sin(w),.004+.008*math.cos(w)] for w in np.linspace(0,2*math.pi,14)[:-1]],.0018,6,True)) for c in(a,b)]; return q
def stivale(H=.37):
    L,W=.300,.112; q=suola_alta(L,W,.026,'gomma_v',denti=1); p,R=sc.calzino(L,W,.026,H,'gomma_v',.004,1.15,onda=lambda s,i:.0012*math.sin(i*1.9)*(s>.55)); q.append(p); q.append(sc.rovescio(p,'nero',.004)); q.append(sc.anello(R[-1],'gomma_v',.0050)); q.append(sc.anello(R[-3]*[1.02,1,1],'gomma_v',.0022)); m=R[27]; q.append(sc.anello(np.maximum(R[7],[-9,-9,.028]),'gomma_v',.0022)); return q
def scarpone():
    L,W=.305,.116; q=suola_alta(L,W,.034,'gomma_n',denti=1); p,R=sc.calzino(L,W,.033,.172,'scamosciato',.005,1.0); q.append(p); q.append(sc.rovescio(p,'nero',.004)); q.append(sc.anello(R[-1],'nero',.0085)); 
    cap,_=sc.calzino(L,W*1.03,.033,.172,'cuoio_l',.0068,1.0,fino=.0555); q.append(('grigio',cap[1],cap[2],cap[3])); RR=np.array([np.roll(r,-0,0) for r in R]); K=np.array([[RR[i][(8+j-9)%30] for j in range(19)] for i in range(len(RR))]); q+=sc.lacci(K[::-1],[4,8,12,16,20],'laccio',.0021,.0025); return q
def doposci():
    L,W=.310,.125; q=suola_alta(L,W,.036,'gomma_n',denti=1,k=1.05); p,R=sc.calzino(L,W,.034,.33,'sci_b',.021,.9,onda=lambda s,i:.006*abs(math.sin(i*.62))*(s>.35)); q.append(p); q.append(sc.rovescio(p,'nero',.003)); P,F,U=sc.tubo(R[-1],.017,10,True); r=np.random.default_rng(3); q.append(('pelo_b',P+r.normal(0,.0035,P.shape),F,U)); 
    for i in(30,38,46):
        if i<len(R): q.append(sc.anello(R[i]+(R[i]-R[i].mean(0))*.03,'rosso',.0040))
    q.append(sc.anello(np.maximum(R[9]+(R[9]-R[9].mean(0))*.01,[-9,-9,.038]),'rosso',.0035)); return q
def francesina():
    L,W=.300,.098; q=sc.suola(L,W,[(.026,1.0),(.020,1.035),(.019,1.035),(0,1.0)],'nero',tacco=(.26,.017)); alto=lambda t:np.interp(t,[0,.05,.20,.36,.50,.65,.80,.93,1],[.050,.072,.086,.094,.078,.056,.040,.026,.006]); taglio=lambda t:.066 if t<.34 else .2; p,o,R=sc.tomaia(L,W,.0255,alto,'vernice_n',.985,2.15,taglio,n=54,m=35); q+=p; q.append(sc.rovescio(p[0],'nero',.003)); q.append(sc.cresta(o,.0026,'nero',7)); q+=sc.lacci(R,[31,28,25,22],'laccio_n',.0014,.0012,False); return q
def scarpa_ginnica(colore='bianco',riga='rosso'):
    L,W=.300,.108; q=suola_alta(L,W,.032,'gomma_b',k=1.045); q+=sc.suola(L*1.0,W*1.004,[(.016,1.05),(.0155,1.056),(.0125,1.056),(.012,1.05)],riga,sotto=False)[:1]; alto=lambda t:np.interp(t,[0,.05,.20,.36,.50,.65,.80,.93,1],[.050,.072,.085,.094,.080,.060,.046,.031,.008]); taglio=lambda t:.062 if t<.33 else .2; p,o,R=sc.tomaia(L,W,.031,alto,colore,.985,2.35,taglio,n=54,m=35); q+=p; q.append(sc.rovescio(p[0],'grigio',.004)); q.append(sc.cresta(o,.0075,riga,9)); q+=sc.lacci(R,[34,31,28,25,22],'laccio',.0021,.0022)
    a,b=np.array(R[40:52]),None; P,F=sc.griglia([r+(r-r.mean(0))*.018 for r in R[42:]]); q.append(('gomma_b',P,F[:,::-1],P[:,:2])); return q
# ================================================================ i sette, e chi gioca
def viktor():
    """ingegnere: camice da laboratorio aperto, pantaloni scuri, zoccoli bianchi, guanti blu, occhiali quadri, capelli corti grigi"""
    C=Corpo(dict(sesso='male',eta=.66,muscoli=.38,peso=.30,altezza=.68),dict(testa=26,gambe=-4,schiena=2)); O=ai_piedi(C,zoccolo(),tallone=.060); O.append(caviglia(C,'grigio',.20)); o,pt=pantaloni(C,'lana_nera',.85,orlo=.074,tri=5200,urti=()); O.append(o)
    o,g=gonna(C,'camice',C.vita+.07,.46,svaso=.075,aria=.034,apri=.13,tri=5200,cresci=.02,piega=1.6,massa=.35,urti=[(pt[0],pt[1])]); O.append(o); o,h=maglia(C,'camice',1.35,sotto=-.09,polso=.02,tri=6200,cresci=.03,piega=1.4,urti=[]); O.append(o)
    O.append(colletto(C,'camice',.040,apri=.42,giu=.034)); O+=[fascia('busto','camice',*h,[(s*.055,C.collo+.01),(s*.052,C.collo-.06),(s*.034,C.collo-.13),(s*.010,C.collo-.21)],.058,.004) for s in(-1,1)]; O+=bottoni(*h,[C.collo-.26,C.collo-.36,C.collo-.46],'grigio',.0072)
    P,N=davanti(*h,[(-.085,C.spalla-.10)]); O+=[tubo('busto',m,[P[0]+N[0]*.008+[x,0,-.05],P[0]+N[0]*.008+[x,0,.022]],.0045,8,1) for m,x in(('rosso',-.018),('blu',-.004),('nero',.010))]; O.append(fascia('busto','camice',*h,[(-.128,C.spalla-.115),(-.045,C.spalla-.115)],.085,.006)) if 0 else None
    O=[o for o in O if o]; O+=guanti(C,'nitrile'); O+=testa(C,'pelle'); O.append(capelli_corti(C,'capelli_g',.80,.05)); O+=sopracciglia(C,'capelli_g'); O+=occhiali(C,'nero',.021,None,False); O+=telecomando(C,'nero','alu',.50); return C,O
def gianfranco():
    """playboy: vestaglia di damasco col collo di raso, pigiama chiaro, mocassini di velluto col morsetto d'oro, occhiali da sole"""
    C=Corpo(dict(sesso='male',eta=.60,muscoli=.55,peso=.50,altezza=.60),dict(testa=24,gambe=-3)); O=ai_piedi(C,mocassino(),tallone=.058); O.append(caviglia(C,'pelle_s',.20)); o,pt=pantaloni(C,'righe',1.10,orlo=.066,tri=5600,urti=()); O.append(o)
    o,g=gonna(C,'damasco',C.vita+.05,.33,svaso=.080,aria=.032,apri=.16,tri=5600,cresci=.03,piega=.7,urti=[(pt[0],pt[1])]); O.append(o); o,h=maglia(C,'damasco',1.3,sotto=-.07,polso=.03,tri=6200,cresci=.04,piega=.7); O.append(o)
    Q,G,U,(n,m,a)=g; i=np.arange(m); O.append(pezzo('gambe','raso',*[x for x in sc.tubo(Q[3*m+i][::2]*[1,1,1]+cu.normali(Q,G)[3*m+i][::2]*.004,.013,8)[:2]])); y=Q[3*m:4*m,1].max()+.012; z=C.vita-.02
    O+=[tubo('gambe','raso',P,r,8,6) for P,r in(([[-.012,y,z],[.0,y+.014,z+.004],[.012,y,z]],.014),([[0,y+.004,z],[.020,y+.012,z-.07],[.034,y+.012,z-.17],[.030,y+.016,z-.27]],.0085),([[0,y+.004,z],[-.016,y+.012,z-.06],[-.026,y+.010,z-.15],[-.032,y+.016,z-.22]],.0085))]
    O+=[fascia('busto','raso',*h,[(s*.062,C.collo+.030),(s*.066,C.collo-.03),(s*.050,C.collo-.12),(s*.018,C.collo-.24),(-s*.010,C.collo-.36)],.070,.0045+.002*(s>0)) for s in(-1,1)]; O.append(colletto(C,'raso',.040,apri=.55,giu=.036,r=1.05)); O.append(tornio('busto','righe',[(.058,-.02),(.064,0),(.060,.022),(.050,.034)],(0,.25,1),C.osso('neck01')+[0,.010,.020],28))
    O+=[mani(C,'pelle_s')]; W_=C.osso('finger4-1.R'); W2=C.osso('finger4-2.R'); O.append(tornio('busto','oro',[(.0098,-.003),(.0112,0),(.0098,.003)],W2-W_,(W_*.45+W2*.55),16)); O+=testa(C,'pelle_s'); O.append(capelli_cuffia(C,'capelli_n',.012,.66,.02,.0022,46,2400)); O+=sopracciglia(C,'capelli_n',.0030); O+=baffi(C,'capelli_n',.026,.62,.006); O+=occhiali(C,'oro',.024,'lente',False); O+=telecomando(C,'oro','nero',.40); return C,O
def armando():
    """contadino: stivali di gomma, velluto a coste, camicia di flanella, bretelle, cappello di paglia, baffoni"""
    C=Corpo(dict(sesso='male',eta=.80,muscoli=.60,peso=.72,altezza=.38),dict(testa=24,gambe=-2,schiena=5,avanti=3.25)); O=ai_piedi(C,stivale(),tallone=.062); o,pt=pantaloni(C,'coste',1.25,dentro=.30,tri=5200,cresci=.07,piega=1.0); O.append(o)
    o,h=maglia(C,'flanella',1.2,sotto=-.055,polso=.075,tri=6400,cresci=.045,urti=[(pt[0],pt[1])]); O.append(o); O.append(colletto(C,'flanella',.036,apri=.30)); O+=bottoni(*h,np.linspace(C.anca+.10,C.collo-.05,6),'bianco',.0055); z=C.anca+.07
    O+=[fascia('busto','cuoio_l',*h,[(s*.105,z),(s*.100,C.spalla-.25),(s*.092,C.spalla-.10),(s*.080,C.spalla+.035)],.034,.004) for s in(-1,1)]; O+=[fascia('busto','cuoio_l',*h,[(s*.020,z+.02),(s*.030,C.spalla-.28),(s*.062,C.spalla-.10),(s*.080,C.spalla+.035)],.034,.004,dietro=True) for s in(-1,1)]; O+=[tornio('busto','ottone',[(0,.004),(.010,.0035),(.012,0)],n,p+n*.004,14) for p,n in zip(*davanti(*h,[(-.104,z+.05),(.104,z+.05)]))]
    O+=[mani(C,'pelle_s')]; O+=testa(C,'pelle_s'); O.append(capelli_corti(C,'capelli_b',.90,.08)); O+=sopracciglia(C,'capelli_b',.0042); O+=baffi(C,'capelli_b',.040,1.25,.014)
    O.append(sul_capo(C,'paglia',[(0,.035),(.045,.034),(.070,.024),(.079,.004),(.083,-.030),(.086,-.052),(.100,-.058),(.140,-.060),(.185,-.052),(.200,-.044),(.199,-.049),(.183,-.058),(.140,-.066),(.090,-.062)],.0,.006,1.14,40,-4,lambda a,r:.010*np.cos(2*a)*(r/.2)**2)); O.append(sul_capo(C,'cuoio_l',[(.0835,-.030),(.0870,-.0305),(.0895,-.052),(.0860,-.053)],.0,.006,1.14,40,-4)); O+=telecomando(C,'verdone','bianco',.46); return C,O
def oscar():
    """capocantiere: scarponi, pantaloni di tela con le ginocchiere, felpa, gilet arancione con le strisce, guanti, casco"""
    C=Corpo(dict(sesso='male',eta=.68,muscoli=.68,peso=.74,altezza=.50),dict(testa=25,gambe=-1,avanti=3.3,largo=1.0)); O=ai_piedi(C,scarpone(),tallone=.062); o,pt=pantaloni(C,'tela',1.15,orlo=.095,tri=6000,cresci=.055,piega=1.2,urti=()); O.append(o); z=C.gin+.01
    for s in(-1,1): x=C.osso('lowerleg01.L')[0]*(-s); O.append(fascia('gambe','grigio',*pt,[(x,z+.080),(x,z+.03),(x,z-.03),(x,z-.085)],.112,.009,spesso=.006)); l='L' if s>0 else 'R'; k=C.osso(f'lowerleg01.{l}')*.45+C.osso(f'foot.{l}')*.55; O.append(cintura('gambe','catari',pt[0],k[2]-.005,k[2]+.040,k,.17))
    o,h=maglia(C,'felpa',1.35,sotto=.03,polso=.03,tri=6000,cresci=.04,urti=[(pt[0],pt[1])]); O.append(o); ar=np.abs(h[0][h[1]].mean(1)[:,0]); Q,G=copri(*h,lambda c:(np.abs(c[:,0])<.185-.0*c[:,2])&(c[:,2]>C.anca-.005)&(c[:,2]<C.spalla+.075)&~((np.abs(c[:,0])<.012)&(c[:,1]>0.02))&~((np.abs(c[:,0])<.075)&(c[:,2]>C.collo-.035))&(((c[:,1]-.02)**2+c[:,0]**2)<.22**2),.010,8); sb=~((np.abs(Q[G].mean(1)[:,1])<.0)); O.append(pezzo('busto','gilet',Q,G,None,3400))
    for k in(.085,.20): O.append(cintura('busto','catari',Q[np.unique(G)],C.anca+k,C.anca+k+.042,[0,C.osso('spine03')[1]+.01],.26,.004,96,3,.10))
    O+=[fascia('busto','catari',Q,G,[(s*.095,C.anca+.235),(s*.097,C.spalla-.12),(s*.094,C.spalla-.02),(s*.088,C.spalla+.045)],.042,.008) for s in(-1,1)]; O+=[fascia('busto','catari',Q,G,[(s*.095,C.anca+.235),(s*.097,C.spalla-.12),(s*.094,C.spalla-.02),(s*.088,C.spalla+.045)],.042,.008,dietro=True) for s in(-1,1)]
    O.append(solido('gambe','casco',(-.030,-.018,-.036,.030,.018,.036),.008,3,None,(.155,.06,C.anca+.02))); O+=guanti(C,'guanto_l'); O+=testa(C,'pelle'); O.append(capelli_corti(C,'capelli_n',.92,.06,.005)); O+=sopracciglia(C,'capelli_n',.0036); O+=baffi(C,'capelli_n',.034,1.0,.016)
    O.append(sul_capo(C,'casco',[(0,.040),(.030,.039),(.060,.028),(.084,.004),(.098,-.030),(.104,-.062),(.112,-.066),(.111,-.071),(.100,-.069)],.0,.004,1.18,40,-6)); a,b,d,fw=asse_testa(C); r=corpo.rot([1.,0,0],-6); d=r@d; fw=r@fw; c=b+fw*.004; P=[]
    for q in(0,.35,.7,1): P.append(np.array([c-d*(.066+.012*q)+(np.array([1.,0,0])*math.sin(t)*.108*(1-.05*q)+fw*math.cos(t)*.104*1.18)+fw*(.052*q)*max(0,math.cos(t*1.15)) for t in np.linspace(-1.15,1.15,25)]))
    P2,F=sc.griglia(P); O.append(pezzo('busto','casco',np.r_[P2,P2-d*.003],np.r_[F[:,::-1],F+len(P2)])); O.append(sul_capo(C,'casco',[(.010,.043),(.012,.040)],.0,.004,9.0,16,-6)) if 0 else None; O=[o for o in O if o]; O+=telecomando(C,'casco','nero',.44); return C,O
def greta():
    """ex sciatrice: doposci imbottiti, pantaloni da neve, maglione norvegese, fascia e maschera sulla fronte, treccia"""
    C=Corpo(dict(sesso='female',eta=.58,muscoli=.68,peso=.40,altezza=.66),dict(testa=24,gambe=-1.5)); O=ai_piedi(C,doposci(),tallone=.070); o,pt=pantaloni(C,'sci',1.05,dentro=.27,tri=5200,cresci=.05,piega=1.2); O.append(o); o,h=maglia(C,'nordica',1.35,sotto=.05,polso=.015,tri=6600,cresci=.04,urti=[(pt[0],pt[1])]); O.append(o)
    O.append(tornio('busto','nordica',[(.055,-.030),(.060,0),(.058,.040),(.066,.050),(.071,.030),(.074,.004)],(0,.22,1),C.osso('neck01')+[0,.012,.022],30)); O+=guanti(C,'guanto_b',True,.004); O+=testa(C,'pelle'); O.append(capelli_cuffia(C,'capelli_o',.012,.64,.03,.0018,80,2400)); O+=sopracciglia(C,'capelli_o'); a,b,d,fw=asse_testa(C); c=a+(b-a)*.62+fw*.012; x=np.array([1.,0,0]); th=np.arange(40)/40*2*math.pi; rg=lambda e,h_:c+d*h_+(np.sin(th)[:,None]*x*(.081+e)+np.cos(th)[:,None]*fw*(.101+e))
    P,F=sc.griglia([rg(.0,-.022),rg(.008,-.020),rg(.010,0),rg(.008,.026),rg(.0,.028)],True); O.append(pezzo('busto','rosso',P,F)); t=np.linspace(-1.05,1.05,25); c2=c+d*.030; R=[np.array([c2+d*h_*(1-.35*(abs(q)/1.05)**4)+x*math.sin(q)*(.088+e)+fw*math.cos(q)*(.108+e) for q in t]) for e,h_ in((.0,-.030),(.022,-.027),(.026,0),(.022,.029),(.0,.032))]; P,F=sc.griglia(R); O.append(pezzo('busto','lente',P,F[:,::-1])); O+=[tubo('busto','bianco',R[k],.0042,7,1) for k in(1,3)]
    n=C.osso('head')+[0,-.085,.05]; T=sc.liscio([n,n+[.02,-.045,-.07],n+[.045,-.060,-.17],n+[.050,-.055,-.27],n+[.050,-.050,-.36]],10); s=np.linspace(0,1,len(T)); 
    for k in range(3): f=k*2*math.pi/3; q=T+np.c_[np.cos(s*26+f)*.011*(1-.3*s),np.sin(s*52+2*f)*.0055,np.zeros(len(s))]; P,F,U=sc.tubo(q,.0105*(1-.35*s),8); O.append(pezzo('busto','capelli_o',P,F))
    O.append(tornio('busto','rosso',[(.013,-.010),(.0155,0),(.013,.010)],(0,.1,1),T[-6],14)); O+=telecomando(C,'bianco','sci_b',.42); return C,O
def custode():
    """il custode: finanziera lunga, colletto alto, guanti bianchi, scarpe lucidissime, cilindro, chiavi. Sotto il cilindro non c'e che buio"""
    C=Corpo(dict(sesso='male',eta=.75,muscoli=.40,peso=.22,altezza=.86),dict(testa=22,gambe=-5,schiena=0,avanti=2.9)); O=ai_piedi(C,francesina(),tallone=.060); O.append(caviglia(C,'nero',.22)); o,pt=pantaloni(C,'raso',.80,orlo=.070,tri=4800,cresci=.03,urti=(),piega=.9); O.append(o)
    o,g=gonna(C,'mantello',C.vita+.06,.30,svaso=.13,aria=.032,apri=.24,tri=5600,cresci=.02,piega=1.1,massa=.40,urti=[(pt[0],pt[1])]); O.append(o); o,h=maglia(C,'mantello',1.2,sotto=-.09,polso=.02,tri=6000,cresci=.025,piega=1.2); O.append(o); O+=[fascia('busto','raso',*h,[(s*.060,C.collo+.030),(s*.068,C.collo-.04),(s*.052,C.collo-.14),(s*.016,C.collo-.26)],.074,.0045) for s in(-1,1)]; O+=bottoni(*h,[C.collo-.30,C.collo-.38,C.collo-.46],'ottone',.0085)
    O.append(colletto(C,'mantello',.095,largo=.030,apri=.62,piega=False,r=1.22,z=C.collo+.020)); O.append(colletto(C,'bianco',.052,apri=.22,piega=False,r=.98)); Q,G,U,(n,m,a)=g; y=Q[2*m:3*m,1].max(); p=np.array([.13,y-.045,C.vita-.03]); O.append(tornio('gambe','ottone',[(.030,-.0025),(.033,0),(.030,.0025),(.027,0),(.030,-.0025)],(1,.4,0),p-[0,0,.03],28)); r=random.Random(4)
    for k in range(5): e=math.radians(-90+(k-2)*17); q=p-[0,0,.03]+np.array([0,math.cos(e)*.031,math.sin(e)*.031]); v=np.array([(k-2)*.008,(k-2)*.006,-1.]); v/=np.linalg.norm(v); L=.062+.012*(k%3); O.append(tubo('gambe','ottone',[q,q+v*L],.0028,7,1)); O.append(tornio('gambe','ottone',[(.0085,-.0018),(.0105,0),(.0085,.0018),(.0065,0),(.0085,-.0018)],(1,.2*k,0),q+v*.006,14)); O.append(solido('gambe','ottone',(-.002,0,-.006,.002,.012,.006),0,1,None,q+v*(L-.008)))
    O+=guanti(C,'guanto_b'); O+=testa(C,'buio',occhi=False,tri=2600); O.append(sul_capo(C,'raso',[(0,.150),(.070,.150),(.083,.148),(.082,.120),(.0785,.060),(.0790,.0),(.0830,-.034),(.105,-.040),(.128,-.034),(.131,-.026),(.133,-.030),(.129,-.041),(.105,-.048),(.080,-.044)],.0,.004,1.16,44,-3)); O.append(sul_capo(C,'rosso_c',[(.0800,-.004),(.0818,-.004),(.0850,-.034),(.0830,-.034)],.0,.004,1.16,44,-3)); O+=telecomando(C,'nero','ottone',.52); return C,O
def io():
    """chi gioca: scarpe da ginnastica, jeans col risvolto, felpa col cappuccio, berretto"""
    C=Corpo(dict(sesso='male',eta=.52,muscoli=.45,peso=.42,altezza=.52),dict(testa=26,gambe=-2.5)); O=ai_piedi(C,scarpa_ginnica(),tallone=.060); O.append(caviglia(C,'bianco',.24,.003)); o,pt=pantaloni(C,'jeans',.92,orlo=.070,tri=6200,cresci=.05,piega=1.3,massa=.4,urti=()); O.append(o)
    o,h=maglia(C,'felpa',1.45,sotto=.05,polso=.015,tri=6400,cresci=.045,urti=[(pt[0],pt[1])]); O.append(o); Q,G=copri(*h,lambda c:(np.abs(c[:,0])<.135-.45*np.maximum(0,c[:,2]-C.anca-.09))&(c[:,2]>C.anca-.005)&(c[:,2]<C.anca+.17)&(c[:,1]>.03),.009,5); E_=cu.vicini(G,len(Q)); th,s,r=cilindro(Q,[[0,0,0],[0,0,2.]]); O.append(pezzo('busto','felpa',Q,G,np.stack([th*r,s],1),700)); O+=[tubo('busto','laccio',[p+n*.006 for p,n in zip(*davanti(*h,[(x*.030,C.collo+.015),(x*.034,C.collo-.05),(x*.031,C.collo-.13)]))],.0030,7,6) for x in(-1,1)]
    a=C.osso('neck01'); P=[]; 
    for k,(e,z,y) in enumerate(((.0,.010,.012),(.014,.052,.004),(.034,.060,-.014),(.052,.030,-.040),(.050,-.030,-.062),(.030,-.075,-.060))): th=np.linspace(-2.45,2.45,37); P.append(np.array([a+[math.sin(t+math.pi)*(.066+e)*(1+.12*(k>2)),math.cos(t+math.pi)*(.062+e)+y,.012+z+.018*math.cos(t)*(-1 if k<3 else -.6)] for t in th]))
    R,F=sc.griglia(P); O.append(pezzo('busto','felpa',R,F,np.stack([np.tile(np.linspace(-.25,.25,37),6),np.repeat(np.linspace(0,.22,6),37)],1))); O+=[mani(C,'pelle')]; O+=testa(C,'pelle'); O.append(capelli_corti(C,'capelli_n',.93,.03,.010)); O+=sopracciglia(C,'capelli_n')
    O.append(sul_capo(C,'berretto',[(0,.030),(.030,.029),(.060,.018),(.080,-.006),(.090,-.040),(.092,-.062),(.088,-.062)],.0,.006,1.17,36,-4)); A,b,d,fw=asse_testa(C); r=corpo.rot([1.,0,0],-4); d=r@d; fw=r@fw; c=b+fw*.006; P=[np.array([c-d*(.058+.016*q*q)+np.array([1.,0,0])*math.sin(t)*.092*(1-.10*q)+fw*(math.cos(t)*.092*1.17+.078*q*max(0,math.cos(t*1.35))**.7) for t in np.linspace(-1.1,1.1,23)]) for q in(0,.35,.7,1)]; R,F=sc.griglia(P); O.append(pezzo('busto','berretto',np.r_[R,R-d*.0035],np.r_[F[:,::-1],F+len(R)])); O+=telecomando(C,'grigio','alu',.40); return C,O
def mano():
    """la mano gigante che posa la macchinina in griglia: destra, da sopra, chiusa e aperta. Origine: il centro della macchinina a terra"""
    V=corpo.forma(sesso='male',eta=.55,muscoli=.55,peso=.45,altezza=.55); B=corpo.ossa(V); F,FU,G,T=corpo.base()[1],corpo.base()[2],corpo.base()[3],corpo.base()[4]; O=[]; l='R'; mm=lambda v:np.array([-v[0],v[2],v[1]]); ii=lambda v:np.array([-v[0],v[2],v[1]]) # mondo <-> MakeHuman (dm)
    d,n=corpo._nocche(B,l); w=B[f'wrist.{l}']['a']; e=B[f'lowerarm01.{l}']['a']; f0=(w-e)/np.linalg.norm(w-e); q=corpo.pesi(len(V)); W=np.zeros(len(V))
    for k in DITA+['wrist','lowerarm01','lowerarm02']: a=np.array(q[f'{k}.{l}']) if len(q[f'{k}.{l}']) else np.zeros((0,2)); W[a[:,0].astype(int)]+=a[:,1]
    fc=F[(G=='body')]; fu=FU[(G=='body')]; s=W[fc].min(1)>.5; fc=fc[s]; fu=fu[s]
    for nodo,curve,poll,polso,giu in (('mano_c',{2:(50,46,24),3:(54,46,24),4:(56,46,24),5:(56,44,24)},(24,30,26),(-.082,-.012,.150),0),('mano_a',{2:(22,22,12),3:(26,22,12),4:(28,22,12),5:(26,24,12)},(-6,8,6),(-.088,-.012,.172),0)):
        R={}; corpo.chiudi(R,B,l,curve,poll); ft=ii([.52,.16,-.80]); ft/=np.linalg.norm(ft); X=corpo.allinea(f0,ft); dt=ii([.97,.10,-.20]); dt/=np.linalg.norm(dt); nt=ii([-.12,.0,-1.]); nt=nt-dt*(nt@dt); nt/=np.linalg.norm(nt); F0=np.stack([d,n,np.cross(d,n)],1); F1=np.stack([dt,nt,np.cross(dt,nt)],1); r=X.T@(F1@F0.T); tw=corpo._giro(r,w-e); X=X@corpo.rot(f0,tw*.55); r=X.T@(F1@F0.T); tw=corpo._giro(r,w-e); m=corpo.rot(w-e,tw*.5); R[f'lowerarm02.{l}']=m; R[f'wrist.{l}']=m.T@r; P,mat=corpo.posa(V,B,R); A,t_=mat(f'wrist.{l}'); w2=A@w+t_; P=(P-w2)@X.T; P=np.stack([-P[:,0],P[:,2],P[:,1]],1)*.1+np.array(polso)
        u,inv=np.unique(fc,return_inverse=True); g=inv.reshape(fc.shape); o=pezzo(nodo,'cute',P[u],g,None); ul=o.data.uv_layers[0]; uvq=T[fu]; e3=np.linalg.norm(P[fc[:,0]]-P[fc[:,1]],axis=1); e2=np.linalg.norm(uvq[:,0]-uvq[:,1],axis=1); k=float(np.median(e3/np.maximum(e2,1e-9)))/STOFFE['cute'][1]; c=uvq*k; c=c-np.floor(c.min((0,1))); c=np.mod(c[:, :1]*0+c,1e9); c-=np.floor(c.min(1,keepdims=True)/7)*7; ul.data.foreach_set('uv',(np.clip(c,0,7.99)/OTTO).reshape(-1,2).ravel()); sb=o.modifiers.new('s','SUBSURF'); sb.levels=sb.render_levels=1; sb=o.modifiers.new('d','DECIMATE'); sb.ratio=.45; O.append(o)
        ax=np.array([-.52,-.16,.80]); ax/=np.linalg.norm(ax); c0=np.array(polso)+ax*.045; rr=np.random.default_rng(8); L=[]; pr=[(.0,.031),(.004,.0365),(.010,.0372),(.050,.0375),(.056,.0425),(.080,.054),(.13,.056),(.20,.060),(.28,.063),(.36,.066),(.46,.069)]; z=np.linspace(0,.46,70); ra=np.interp(z,[a for a,_ in pr],[b for _,b in pr]); u1=np.cross(ax,[0,1.,0]); u1/=np.linalg.norm(u1); v1=np.cross(ax,u1); th=np.arange(48)/48*2*math.pi
        for zz,q_ in zip(z,ra): co=np.clip((zz-.052)/.05,0,1); on=.0045*co*(np.sin(zz*95+2.2*np.sin(th*1.0+1))*np.clip(np.cos(th-1.1)*.7+.5,0,1))+.0028*co*np.sin(zz*47+3*th)+(.0009*np.sin(th*24) if zz<.05 else 0); L.append(c0+ax*zz+(np.cos(th)[:,None]*u1+np.sin(th)[:,None]*v1)*(q_*np.array([1.0])+on)[:,None])
        P2,F2=sc.griglia(L,True); uv=np.stack([np.tile(th/(2*math.pi)*.40,len(z)),np.repeat(z,48)],1)[F2]; uv[:,:,0]=np.where(uv[:,:,0].max(1,keepdims=True)-uv[:,:,0]>.2,uv[:,:,0]+.40,uv[:,:,0]); O.append(pezzo(nodo,'felpa',P2,F2[:,::-1] if np.dot(np.cross(P2[F2[0,1]]-P2[F2[0,0]],P2[F2[0,3]]-P2[F2[0,0]]),P2[F2[0,0]]-c0)<0 else F2,uv))
    class Q: alto=1.6; anca=1
    return None,O
TINTE.update(rosso_c=(.20,.012,.012,.6,0,0,0),berretto=(.50,.035,.030,.75,0,0,0)); CHI=dict(ines=ines,viktor=viktor,gianfranco=gianfranco,armando=armando,oscar=oscar,greta=greta,custode=custode,io=io,mano=mano)

if __name__=='__main__':
    import sys, os, json, time; os.makedirs(RADICE+'build/gente',exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); _mt.clear(); n=sys.argv[1]; t=time.time(); stoffe(STOFFE); C,O=CHI[n](); dg=bpy.context.evaluated_depsgraph_get(); T={}
    for o in O: e=o.evaluated_get(dg).to_mesh(); e.calc_loop_triangles(); k=o['nodo']+'/'+o.data.materials[0].name; T[k]=T.get(k,0)+len(e.loop_triangles)
    bpy.ops.wm.save_as_mainfile(filepath=RADICE+f'build/gente/{n}.blend'); C and json.dump(dict(alto=float(C.alto),perno=[0,float(C.osso('spine05')[1]),float(C.vita)],mani=((C.osso('finger3-1.L')+C.osso('finger3-1.R'))/2).round(3).tolist(),piedi=[[*C.osso(f'foot.{l}').round(3).tolist(),*C.osso(f'toe2-1.{l}').round(3).tolist()] for l in 'LR']),open(RADICE+f'build/gente/{n}.json','w')); print(n,round(time.time()-t),'s',sum(T.values()),'triangoli',dict(sorted(T.items(),key=lambda q:-q[1])),flush=True)
