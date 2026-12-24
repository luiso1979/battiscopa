"""muri, porte, finestre, travi, rampe: i pezzi con cui si fanno le case nuove. Ogni pezzo annota da solo gli urti e le superfici (registro.py)"""
from kit import *
from registro import *
def rad(g): return math.radians(g)
# ---------------------------------------------------------------- muri
def muro(nome,asse,c,rng,H,mat,verso,aperture=(),z0=0,sp=.12,batt=True,lm=60,hb=.082,matb='trim',urti=True,alto=.95):
    """parete vista dalla stanza. asse 0: piano x=c, 1: piano y=c; verso +1 se la stanza sta dalla parte positiva. aperture (u0,u1,w0,w1): quelle fino a terra lasciano passare"""
    A=[tuple(a[:4]) for a in aperture]; plane_grid('w_'+nome,asse,c,rng,(z0,z0+H),A,mat,flip=verso<0,lm=lm,col=1)
    def pezzi(mg):
        L=[rng[0]]
        for a in sorted(a for a in A if a[2]<=z0+.03): L+=[a[0]-mg,a[1]+mg]
        L.append(rng[1]); return [(a,b) for a,b in zip(L[::2],L[1::2]) if b-a>.02]
    lo,hi=sorted((c,c+verso*.013))
    if batt:
        for a,b in pezzi(.0): box('battiscopa',(lo,a,z0) if asse==0 else (a,lo,z0),(hi,b,z0+hb) if asse==0 else (b,hi,z0+hb),matb,bevel=.004,seg=3,lm=70,col=0)
    if urti:
        p,q=sorted((c+verso*(.013 if batt else 0),c-verso*sp))
        for a,b in pezzi(0): urto(p,q,a,b,z0-.05,z0+alto) if asse==0 else urto(a,b,p,q,z0-.05,z0+alto)
def spalletta(asse,c0,c1,ap,mat,lm=45,soglia=None,fondo=True):
    """le facce dentro lo spessore di un'apertura, fra i piani c0 e c1"""
    u0,u1,w0,w1=ap; lo,hi=sorted((c0,c1)); f=(lambda t,u,w:(t,u,w)) if asse==0 else (lambda t,u,w:(u,t,w)); k=dict(lm=lm,col=1); s=asse==0
    quad('spalletta',[f(lo,u0,w0),f(hi,u0,w0),f(hi,u0,w1),f(lo,u0,w1)],mat,flip=s,**k); quad('spalletta',[f(lo,u1,w0),f(hi,u1,w0),f(hi,u1,w1),f(lo,u1,w1)],mat,flip=not s,**k); quad('spalletta',[f(lo,u0,w1),f(hi,u0,w1),f(hi,u1,w1),f(lo,u1,w1)],mat,flip=s,**k)
    if w0>.1 and fondo: quad('davanzale',[f(lo,u0,w0),f(hi,u0,w0),f(hi,u1,w0),f(lo,u1,w0)],soglia or mat,flip=not s,**k)
def mostra(asse,faccia,s,a,b,h,mat='trim',w=.07,t=.016,z0=0):
    """cornice attorno a una porta, su una faccia del muro; s = verso della stanza"""
    lo,hi=sorted((faccia,faccia+s*t))
    for u0,u1,q0,q1 in ((a-w,a,z0,z0+h+w),(b,b+w,z0,z0+h+w),(a,b,z0+h,z0+h+w)): box('mostra',(lo,u0,q0) if asse==0 else (u0,lo,q0),(hi,u1,q1) if asse==0 else (u1,hi,q1),mat,bevel=.003,lm=50,col=0)
def stipite(asse,c0,c1,a,b,h,mat='trim',t=.018,z0=0,cornici=(1,1)):
    """telaio della porta nello spessore c0..c1, con le cornici sulle due facce"""
    p,q=min(c0,c1)-.001,max(c0,c1)+.001
    for u0,u1,q0,q1 in ((a-.001,a+t,z0,z0+h),(b-t,b+.001,z0,z0+h),(a,b,z0+h-t,z0+h+.001)): box('stipite',(p,u0,q0) if asse==0 else (u0,p,q0),(q,u1,q1) if asse==0 else (u1,q,q1),mat,bevel=0,lm=60,col=1)
    if cornici[0]: mostra(asse,min(c0,c1),-1,a,b,h,mat,z0=z0)
    if cornici[1]: mostra(asse,max(c0,c1),1,a,b,h,mat,z0=z0)
def anta(nome,w,h,mat='door_wood',maniglia='steel',vetro=False,riquadri=((.14,.92),(1.06,None)),t=.04,lm=45):
    """anta con cardini in x=0, chiusa lungo +x, spessore verso -y; si sistema con group()"""
    o=[]; fr=.11; h=h-.01
    if vetro:
        for a,b in (((0,-t,.004),(fr,0,h)),((w-fr,-t,.004),(w,0,h)),((fr,-t,.004),(w-fr,0,.30)),((fr,-t,h-fr),(w-fr,0,h)),((fr,-t,1.0),(w-fr,0,1.08))): o.append(box(nome,a,b,mat,lm=lm))
        for a,b in ((.30,1.0),(1.08,h-fr)): o.append(box(nome,(fr,-t/2-.002,a),(w-fr,-t/2+.002,b),'glass',bevel=0))
    else:
        o.append(box(nome,(0,-t,.004),(w,0,h),mat,lm=lm,grain=2))
        for z0,z1 in riquadri:
            z1=z1 or h-.13
            for y0,y1 in ((-t-.006,-t),(0,.006)):
                for a,b,c,e in ((fr,w-fr,z0,z0+.02),(fr,w-fr,z1-.02,z1),(fr,fr+.02,z0+.02,z1-.02),(w-fr-.02,w-fr,z0+.02,z1-.02)): o.append(box(nome,(a,y0,c),(b,y1,e),mat,bevel=.002,seg=1,lm=60,col=0))
    if maniglia:
        for s in (-1,1):
            y=-t if s<0 else 0; o.append(cyl(nome,(w-.055,y-(0 if s>0 else .008),1.0),.026,.008,maniglia,axis=1,col=0)); o.append(cyl(nome,(w-.055,y+(0 if s>0 else -.05),1.0),.009,.05,maniglia,axis=1,col=0)); yy=y+s*.045; o.append(tube(nome,spline([(w-.055,yy,1.0),(w-.09,yy+s*.004,1.0),(w-.175,yy,1.0)],4),.0095,maniglia,10,col=0))
    return o
def fascio(asse,c,u0,u1,w0,w1,verso,fuori=.35):
    """apertura verso l'esterno: da li entrano cielo e sole. verso = verso l'interno"""
    t=c-verso*(fuori+.01); o=[t,u0,w0] if asse==0 else [u0,t,w0]; a=[0,u1-u0,0] if asse==0 else [u1-u0,0,0]; n=[verso,0,0] if asse==0 else [0,verso,0]; portale(o,a,[0,0,w1-w0],n); lo,hi=sorted((c,c-verso*fuori)); solatio(lo,hi,u0,u1,w0,w1) if asse==0 else solatio(u0,u1,lo,hi,w0,w1)
def finestrone(asse,c,u0,u1,w0,w1,verso,nu=6,nv=4,mat='black_metal',prof=.30,fr=.05,m=.028,apribile=None,vetro=True):
    """vetrata a riquadri di ferro nello spessore del muro (interno in c), posta a meta spessore"""
    mid=c-verso*prof*.55; d=.028; f=(lambda t,u,w:(t,u,w)) if asse==0 else (lambda t,u,w:(u,t,w))
    def b(a0,a1,q0,q1,t0=-d,t1=d,mt=mat,**k): p,q=mid+t0,mid+t1; return box('finestra',f(p,a0,q0),f(q,a1,q1),mt,bevel=k.pop('bv',.002),seg=1,lm=0,col=0,tl=2.5,**k)
    b(u0,u0+fr,w0,w1); b(u1-fr,u1,w0,w1); b(u0,u1,w0,w0+fr); b(u0,u1,w1-fr,w1)
    for i in range(1,nu): u=u0+(u1-u0)*i/nu; b(u-m/2,u+m/2,w0+fr,w1-fr,-.018,.018)
    for j in range(1,nv): w=w0+(w1-w0)*j/nv; b(u0+fr,u1-fr,w-m/2,w+m/2,-.018,.018)
    if apribile: i0,i1,j0,j1=apribile; p,q=u0+(u1-u0)*i0/nu,u0+(u1-u0)*i1/nu; r,s=w0+(w1-w0)*j0/nv,w0+(w1-w0)*j1/nv; [b(*z,-.034,.034) for z in ((p,p+.045,r,s),(q-.045,q,r,s),(p,q,r,r+.045),(p,q,s-.045,s))]
    if vetro: b(u0+fr,u1-fr,w0+fr,w1-fr,-.002,.002,'glass',bv=0)
    fascio(asse,c,u0,u1,w0,w1,verso,prof)
def finestra(asse,c,u0,u1,w0,w1,verso,prof=.35,mat='trim',traverse=1,montanti=1,mur='wall_white',davanzale='counter',maniglia='brass',spal=True):
    """finestra di legno a due ante, con spallette e davanzale"""
    mid=c-verso*prof*.5; d=.035; fr=.055; f=(lambda t,u,w:(t,u,w)) if asse==0 else (lambda t,u,w:(u,t,w)); fr0=w0<.05
    def b(a0,a1,q0,q1,t0=-d,t1=d,mt=mat,bv=.003,lm=0,**k): p,q=mid+t0*verso,mid+t1*verso; return box('finestra',f(min(p,q),a0,q0),f(max(p,q),a1,q1),mt,bevel=bv,seg=1,lm=lm,tl=2,col=k.pop('col',0),**k)
    b(u0,u0+fr,w0,w1); b(u1-fr,u1,w0,w1); b(u0,u1,w1-fr,w1); b(u0,u1,w0,w0+fr); n=montanti+1; w=(u1-u0-2*fr)/n
    for i in range(n):
        p,q=u0+fr+i*w,u0+fr+(i+1)*w; s=.06; z=w0+fr
        for a0,a1,q0,q1 in ((p,p+s,z,w1-fr),(q-s,q,z,w1-fr),(p+s,q-s,z,z+s),(p+s,q-s,w1-fr-s,w1-fr)): b(a0,a1,q0,q1,-.022,.045)
        for j in range(1,traverse+1): zz=z+(w1-fr-z)*j/(traverse+1); b(p+s,q-s,zz-.012,zz+.012,-.016,.030)
        b(p+s,q-s,z+.05,w1-fr-s+.01,-.003,.003,'glass',0)
    if maniglia: y=mid+verso*.045; h=(w0+w1)/2; u=(u0+u1)/2+(.031 if montanti%2 else 0); tube('finestra',spline([f(y,u,h),f(y+verso*.04,u,h),f(y+verso*.045,u,h-.02),f(y+verso*.045,u,h-.11)],4),.008,maniglia,8,col=0)
    if spal: spalletta(asse,c,c-verso*prof,(u0,u1,w0,w1),mur,fondo=not davanzale)
    if davanzale and w0>.1: p,q=sorted((c+verso*.03,c-verso*prof)); box('davanzale',f(p,u0-.04,w0-.03),f(q,u1+.04,w0),davanzale,bevel=.004,lm=45,col=0)
    fascio(asse,c,u0,u1,w0,w1,verso,prof)
# ---------------------------------------------------------------- strutture
def putrella(p,q,h=.16,b=.12,t=.010,mat='black_metal',su=(0,0,1),**k):
    """trave a doppia T da p a q; h altezza, b larghezza delle ali"""
    P,Q_=Vector(p),Vector(q); d=(Q_-P); L=d.length; d.normalize(); s=Vector(su) if abs(d.dot(Vector(su)))<.99 else Vector((0,1,0)); x=d.cross(s).normalized(); z=x.cross(d); M=Matrix((x,d,z)).transposed().to_4x4(); M.translation=P; bm=bmesh.new(); prof=[(-b/2,-h/2),(b/2,-h/2),(b/2,-h/2+t),(t/2,-h/2+t),(t/2,h/2-t),(b/2,h/2-t),(b/2,h/2),(-b/2,h/2),(-b/2,h/2-t),(-t/2,h/2-t),(-t/2,-h/2+t),(-b/2,-h/2+t)]; n=max(1,int(L/1.5)); R=[[bm.verts.new((u,L*i/n,v)) for u,v in prof] for i in range(n+1)]
    for A,B in zip(R,R[1:]):
        for i in range(12): bm.faces.new((A[i],A[(i+1)%12],B[(i+1)%12],B[i]))
    for K in (R[0],R[-1]):
        for f in ((0,1,2,3,10,11),(10,3,4,9),(9,4,5,6,7,8)): bm.faces.new([K[i] for i in f])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); k.setdefault('lm',0); o=_finish_('putrella',bm,mat,**k); o.matrix_world=M; return o
import kit
def _finish_(n,bm,mat,**k): return kit._finish(n,bm,mat,**k)
def colonna(x,y,h,z0=0,b=.18,mat='black_metal',piastra=.32,bulloni=True):
    """pilastro di ferro con piastra di base imbullonata"""
    putrella((x,y,z0),(x,y,z0+h),b,b,.012,mat,su=(0,1,0),lm=55,col=1); box('piastra',(x-piastra/2,y-piastra/2,z0),(x+piastra/2,y+piastra/2,z0+.018),mat,bevel=.002,lm=60); 
    for sx in(-1,1):
        for sy in(-1,1):
            if bulloni: cyl('bullone',(x+sx*(piastra/2-.045),y+sy*(piastra/2-.045),z0+.018),.013,.016,'steel',seg=6,bevel=.001,col=0); 
        box('piastra',(x+sx*.09-(.11 if sx<0 else 0),y-.006,z0+.018),(x+sx*.09+(.11 if sx>0 else 0)-(0 if sx>0 else 0),y+.006,z0+.13),mat,bevel=0,col=0)
def capriata(y0,y1,x,z,h=.55,n=8,mat='black_metal'):
    """travatura reticolare lungo y"""
    for zz,a in ((z,.09),(z+h,.09)): putrella((x,y0,zz),(x,y1,zz),a,.08,.008,mat,lm=0,col=0,tl=3)
    L=(y1-y0)/n
    for i in range(n): a=y0+i*L; tube('capriata',[(x,a,z+(0 if i%2 else h)),(x,a+L,z+(h if i%2 else 0))],.016,mat,6,col=0,tl=3)
def ringhiera(P,h=.95,mat='black_metal',passo=.12,corrimano=.019,fascia=None,z=None):
    """ringhiera a tondini lungo i punti P (x,y,z)"""
    P=[Vector(p) for p in P]
    for a,b in zip(P,P[1:]):
        L=(b-a).length; n=max(1,round(L/passo)); up=Vector((0,0,1)); tube('ringhiera',[a+up*h,b+up*h],corrimano,mat,10,col=0,tl=2.5); tube('ringhiera',[a+up*.09,b+up*.09],.010,mat,8,col=0,tl=2.5)
        for i in range(n+1):
            p=a+(b-a)*i/n
            if i in(0,n): box('ringhiera',tuple(p+Vector((-.018,-.018,0))),tuple(p+Vector((.018,.018,h+.01))),mat,bevel=.002,col=1,tl=2.5)
            else: tube('ringhiera',[p+up*.09,p+up*h],.0065,mat,6,col=0,tl=3)
def rampa(nome,a,b,larg,mat,k,sp=.018,sponde=None,hs=.032,invito=.06,lm=100,grain=0,suddividi=.09,urti=True):
    """piano inclinato da a=(x,y,z) in basso a b in alto, largo larg; sponde = materiale dei listelli laterali. Annota la superficie"""
    A,B=Vector(a),Vector(b); d=(B-A); lh=math.hypot(d.x,d.y); ang=math.atan2(d.y,d.x); s=d.z/lh; bm=bmesh.new(); n=max(2,int(lh/suddividi)); m=max(2,int(larg/.16)); g=[[bm.verts.new((lh*i/n,larg*(j/m-.5),s*lh*i/n+(.0004 if i==0 else 0))) for j in range(m+1)] for i in range(n+1)]
    for i in range(n):
        for j in range(m): bm.faces.new((g[i][j],g[i+1][j],g[i+1][j+1],g[i][j+1]))
    lo=[[bm.verts.new((max(lh*i/n,invito if i==0 else 0),larg*(j/m-.5),max(.0002 if a[2]<.001 else -9,s*lh*i/n-sp))) for j in (0,m)] for i in range(n+1)]
    for i in range(n): bm.faces.new((lo[i][0],lo[i][1],lo[i+1][1],lo[i+1][0])); bm.faces.new((g[i][0],lo[i][0],lo[i+1][0],g[i+1][0])); bm.faces.new((g[i][m],g[i+1][m],lo[i+1][1],lo[i][1]))
    bm.faces.new([g[0][j] for j in range(m,-1,-1)]+[lo[0][0],lo[0][1]]); bm.faces.new([g[n][j] for j in range(m+1)]+[lo[n][1],lo[n][0]]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); o=[_finish_(nome,bm,mat,lm=lm,grain=grain,col=0)]
    if sponde:
        L=math.hypot(lh,d.z)
        for q in (-1,1): t=box(nome+'_sponda',(.04,-.010,0),(L-.01,.010,hs),sponde,bevel=.0015,lm=60,col=1 if urti else 0); move(t,(0,q*(larg/2-.010),0),(0,-math.degrees(math.atan(s)),0)); o.append(t)
    group(o,(A.x,A.y,A.z),(0,0,math.degrees(ang))); c=(A+B)/2; k and sup(k,z=c.z,cx=c.x,cy=c.y,a=ang,hx=lh/2+.012,hy=larg/2,s=s); return o
def pavimento(rett,mat,k,buchi=(),z=0,lm=100,xs=(),ys=(),sotto=.5,nome='floor'):
    """pavimento piano; annota la superficie"""
    x0,x1,y0,y1=rett; plane_grid(nome,2,z,(x0,x1),(y0,y1),list(buchi),mat,extra_u=xs,extra_v=ys,lm=lm,col=0); L=[(x0,x1,y0,y1)]
    for b in buchi:
        N=[]
        for a in L:
            if b[1]<=a[0] or b[0]>=a[1] or b[3]<=a[2] or b[2]>=a[3]: N.append(a); continue
            if b[0]>a[0]: N.append((a[0],b[0],a[2],a[3]))
            if b[1]<a[1]: N.append((b[1],a[1],a[2],a[3]))
            c,d=max(a[0],b[0]),min(a[1],b[1])
            if b[2]>a[2]: N.append((c,d,a[2],b[2]))
            if b[3]<a[3]: N.append((c,d,b[3],a[3]))
        L=N
    for a in L: sup(k,z,x0=a[0]-.02,x1=a[1]+.02,y0=a[2]-.02,y1=a[3]+.02,sotto=sotto)
def soffitto(rett,z,mat='ceiling',buchi=(),lm=22): plane_grid('ceil',2,z,rett[:2],rett[2:],list(buchi),mat,flip=True,lm=lm,col=0)
def tappeto(rett,n,z=0,sp=.007,k='tappeto',alto=.012,mat='rug_base'): x0,x1,y0,y1=rett; box('tappeto',(x0,y0,z),(x1,y1,z+sp),mat,bevel=.002,lm=90,col=0,rug=n); sup(k,z+alto,x0=x0,x1=x1,y0=y0,y1=y1,orlo=.012,alto=alto)
def tappeto_tondo(cx,cy,r,n,z=0,sp=.006,k='tappeto',alto=.011,mat='rug_base'): cyl('tappeto',(cx,cy,z),r,sp,mat,seg=72,bevel=.002,lm=90,col=0,rug=n); sup(k,z+alto,cx=cx,cy=cy,r=r,orlo=.012,alto=alto)
def gradini(asse,u0,u1,c,verso,n,alz,ped,z0,mat,k,naso=.02,sp=.035,matalz=None):
    """scala piena: n gradini larghi u0..u1, che sale verso `verso` partendo da c"""
    for i in range(n):
        a=c+verso*ped*i; b=c+verso*ped*(i+1); z=z0+alz*(i+1); lo,hi=sorted((a-verso*naso,b)); f=(lambda t,u,w:(t,u,w)) if asse==0 else (lambda t,u,w:(u,t,w)); box('gradino',f(lo,u0,z-sp),f(hi,u1,z),mat,bevel=.006,seg=3,lm=80,col=1,grain=1 if asse==0 else 0); p,q=sorted((a,a+verso*.02)); box('alzata',f(p,u0,z-alz),f(q,u1,z-sp),matalz or mat,bevel=0,lm=60,col=1,grain=1 if asse==0 else 0)
        p,q=sorted((a,b)); sup(k,z,**(dict(x0=p,x1=q,y0=u0,y1=u1) if asse==0 else dict(x0=u0,x1=u1,y0=p,y1=q)),sotto=.06)
# ---------------------------------------------------------------- luci
def bulbo(x,y,z,r,col,potenza,lotto=0,mat='lamp_warm',forma=True):
    """lampadina: globo che si vede e luce per il calcolo"""
    if forma: lathe('lampadina',[(0,r),(r*.75,r*.65),(r,0),(r*.7,-r*.75),(0,-r)],mat,14,(x,y,z),col=0,lamp=1)
    lampada(x,y,z,r,[c*potenza for c in col],lotto)
def scatole_solide(L):
    """le scatole annotate, come triangoli"""
    P=[];F=[]
    for i,q in enumerate(L):
        if 'b' in q: x0,x1,y0,y1,z0,z1=q['b']; V=[(x,y) for y in(y0,y1) for x in(x0,x1)]
        else: cx,cy,a,hx,hy,z0,z1=q['g']; c,s=math.cos(a),math.sin(a); V=[(cx+c*u-s*v,cy+s*u+c*v) for v in(-hy,hy) for u in(-hx,hx)]
        P+=[(*v,z) for z in(z0,z1) for v in V]; F+=[[n+8*i for n in t] for t in((0,2,1),(1,2,3),(4,5,6),(5,7,6),(0,1,4),(1,5,4),(2,6,3),(3,6,7),(0,4,2),(2,4,6),(1,3,5),(3,7,5))]
    return np.array(P,'f4').reshape(-1,3),np.array(F,'i4').reshape(-1,3)
def parte(i,nome,loc,rot=(0,0,0),scale=1,tris=None,esatto=False,**k):
    """un pezzo solo di un modello a raccolta, riportato con la base al centro"""
    src=load(i); q=[n for n in src if (n==nome if esatto else nome in n)]; assert q,(i,nome,list(src)); o=model(i,(0,0,0),only=q,tris=tris,skip=[n for n in src if n not in q] or None,**k); P=[o_.matrix_world@v.co for o_ in o for v in o_.data.vertices]; lo=[min(p[a] for p in P) for a in range(3)]; hi=[max(p[a] for p in P) for a in range(3)]
    group(o,(-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2])); return group(o,loc,rot,scale)
def striscia(nome,pts,w,mat,z=.0003,tl=6):
    from furn import tape
    o=tape(nome,pts,w,mat,z); o['tl']=tl; return o
def freccia(x,y,a,mat,l=.46,w=.075,z=.0004):
    """freccia dipinta a terra, punta verso l'angolo a (gradi, 0 = est)"""
    from furn import tape
    for s in (-1,1): o=tape('freccia',[(0,0),(-l*.5,s*l*.42)],w,mat,z); move(o,(x,y,0),(0,0,a))
def scansito(i,tris,scale=1,only=None,rot=(0,0,0),peso='centro'):
    """modello scansionato con l'origine al centro della sua scatola: per le cose che si muovono"""
    o=model(i,(0,0,0),rot,scale,only=only,tris=tris); P=np.concatenate([[list(q.matrix_world@v.co) for v in q.data.vertices] for q in o]); c=(P.max(0)+P.min(0))/2; group(o,tuple(-c)); print(i,'mezze misure',((P.max(0)-P.min(0))/2).round(3)); return o
def varco(asse,c0,c1,u0,u1,h,seme,matr,corso=.125,amp=.085,z0=0,stanza=1):
    """apertura fatta a mazzate in un muro spesso c0..c1: bordi a gradini, uno per corso di mattoni. Ritorna i buchi da passare a muro() per le due facce"""
    r=random.Random(seme); n=max(2,round(h/corso)); lo,hi=sorted((c0,c1)); f=(lambda t,u,w:(t,u,w)) if asse==0 else (lambda t,u,w:(u,t,w)); s=asse==0; k=dict(lm=45,col=1); L=[]
    for j in range(n):
        t=j/n; a=u0+r.choice((0,.02,.05,amp))*(1 if j>0 else .3)+(max(0,t-.72)*.5*(u1-u0)*.5); b=u1-r.choice((0,.02,.05,amp))*(1 if j>0 else .3)-(max(0,t-.72)*.5*(u1-u0)*.5); L.append((a,b,z0+j*corso,z0+(j+1)*corso))
    def q(p,fl): quad('spalletta',p,matr,flip=fl,**k)
    for j,(a,b,w0,w1) in enumerate(L):
        q([f(lo,a,w0),f(hi,a,w0),f(hi,a,w1),f(lo,a,w1)],s); q([f(lo,b,w0),f(hi,b,w0),f(hi,b,w1),f(lo,b,w1)],not s)
        if j+1<n:
            a2,b2=L[j+1][:2]
            for p,p2,sx in ((a,a2,1),(b2,b,0)):
                if abs(p-p2)<1e-6: continue
                e0,e1=sorted((p,p2)); su=(p2<p) if sx else (p2>p)  # sopra il corso piu largo si vede il piano, sotto quello piu stretto il soffitto
                q([f(lo,e0,w1),f(hi,e0,w1),f(hi,e1,w1),f(lo,e1,w1)],(p2>p if sx else p2<p)==s)
    a,b,_,w1=L[-1]; q([f(lo,a,w1),f(hi,a,w1),f(hi,b,w1),f(lo,b,w1)],s); return L
def telo(P,mat='telo_glass',onda=.02,nx=26,nz=30,seme=1,nome='tenda'):
    """telo di plastica appeso: P = quattro angoli (alto sx, alto dx, basso dx, basso sx), con pieghe"""
    r=random.Random(seme); A,B,C_,D=[Vector(p) for p in P]; bm=bmesh.new(); n=(B-A).cross(D-A).normalized(); ph=[r.uniform(0,6.28) for _ in range(8)]; V=[]
    for j in range(nz+1):
        t=j/nz; row=[]
        for i in range(nx+1):
            u=i/nx; p=(A*(1-u)+B*u)*(1-t)+(D*(1-u)+C_*u)*t; d=onda*(.35+.9*t)*(math.sin(9*u+ph[0]+1.5*math.sin(3*t+ph[1]))+.6*math.sin(21*u+ph[2]+2*t)+.35*math.sin(37*u+5*t+ph[3]))+onda*.5*math.sin(7*t+ph[4]+4*u); row.append(bm.verts.new(p+n*d))
        V.append(row)
    uv=bm.loops.layers.uv.verify(); s=1/MATS[mat]['size']; lw,lh=(B-A).length*1.15*s,(D-A).length*s # la trama segue la stoffa, pieghe comprese
    for j in range(nz):
        for i in range(nx):
            f=bm.faces.new((V[j][i],V[j][i+1],V[j+1][i+1],V[j+1][i]))
            for l,(a,b) in zip(f.loops,((i,j),(i+1,j),(i+1,j+1),(i,j+1))): l[uv].uv=(a/nx*lw,1-b/nz*lh)
    return _finish_(nome,bm,mat,smooth=True,uv=False,lm=0,col=0,tl=2)
def mucchio(cx,cy,r,h,mat,seme=1,n=40,nome='mucchio',granelli=0):
    """cumulo di sabbia o macerie"""
    R_=random.Random(seme); bm=bmesh.new(); ph=[R_.uniform(0,6.28) for _ in range(6)]; m=14; V=[[bm.verts.new((0,0,h))]]
    for j in range(1,m+1):
        t=j/m; row=[]
        for i in range(n): a=6.2832*i/n; rr=r*t*(1+.13*math.sin(2*a+ph[0])+.08*math.sin(3*a+ph[1])+.05*math.sin(7*a+ph[2])); z=h*(1-t)**1.15*(1+.12*math.sin(5*a+ph[3]+4*t))+(0 if j==m else .006*math.sin(13*a+ph[4]+9*t)); row.append(bm.verts.new((rr*math.cos(a),rr*math.sin(a),max(.0003,z) if j<m else -.002)))
        V.append(row)
    for i in range(n): bm.faces.new((V[0][0],V[1][i],V[1][(i+1)%n]))
    for a,b in zip(V[1:],V[2:]):
        for i in range(n): bm.faces.new((a[i],b[i],b[(i+1)%n],a[(i+1)%n]))
    o=_finish_(nome,bm,mat,smooth=True,lm=70); move(o,(cx,cy,0)); return o
def bancale(x,y,rot=0,z=0,mat='legno_grezzo'):
    """pallet 120 x 80"""
    o=[box('bancale',(-.60,-.40+i*.1375,.122),(.60,-.40+i*.1375+.10,.144),mat,bevel=.002,seg=1,grain=0,lm=50) for i in range(6)]+[box('bancale',(-.60+i*.55,-.40,.100),(-.50+i*.55,.40,.122),mat,bevel=.002,seg=1,grain=1) for i in range(3)]+[box('bancale',(-.60+i*.5275,-.40+j*.3275,.022),(-.60+i*.5275+.145,-.40+j*.3275+.145,.100),mat,bevel=.002,seg=1) for i in range(3) for j in range(3)]+[box('bancale',(-.60,-.40+j*.35,0),(.60,-.30+j*.35,.022),mat,bevel=.002,seg=1,grain=0) for j in range(3)]
    return group(o,(x,y,z),(0,0,rot))
def passerella(P,larg,n,mat,k,sp=.026,seme=1,nome='rampa',lm=95,sponde=None,hs=.034):
    """assi accostate che seguono i punti P (x,y,z): salita, piano, discesa. Una sola superficie per tratto"""
    r=random.Random(seme); w=larg/n
    for i,(a,b) in enumerate(zip(P,P[1:])):
        A,B=Vector(a),Vector(b); d=B-A; lh=math.hypot(d.x,d.y); t=Vector((d.x/lh,d.y/lh,0)); q=Vector((-t.y,t.x,0)); su=d.z>=-.001
        for j in range(n):
            o=q*((j+.5)*w-larg/2); e=r.uniform(-.012,.02) if i in(0,len(P)-2) else 0; u,v=(A+o,B+o) if su else (B+o,A+o)
            if abs(d.z)<.002: ang=math.degrees(math.atan2(d.y,d.x)); c=(A+B)/2+o; g=box(nome,(-lh/2,-w/2+.0015,-sp),(lh/2,w/2-.0015,0),mat,bevel=.002,seg=1,lm=lm,col=0,grain=0); move(g,(c.x,c.y,c.z),(0,0,ang))
            else: u=u-(t if su else -t)*max(0,e); u.z=0 if abs(u.z)<.002 else u.z; rampa(nome,tuple(u),tuple(v),w-.003,mat,None,sp=sp,invito=.05,lm=lm)
        c=(A+B)/2; k and sup(k,z=c.z,cx=c.x,cy=c.y,a=math.atan2(d.y,d.x),hx=lh/2+.012,hy=larg/2,s=d.z/lh)
        if sponde and lh>.6:
            for g in (-1,1): o=box(nome+'_sponda',(-d.length/2,-.011,-.012),(d.length/2,.011,hs),sponde,bevel=.002,seg=1,lm=60,col=1,grain=0); p=c+q*(g*(larg/2+.006)); move(o,(p.x,p.y,p.z),(0,-math.degrees(math.atan2(d.z,lh)),math.degrees(math.atan2(d.y,d.x))))
def figura(nome,p,mat,uv,flip=False,**k):
    """quadrilatero p (basso sx, basso dx, alto dx, alto sx) con un ritaglio di foto uv=(u0,v0,u1,v1)"""
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new(q) for q in p]); f.normal_update()
    if flip: f.normal_flip()
    o=_finish_(nome,bm,mat,**k); me=o.data; T=[(uv[0],uv[1]),(uv[2],uv[1]),(uv[2],uv[3]),(uv[0],uv[3])]; Q=[Vector(q) for q in p]
    for l in me.loops: co=me.vertices[l.vertex_index].co; me.uv_layers[0].data[l.index].uv=T[min(range(4),key=lambda i:(Q[i]-co).length)]
    return o
def quadro(asse,c,verso,u,w,larg,n,mat,colonne=4,righe=3,cornice='black_metal',ratio=724/512,sp=.022,bordo=.022,lm=70):
    """manifesto incorniciato sul muro asse/c, centro (u,w), largo larg; n = tessera dell'atlante"""
    h=larg*ratio; f=(lambda t,a,b:(t,a,b)) if asse==0 else (lambda t,a,b:(a,t,b)); i,j=n%colonne,n//colonne; e=.004; uv=(i/colonne+e,1-(j+1)/righe+e,(i+1)/colonne-e,1-j/righe-e); t=c+verso*sp*.55; s=1 if (asse==0)==(verso>0) else -1 # verso di lettura
    a,b=(u-s*larg/2,u+s*larg/2); figura('manifesto',[f(t,a,w-h/2),f(t,b,w-h/2),f(t,b,w+h/2),f(t,a,w+h/2)],mat,uv,lm=lm,col=0)
    o=bpy.context.collection.objects[-1]; nn=o.data.polygons[0].normal; o.data.flip_normals() if nn[asse]*verso<0 else None
    if cornice:
        lo,hi=sorted((c,c+verso*sp))
        for a0,a1,z0,z1 in ((u-larg/2-bordo,u-larg/2,w-h/2-bordo,w+h/2+bordo),(u+larg/2,u+larg/2+bordo,w-h/2-bordo,w+h/2+bordo),(u-larg/2,u+larg/2,w-h/2-bordo,w-h/2),(u-larg/2,u+larg/2,w+h/2,w+h/2+bordo)): box('cornice',f(lo,a0,z0),f(hi,a1,z1),cornice,bevel=.003,seg=1,lm=0,col=0,tl=2)
def arco(nome,cx,cy,r0,r1,z0,z1,a0,a1,mat,n=16,m=20,e=4.0,capi=6.0,rigonfio=.0,**k):
    """solido morbido che segue un arco (gradi): sezione arrotondata, testate bombate. Per divani curvi, testiere, cuscini"""
    bm=bmesh.new(); R=[]; rc,zc,hr,hz=(r0+r1)/2,(z0+z1)/2,(r1-r0)/2,(z1-z0)/2; se=lambda v,p:math.copysign(abs(v)**(2/p),v); T=[.5-.5*math.cos(math.pi*i/n) for i in range(n+1)]; r=random.Random(int(cx*100+z0*1000+a0)); ph=[r.uniform(0,6.28) for _ in range(3)]
    for t in T:
        s=max(0,1-abs(2*t-1)**capi)**(1/capi); a=rad(a0+(a1-a0)*t); row=[]
        for j in range(m): b=6.2832*j/m; q=1+rigonfio*math.sin(3*b+ph[0])*math.sin(6.28*t+ph[1]); u=rc+hr*se(math.cos(b),e)*s*q; z=zc+hz*se(math.sin(b),e)*(.25+.75*s)*q; row.append(bm.verts.new((cx+u*math.cos(a),cy+u*math.sin(a),z)))
        R.append(row)
    for A,B in zip(R,R[1:]):
        for j in range(m): bm.faces.new((A[j],A[(j+1)%m],B[(j+1)%m],B[j]))
    bm.faces.new(R[0][::-1]); bm.faces.new(R[-1]); bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.0004); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); return _finish_(nome,bm,mat,smooth=True,**k)
def cuore(cx,cy,z,s,mat,rot=0,sp=.38,incl=0,**k):
    """cuscino a forma di cuore, largo s"""
    n,m=44,9; O=[]
    for i in range(n): t=2*math.pi*i/n; O.append((math.sin(t)**3*.5,(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/32+.05))
    bm=bmesh.new(); rows=[]
    for q in (1,-1):
        L=[]
        for j in range(m+1): p=math.sin(j/m*math.pi/2); L.append([bm.verts.new((x*p*s,y*p*s,q*s*sp*.5*max(0,1-p**2.6)**.55)) for x,y in O] if j else [bm.verts.new((0,0,q*s*sp*.5))])
        rows.append(L)
    for L in rows:
        for i in range(n): bm.faces.new((L[0][0],L[1][i],L[1][(i+1)%n]))
        for A,B in zip(L[1:],L[2:]):
            for i in range(n): bm.faces.new((A[i],B[i],B[(i+1)%n],A[(i+1)%n]))
    bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.0005); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); o=_finish_('cuore',bm,mat,smooth=True,**k); move(o,(0,0,0),(incl,0,rot)); move(o,(cx,cy,z)); return o
def parapetto(P,h=.90,metallo='brass',vetro='glass',passo=1.1,corrimano=.018,sotto=.06):
    """parapetto di vetro con montanti e corrimano; annota gli urti"""
    for a,b in zip(P,P[1:]):
        A,B=Vector(a),Vector(b); d=B-A; L=d.length; n=max(1,round(L/passo)); up=Vector((0,0,1)); tube('corrimano',[A+up*h,B+up*h],corrimano,metallo,12,col=0,tl=3)
        for i in range(n+1): p=A+d*i/n; box('montante',(p.x-.014,p.y-.014,p.z),(p.x+.014,p.y+.014,p.z+h),metallo,bevel=.002,seg=1,lm=0,col=0,tl=3)
        for i in range(n):
            p,q=A+d*(i/n)+d*(.03/L),A+d*((i+1)/n)-d*(.03/L); quad('glass',[p+up*sotto,q+up*sotto,q+up*(h-.05),p+up*(h-.05)],vetro,lm=0,col=0)
        c=(A+B)/2; m=max(1,int(L/.4)) if abs(d.z)>.05 else 1
        for i in range(m): p=A+d*((i+.5)/m); urto_gir(p.x,p.y,math.atan2(d.y,d.x),math.hypot(d.x,d.y)/2/m+.01,.022,p.z-.05,p.z+h)
LETTERE=dict(c=[(-.12,.22),(.30,.95),(.62,.98),(.70,.80),(.42,.98),(.12,.55),(.28,.06),(.62,.04),(.95,.25)],i=[(-.05,.25),(.22,.98),(.18,.35),(.32,.03),(.62,.25)],a=[(.0,.25),(.45,.98),(.80,.86),(.48,.98),(.14,.52),(.30,.04),(.62,.22),(.84,.92),(.82,.30),(.98,.03),(1.25,.25)],o=[(.0,.25),(.42,.98),(.12,.55),(.32,.04),(.72,.26),(.74,.74),(.46,.98),(.66,.80),(1.1,.92)],
 b=[(-.05,.25),(.32,1.15),(.46,1.95),(.30,2.08),(.18,1.45),(.16,.35),(.36,.03),(.72,.24),(.74,.72),(.48,.86),(.72,.78),(1.06,.86)],e=[(-.05,.86),(.28,.52),(.62,.74),(.50,.99),(.20,.74),(.18,.28),(.44,.02),(.92,.25)],l=[(-.05,.25),(.34,1.15),(.46,1.95),(.32,2.08),(.20,1.45),(.20,.35),(.38,.03),(.70,.25)])
PASSO=dict(c=.95,i=.62,a=1.25,o=1.06,b=1.02,e=.92,l=.70)
def neon(asse,c,verso,parole,u0,w0,s,mat,col,potenza,r=.0065,interlinea=2.3,specchio=False):
    """insegna al neon in corsivo: parole = righe; u0,w0 = inizio della prima riga; s = altezza delle minuscole"""
    f=(lambda t,a,b:(t,a,b)) if asse==0 else (lambda t,a,b:(a,t,b)); g=1 if (asse==0)==(verso>0) else -1; t=c+verso*.045
    for k,p in enumerate(parole):
        x=k*.9
        for ch in p:
            P=[f(t,u0+g*(x+a)*s,w0+(b-k*interlinea)*s) for a,b in LETTERE[ch]]; tube('neon',spline(P,5),r,mat,8,lm=0,col=0,tl=8,lamp=1); m=P[len(P)//2]; lampada(m[0],m[1],m[2],.03,[v*potenza for v in col])
            if ch=='i': tube('neon',[f(t,u0+g*(x+.30)*s,w0+(1.34-k*interlinea)*s),f(t,u0+g*(x+.36)*s,w0+(1.46-k*interlinea)*s)],r,mat,8,lm=0,col=0,tl=8,lamp=1)
            for a,b in (LETTERE[ch][1],LETTERE[ch][-2]): p0=f(c,u0+g*(x+a)*s,w0+(b-k*interlinea)*s); p1=f(t,u0+g*(x+a)*s,w0+(b-k*interlinea)*s); tube('supporto',[p0,p1],.003,'plastic_white',6,lm=0,col=0,tl=8)
            x+=PASSO[ch]
def involucro(x0,y0,x1,y1,H,aperture,s=.35,mat='laterizio',buchi=()):
    """guscio esterno a distanza s dai muri: tiene fuori il sole anche dagli spigoli. aperture: dict lato (s,n,o,e) -> finestre"""
    for lato,a,p,r_,v in (('s',1,y0-s,(x0-s,x1+s),True),('n',1,y1+s,(x0-s,x1+s),False),('o',0,x0-s,(y0-s,y1+s),True),('e',0,x1+s,(y0-s,y1+s),False)): plane_grid('w_fuori',a,p,r_,(0,H+.3),[tuple(q[:4]) for q in aperture.get(lato,())],mat,flip=v,lm=0,col=0,tl=12)
    for a,p,r_,v in ((1,y0-.015,(x0-.02,x1+.02),False),(1,y1+.015,(x0-.02,x1+.02),True),(0,x0-.015,(y0-.02,y1+.02),False),(0,x1+.015,(y0-.02,y1+.02),True)): plane_grid('tetto',a,p,r_,(-.03,.035),[],'plinth',flip=v,lm=0,col=0,tl=12) # dietro il battiscopa: nel riflesso del pavimento non si vede il cielo
    plane_grid('tetto',2,H+.16,(x0-s,x1+s),(y0-s,y1+s),list(buchi),mat,lm=0,col=0,tl=12)
# ---------------------------------------------------------------- campagna
def _nodi(seme,n=64): return np.random.default_rng(seme).random((n,n)).astype('f8')
def ruvido(x,y,cella,seme=1):
    """rumore liscio fra 0 e 1, uguale a ogni passaggio"""
    T=_nodi(seme); u,v=np.asarray(x)/cella+1000,np.asarray(y)/cella+1000; i,j=np.floor(u).astype(int),np.floor(v).astype(int); a,b=u-i,v-j; a,b=a*a*(3-2*a),b*b*(3-2*b); q=lambda p,r:T[r%64,p%64]; return (q(i,j)*(1-a)+q(i+1,j)*a)*(1-b)+(q(i,j+1)*(1-a)+q(i+1,j+1)*a)*b
def terreno(rett,mat,f,passo=.07,lm=60,nome='suolo',buchi=(),dentro=None):
    """suolo mosso: quote dalla funzione f(x,y). dentro(x,y) sceglie le maglie da tenere (per i bordi irregolari fra due terreni)"""
    x0,x1,y0,y1=rett; n,m=round((x1-x0)/passo),round((y1-y0)/passo); X,Y=np.meshgrid(np.linspace(x0,x1,n+1),np.linspace(y0,y1,m+1)); Z=f(X,Y); bm=bmesh.new(); V={}
    cx,cy=(X[:-1,:-1]+X[1:,1:])/2,(Y[:-1,:-1]+Y[1:,1:])/2; K=np.ones(cx.shape,bool) if dentro is None else dentro(cx,cy)
    for a,b,c,d in buchi: K&=~((cx>a)&(cx<b)&(cy>c)&(cy<d))
    def v(i,j):
        if (i,j) not in V: V[i,j]=bm.verts.new((X[j,i],Y[j,i],Z[j,i]))
        return V[i,j]
    for j,i in zip(*np.nonzero(K)): bm.faces.new((v(i,j),v(i+1,j),v(i+1,j+1),v(i,j+1)))
    bm.normal_update()
    return _finish_(nome,bm,mat,smooth=True,lm=lm,col=0)
def balla(x,y,z=0,rot=0,mat='paglia_b',l=.92,p=.46,h=.36,giri=2,seme=0,**k):
    """balla di paglia legata con lo spago"""
    r=random.Random(seme+int(x*31+y*17+z*7)); nx,ny,nz=16,9,8; o=bpy.data.objects; bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=9,use_grid_fill=True); q=[-l/2+l*(i+1)/(giri+1) for i in range(giri)]
    for v in bm.verts:
        c=v.co; x_,y_,z_=c.x*l,c.y*p,c.z*h; e=1+.035*math.sin(9*x_+seme)+.02*math.sin(23*y_+17*z_); s=min(abs(x_-a) for a in q); k_=1-.085*max(0,1-s/.07); sm=lambda u,w:u*(1-.055*(abs(w)*2)**6); c.x=sm(x_,max(abs(c.y),abs(c.z)))+r.uniform(-.006,.006); c.y=sm(y_*e*k_,abs(x_)/l)+r.uniform(-.006,.006); c.z=sm(z_*e*k_,abs(x_)/l)+r.uniform(-.006,.006)
    a=_finish_('balla',bm,mat,smooth=True,lm=k.pop('lm',26),grain=0,**k); O=[a]
    for g in q: w,t=p/2*.935,h/2*.935; O.append(tube('spago',[(g,-w,-t),(g,w,-t),(g,w,t),(g,-w,t)],.004,'spago',5,closed=True,lm=0,col=0,tl=4))
    return group(O,(x,y,z+h/2),(0,0,rot))
def assito(asse,c,rng,z0,z1,mat,larg=.17,fessura=.018,sp=.022,seme=1,buchi=(),nome='assito',lm=0,**k):
    """parete di assi verticali con le fessure: il sole ci passa in mezzo"""
    r=random.Random(seme); u=rng[0]; f=(lambda t,a,b:(t,a,b)) if asse==0 else (lambda t,a,b:(a,t,b))
    while u<rng[1]-.05:
        w=min(rng[1]-u,larg*r.uniform(.80,1.15)); g=fessura*r.choice((.5,.8,1,1.3,1.9)); a,b=u,u+w-g; seg=[(z0+r.uniform(-.01,.02),z1+r.uniform(-.02,.02))]
        for p,q,s,t in buchi:
            if a<q and b>p: seg=[(x,y) for A,B in seg for x,y in ((A,min(B,s)),(max(A,t),B)) if y-x>.05]
        d=r.uniform(-.004,.004)
        for A,B in seg: box(nome,f(c-sp/2+d,a,A),f(c+sp/2+d,b,B),mat,bevel=0,grain=2,lm=lm,col=0,**{'tl':2.6,**k})
        u+=w
def trave(p,q,b,h,mat,sm=.012,**k):
    """trave squadrata alla buona da p a q"""
    P,Q_=Vector(p),Vector(q); d=Q_-P; L=d.length; k.setdefault('lm',0); k.setdefault('tl',2.8); o=box('trave',(-L/2,-b/2,-h/2),(L/2,b/2,h/2),mat,bevel=sm,seg=2,grain=0,**k); e=d.to_track_quat('X','Z').to_euler(); c=(P+Q_)/2; o.matrix_world=Matrix.Translation(c)@e.to_matrix().to_4x4(); return o
def sparsi(nome,n,area,seme,scala=(.7,1.2),tris=1500,evita=(),parti=None,quota=lambda x,y:0,**k):
    """copie di un modello sparse a caso nell'area, lontano dalle scatole evita (x0,x1,y0,y1)"""
    r=random.Random(seme); src=load(nome); P=parti or list(src); c=0; t=0
    while c<n and t<n*40:
        t+=1; x,y=r.uniform(area[0],area[1]),r.uniform(area[2],area[3])
        if any(a<x<b and p<y<q for a,b,p,q in evita): continue
        parte(nome,r.choice(P),(x,y,float(quota(x,y))),(0,0,r.uniform(0,360)),r.uniform(*scala),tris=tris,esatto=True,**{'col':0,'tl':3,**k}); c+=1
# ---------------------------------------------------------------- abeti e festa
def _carta(bm,uv,r,p,d,su,s):
    """un rametto: cartoncino piegato con un quarto dell'atlante 2x2"""
    d=d.normalized(); q=d.cross(su)
    if q.length<1e-3: return
    q.normalize(); c=r.randrange(4); u0,v0=(c%2)*.5,(0 if c>1 else .5); giu=r.uniform(.03,.15)*s; L=[]
    for i in range(3): t=i/2; m=p+d*(s*t)-Vector((0,0,giu*t*t)); L.append((bm.verts.new(m-q*s*.5),bm.verts.new(m+q*s*.5),t))
    for a,b in zip(L,L[1:]):
        f=bm.faces.new((a[0],a[1],b[1],b[0]))
        for l,(g,h) in zip(f.loops,((0,a[2]),(1,a[2]),(1,b[2]),(0,b[2]))): l[uv].uv=(u0+.5*g,v0+.5*h)
def _gonfia(o,centro,su=.45):
    """normali che guardano in fuori da un centro (funzione punto -> centro): il fogliame prende luce come un volume"""
    me=o.data; N=[]
    for l in me.loops: v=me.vertices[l.vertex_index].co; n=v-centro(v); n.normalize(); n.z+=su; N.append(tuple(n.normalized()))
    me.normals_split_custom_set(N); return o
def abete(x,y,z,H,R_,seme=1,mat='rametto',legno='corteccia',fitto=1.0,foglia=.24,basso=.06,tl=9,rami=True,nome='abete'):
    """abete fatto di rametti. Ritorna le punte dei rami (punto, verso, altezza 0..1) per appenderci le cose"""
    r=random.Random(seme); bm=bmesh.new(); uv=bm.loops.layers.uv.verify(); punte=[]; Z=Vector((0,0,1)); O=Vector((x,y,z)); tube('tronco',[O,O+Z*H*.5,O+Z*H*.98],lambda t:max(.004,R_*.055*(1-.93*t)),legno,10,lm=0,col=0,tl=3); nw=max(7,int(H/(foglia*.52)))
    for i in range(nw):
        t=i/(nw-1); zz=H*(basso+(.95-basso)*t); L0=R_*(1-t)**.80+foglia*.35; nb=max(4,int((9.5-4.5*t)*fitto+.5)); a0=i*2.399+r.uniform(-.2,.2)
        for k in range(nb):
            az=a0+6.2832*k/nb+r.uniform(-.18,.18); L=L0*r.uniform(.84,1.05); el=rad(-3+40*t+r.uniform(-6,6)); h=Vector((math.cos(az),math.sin(az),0)); giu=.26*(1-t)*r.uniform(.7,1.3); P=lambda u:O+Z*(zz+L*u*math.sin(el)-giu*L*u*u+.10*L*u**4*(1-t))+h*(L*u*math.cos(el))
            if rami: tube('ramo',[P(0),P(.5),P(.96)],lambda u:max(.0016,.011*R_*(1-.85*u)*(1.2-t)),legno,5,lm=0,col=0,tl=6)
            u=.18 if t<.8 else .05; s0=foglia*(.72+.5*(1-t)); lato=1 if r.random()<.5 else -1
            while u<.99:
                p=P(u); tg=(P(min(1,u+.03))-P(u-.03)).normalized(); s=s0*(1.08-.42*u)*r.uniform(.85,1.15); d=Matrix.Rotation(rad(r.uniform(38,62))*lato,3,'Z')@tg; d.z-=.12; _carta(bm,uv,r,p,d,(Z+h*r.uniform(-.55,.55)+Vector((r.uniform(-.3,.3),r.uniform(-.3,.3),0))).normalized(),s)
                if r.random()<.35: _carta(bm,uv,r,p,tg+Z*r.uniform(-.5,.3),Vector((-h.y,h.x,r.uniform(-.3,.3))),s*.85)
                u+=s0*.24/L/max(.6,fitto); lato=-lato
            _carta(bm,uv,r,P(.86),(P(1)-P(.9)).normalized(),Z+h*r.uniform(-.3,.3),s0*.95); punte.append((P(1.0),h,t))
    for k in range(6): a=k*1.047; _carta(bm,uv,r,O+Z*H*.90,Z+Vector((math.cos(a),math.sin(a),0))*.24,Vector((math.cos(a+1.5),math.sin(a+1.5),0)),foglia*.55)
    _gonfia(_finish_(nome,bm,mat,uv=False,lm=0,col=0,tl=tl),lambda v:Vector((x,y,min(v.z,z+H*.9)-.25*H))); return punte
def festone(P,s=.12,mat='rametto',seme=1,fitto=1.0,chiuso=False,tl=9,su=.25):
    """ghirlanda di rametti lungo i punti P"""
    r=random.Random(seme); P=[Vector(p) for p in P]; P=P+[P[0]] if chiuso else P; bm=bmesh.new(); uv=bm.loops.layers.uv.verify(); Q=[]
    for a,b in zip(P,P[1:]):
        d=b-a; n=max(1,int(d.length/(s*.16)*fitto)); t=d.normalized(); x=t.orthogonal().normalized(); y=t.cross(x)
        for i in range(n): g=r.uniform(0,6.283); f=x*math.cos(g)+y*math.sin(g); p=a+d*((i+r.random())/n); _carta(bm,uv,r,p,t*r.choice((1,1,-1))*1.0+f*r.uniform(.45,1.1),t.cross(f)+f*r.uniform(-.4,.4),s*r.uniform(.75,1.15)); Q.append(p)
    M=lambda v:min(Q[::3],key=lambda p:(p-v).length_squared); return _gonfia(_finish_('festone',bm,mat,uv=False,lm=0,col=0,tl=tl),M,su)
def fila(P,passo,mats,luce,cavo='nero_c',pancia=.10,r=.011,lotto=0,ogni=1):
    """lampadine appese a un filo che fa la pancia fra i punti P. mats: materiali che si alternano; luce: {materiale: colore}"""
    i=0; Z=Vector((0,0,1))
    for a,b in zip(P,P[1:]):
        A,B=Vector(a),Vector(b); L=(B-A).length; n=max(2,round(L/passo)); f=lambda t:A+(B-A)*t-Z*(pancia*L/1.6*4*t*(1-t)); tube('cavo',[f(j/8) for j in range(9)],.0026,cavo,5,lm=0,col=0,tl=8)
        for j in range(n): p=f((j+.5)/n); m=mats[i%len(mats)]; cyl('cavo',(p.x,p.y,p.z-.016),r*.55,.018,cavo,seg=8,bevel=0,lm=0,col=0,tl=8); lathe('lucina',[(0,0),(r*.7,-r*.5),(r,-r*1.5),(r*.6,-r*2.6),(0,-r*3)],m,8,(p.x,p.y,p.z-.014),lm=0,col=0,lamp=1,tl=9); i%ogni==0 and lampada(p.x,p.y,p.z-.014-r*1.6,r,[c*ogni for c in luce[m]],lotto); i+=1
def cordone(P,w,h,mat='neve_g',seme=1,passo=.10,m=9,nome='neve_s'):
    """neve posata su una traversa: mezzo tondo irregolare lungo i punti P"""
    r=random.Random(seme); ph=[r.uniform(0,6.28) for _ in range(6)]; bm=bmesh.new()
    for a,b in zip(P,P[1:]):
        A,B=Vector(a),Vector(b); d=B-A; L=d.length; n=max(2,int(L/passo)); t=d.normalized(); q=Vector((-t.y,t.x,0)).normalized(); R=[]
        for i in range(n+1): s=L*i/n; e=min(1,min(s,L-s)/.05+.02); g=e*(.72+.20*math.sin(s*5.1+ph[0])+.14*math.sin(s*11.7+ph[1])+.08*math.sin(s*23+ph[2])); c=A+t*s; R.append([bm.verts.new(c+q*(w/2*math.cos(math.pi*j/m)*(1+.12*math.sin(s*8+ph[3]+j)))+Vector((0,0,1))*(h*g*max(0,math.sin(math.pi*j/m))**.7-.002)) for j in range(m+1)])
        for X,Y in zip(R,R[1:]):
            for j in range(m): bm.faces.new((X[j],Y[j],Y[j+1],X[j+1]))
    bm.normal_update(); fl=sum(f.normal.z for f in bm.faces)<0; fl and bmesh.ops.reverse_faces(bm,faces=bm.faces[:]); return _finish_(nome,bm,mat,smooth=True,lm=0,col=0,tl=2.5)
def sfera(nome,c,r,mat,n=20,m=12,sch=1.0,seme=0,ruga=0,**k):
    q=random.Random(seme); ph=[q.uniform(0,6.28) for _ in range(4)]; bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=m,radius=r)
    for v in bm.verts: g=1+ruga*(math.sin(7*v.co.x/r+ph[0])*math.sin(6*v.co.y/r+ph[1])+.6*math.sin(13*v.co.z/r+ph[2])); v.co=Vector((v.co.x*g,v.co.y*g,v.co.z*g*sch))
    k.setdefault('lm',0); k.setdefault('col',0); o=_finish_(nome,bm,mat,smooth=True,**k); move(o,c); return o
def calza(x,y,z,verso=1,h=.34,mat='lana_r',bordo='lana_b',rot=0,seme=0):
    """calza della befana, appesa per il risvolto; guarda verso +x"""
    O=[(-.055,0),(.055,0),(.060,-.55*h),(.075,-.70*h),(.155,-.80*h),(.185,-.90*h),(.165,-1.0*h),(.060,-1.02*h),(-.020,-.98*h),(-.060,-.86*h),(-.062,-.6*h)]; pts=[Vector((0,a*verso,b)) for a,b in O]; pts=spline([pts[-1]]+pts+[pts[0]],4)[4:-4]; n=len(pts); c=sum(pts,Vector())/n; bm=bmesh.new(); R=[]
    for t,s in ((-1,.0),(-.92,.55),(-.62,.86),(0,1.0),(.62,.86),(.92,.55),(1,.0)): R.append([bm.verts.new(Vector((.034*t,0,0))+c+(p-c)*max(s,.02)) for p in pts])
    for A,B in zip(R,R[1:]):
        for i in range(n): bm.faces.new((A[i],A[(i+1)%n],B[(i+1)%n],B[i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); a=_finish_('calza',bm,mat,smooth=True,lm=0,col=0); b=box('calza',(-.040,-.070,-.085),(.040,.070,.012),bordo,bevel=.022,seg=3,lm=0,col=0); c_=tube('calza',spline([(0,-.05,.0),(0,-.055,.045),(0,-.045,.06),(0,-.038,.0)],4),.004,bordo,6,lm=0,col=0); return group([a,b,c_],(x,y,z),(0,0,rot))
# ---------------------------------------------------------------- case abbandonate
def assi_sconnesse(rett,mat,k,larg=.135,seme=1,scarto=.0026,alzate=.07,z=0,lm=78,buchi=(),nome='floor'):
    """pavimento di assi vere, una per una: qualcuna si e imbarcata. Ogni asse e una superficie con la sua pendenza"""
    x0,x1,y0,y1=rett; r=random.Random(seme); bm=bmesh.new(); uv=bm.loops.layers.uv.verify(); s=1/MATS[mat]['size']; n=max(1,round((y1-y0)/larg)); w=(y1-y0)/n; g=.0022
    for j in range(n):
        a=x0-r.uniform(0,1.2); b0=y0+j*w
        while a<x1-1e-4:
            L=r.uniform(1.2,2.6); p,q=max(x0,a),min(x1,a+L); a+=L
            if q-p<.05: continue
            if any(p<h[1] and q>h[0] and b0+w/2>h[2] and b0+w/2<h[3] for h in buchi): continue
            za,zb=[z+max(-.004,min(.004,r.gauss(0,scarto))) for _ in (0,1)]
            if r.random()<alzate: e=r.uniform(.008,.013); za,zb=(za+e,zb) if r.random()<.5 else (za,zb+e)
            if q-p<.4: za=zb=(za+zb)/2
            u0,v0=r.random(),r.random(); V=[bm.verts.new((X,Y,Z)) for X,Y,Z in ((p+g,b0+g,za),(q-g,b0+g,zb),(q-g,b0+w-g,zb),(p+g,b0+w-g,za),(p+g,b0+g,z-.022),(q-g,b0+g,z-.022),(q-g,b0+w-g,z-.022),(p+g,b0+w-g,z-.022))]
            for f in ((0,1,2,3),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)):
                F_=bm.faces.new([V[i] for i in f])
                for l in F_.loops: c=l.vert.co; l[uv].uv=((c.x)*s+u0,(c.y+c.z)*s+v0)
            k and sup(k,za,x0=p-.004,x1=q+.004,y0=b0-.004,y1=b0+w+.004,sx=(zb-za)/(q-p),sotto=.35)
    bm.normal_update(); quad('w_sotto',[(x0,y0,z-.021),(x1,y0,z-.021),(x1,y1,z-.021),(x0,y1,z-.021)],'buio',lm=0,col=0,tl=9); return _finish_(nome,bm,mat,uv=False,lm=lm,col=0)
def ragnatela(P,centro=None,giri=11,mat='tela',seme=1,sp=.0007,pancia=.10,tl=9):
    """ragnatela tesa fra i punti P (in ordine attorno al centro): raggi e spirale di fili veri"""
    r=random.Random(seme); P=[Vector(p) for p in P]; C_=Vector(centro) if centro else sum(P,Vector())/len(P); bm=bmesh.new(); n=len(P); m=max(3,round(15/n)); R=[]
    for i in range(n):
        a,b=P[i],P[(i+1)%n]
        for j in range(m): t=j/m; q=a.lerp(b,t); R.append(q+(C_-q)*(.30*math.sin(math.pi*t)))
    N=(P[1]-P[0]).cross(P[2]-P[0]).normalized() if n>2 else Vector((0,1,0))
    def filo(a,b,w):
        d=(b-a)
        if d.length<1e-4: return
        s=d.cross(N)
        if s.length<1e-6: s=d.orthogonal()
        s=s.normalized()*w; V=[bm.verts.new(p) for p in (a-s,b-s,b+s,a+s)]; bm.faces.new(V); s2=N*w; V=[bm.verts.new(p) for p in (a-s2,b-s2,b+s2,a+s2)]; bm.faces.new(V)
    for q in R: filo(C_,q,sp*1.15)
    for i in range(n): filo(P[i],P[i]+(P[i]-C_)*.02,sp*1.6)
    for a,b in zip(R,R[1:]+[R[0]]): (a-b).length<.6 and filo(a,b,sp)
    prev=None; T=giri*len(R)
    for k in range(int(T*.10),T): # la spirale: fra un raggio e l'altro il filo pende verso il centro
        i=k%len(R); t=(k/T)*r.uniform(.965,1.0)
        if r.random()<.05: prev=None; continue
        p=C_+(R[i]-C_)*t
        if prev is not None: h=(prev+p)/2; h=h+(C_-h)*(pancia*.55); filo(prev,h,sp*.8); filo(h,p,sp*.8)
        prev=p
    return _finish_('ragnatela',bm,mat,lm=0,col=0,tl=tl)
def lenzuolo(nome,scatole,centro,misure,z,rot=0,mat='lenzuolo',passo=.040,frames=64,seme=1,rigonfio=(),cartella=None):
    """lenzuolo lasciato cadere davvero sopra scatole (x0,x1,y0,y1,z0,z1) e sfere (x,y,z,r). Il risultato si tiene da parte: si ricalcola solo se cambia qualcosa"""
    import hashlib,os; from furn import sim; from radice import RADICE; h=hashlib.md5(repr((scatole,centro,misure,z,rot,passo,frames,seme,rigonfio,2)).encode()).hexdigest()[:10]; D=RADICE+'build/lenzuola/'; os.makedirs(D,exist_ok=True); p=D+f'{nome}_{h}.npy'; nx,ny=int(misure[0]/passo),int(misure[1]/passo); bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=nx,y_segments=ny,size=.5); uv=bm.loops.layers.uv.verify(); s=1/MATS[mat]['size']; r=random.Random(seme)
    for f in bm.faces:
        for l in f.loops: l[uv].uv=(l.vert.co.x*misure[0]*s,l.vert.co.y*misure[1]*s)
    a=rad(rot)
    for v in bm.verts: x,y=v.co.x*misure[0],v.co.y*misure[1]; v.co=Vector((centro[0]+x*math.cos(a)-y*math.sin(a),centro[1]+x*math.sin(a)+y*math.cos(a),z+.006*r.random()))
    o=_finish_(nome,bm,mat,uv=False,smooth=True,lm=0,col=0,tl=1.6)
    if os.path.exists(p): o.data.vertices.foreach_set('co',np.load(p).ravel()); o.data.update(); return o
    K=[box('tmp',(b[0],b[2],b[4]),(b[1],b[3],b[5]),mat,bevel=.03,seg=3) for b in scatole]+[sfera('tmp',q[:3],q[3],mat,24,16) for q in rigonfio]+[box('tmp',(centro[0]-3,centro[1]-3,-.1),(centro[0]+3,centro[1]+3,.0),mat,bevel=0)]; bpy.context.view_layer.update(); o=sim(o,frames,K,mass=.25,stiff=12,bend=.25,dist=.008,quality=5); [bpy.data.objects.remove(k) for k in K]; q=np.empty(len(o.data.vertices)*3,'f4'); o.data.vertices.foreach_get('co',q); np.save(p,q.reshape(-1,3)); return o
def candela(x,y,z,h=.12,r=.013,forza=1.0,mat='cera',s=1.15,lotto=1,colata=True):
    """candela accesa: cera, stoppino, fiamma e luce"""
    q=random.Random(int(x*531+y*977+z*313)); lathe('candela',[(0,h-.004),(r*.55,h-.006),(r*.9,h),(r,h-.004),(r*1.02,h*.5),(r*1.06,0),(0,0)],mat,14,(x,y,z),lm=0,col=0,tl=3)
    if colata: [tube('candela',[(x+math.cos(a)*r*1.02,y+math.sin(a)*r*1.02,z+h-.002),(x+math.cos(a)*r*1.10,y+math.sin(a)*r*1.10,z+h*(1-l*.6)),(x+math.cos(a)*r*1.06,y+math.sin(a)*r*1.06,z+h*(1-l))],lambda t:.0022+.0014*t,mat,5,lm=0,col=0,tl=5) for a,l in [(q.uniform(0,6.28),q.uniform(.15,.6)) for _ in range(3)]]
    fiamma(x,y,z+h+.006,s,0); lampada(x,y,z+h+.006+.026*s,.020,[c*forza for c in (72,30,8.0)],lotto)
def candelabro(x,y,z,h=.42,braccia=4,R_=.15,rot=0,mat='ottone_v',forza=1.0,terra=False):
    """candelabro a bracci, da tavolo o da terra"""
    b=.115 if not terra else .17; lathe('candelabro',[(0,.004),(b,.0),(b*1.03,.010),(b*.72,.028),(b*.30,.045),(.012,.065),(.018,.10),(.010,.13),(.011,h*.55),(.019,h*.62),(.011,h*.68),(.012,h*.9),(.024,h*.96),(.026,h),(0,h)],mat,22,(x,y,z),lm=0,tl=2.5); candela(x,y,z+h,.10,.011,forza)
    for i in range(braccia): a=rad(rot+360*i/braccia); X,Y=x+R_*math.cos(a),y+R_*math.sin(a); tube('candelabro',spline([(x,y,z+h*.70),(x+R_*.45*math.cos(a),y+R_*.45*math.sin(a),z+h*.60),(x+R_*.92*math.cos(a),y+R_*.92*math.sin(a),z+h*.72),(X,Y,z+h*.86)],5),.0062,mat,7,lm=0,col=0,tl=4); lathe('candelabro',[(0,0),(.006,0),(.026,.012),(.027,.016),(.012,.016),(.013,.030),(0,.030)],mat,14,(X,Y,z+h*.86),lm=0,col=0,tl=4); candela(X,Y,z+h*.86+.026,.095,.011,forza*.8)
def zucca_intagliata(x,y,z,R_=.13,rot=0,sch=.80,seme=1,forza=1.0,mat='zucca_v'):
    """zucca con la faccia: gli intagli si vedono accesi. rot = dove guarda (gradi, 0 = est)"""
    n,m=70,18; bm=bmesh.new(); L=[]
    pt=lambda a,p,g=1:(R_*g*(.90+.10*abs(math.cos(a*5+.31))**.6)*math.sin(p)*math.cos(a),R_*g*(.90+.10*abs(math.cos(a*5+.31))**.6)*math.sin(p)*math.sin(a),R_*sch*math.cos(p)*(1-.16*math.exp(-(math.sin(p)/.28)**2)))
    for j in range(m+1): L.append([bm.verts.new(pt(6.2832*i/n,math.pi*j/m)) for i in range(n)])
    for A,B in zip(L,L[1:]):
        for i in range(n): bm.faces.new((A[i],B[i],B[(i+1)%n],A[(i+1)%n]))
    bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); o=[_finish_('zucca',bm,mat,smooth=True,lm=0,tl=1.5),tube('zucca',spline([(0,0,R_*sch*.80),(.004,0,R_*sch*1.0),(.022,.008,R_*sch*1.24)],5),lambda t:R_*.115*(1-.35*t),'picciolo',8,lm=0,col=0)]
    D=[[(-.52,1.28),(-.14,1.36),(-.30,1.06)],[(.52,1.28),(.14,1.36),(.30,1.06)],[(-.07,1.58),(.07,1.58),(.0,1.44)]]; B=[(-.62,1.72),(-.44,1.70),(-.40,1.80),(-.28,1.80),(-.24,1.72),(-.06,1.74),(-.03,1.84),(.08,1.84),(.12,1.74),(.28,1.72),(.32,1.81),(.42,1.80),(.46,1.70),(.62,1.70),(.46,1.98),(.22,2.08),(.18,1.98),(.05,1.99),(.02,2.10),(-.22,2.08),(-.46,1.98)]; D.append(B)
    for g,mt,e in ((1.006,'buio',1.13),(1.012,'faccia',1.0)): # orlo scuro, poi la luce
        for q in D:
            c=(sum(a for a,_ in q)/len(q),sum(p for _,p in q)/len(q)); bm=bmesh.new(); V=[bm.verts.new(pt(c[0]+(a-c[0])*e,c[1]+(p-c[1])*e,g)) for a,p in q]; f=bm.faces.new(V); f.normal_update(); bmesh.ops.triangulate(bm,faces=bm.faces[:]); bm.normal_update(); [t.normal_flip() for t in bm.faces if t.normal.x<0]; o.append(_finish_('zucca_f',bm,mt,lm=0,col=0,tl=9,**({'lamp':1} if mt=='faccia' else {})))
    group(o,(0,0,0),(0,0,rot)); group(o,(x,y,z+R_*sch*.86)); a=rad(rot); lampada(x+math.cos(a)*R_*1.35,y+math.sin(a)*R_*1.35,z+R_*sch*.80,.032,[c*forza for c in (15,5.2,.95)],1); return o
