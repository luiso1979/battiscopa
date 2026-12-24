"""baita la notte di Natale: soggiorno con albero e camino, cucina, e un giro fuori sulla terrazza innevata, una pista da bob con la curva di ghiaccio"""
from stanze import *; from stanze import _finish_
from furn import cushion
DIM=(0,0,14,11.5); BANDE=[-.14]; XA,XB,YA,YB,HK,SP=.4,10.4,3.7,11.1,2.62,.28; X0,X1=6.90,7.04; LUNA=(.34,-.84,.42); CIELO_DA='qwantani_night_puresky' # le stelle; il resto lo dipinge natale.py
SOLE=dict(dir=LUNA,col=(.050,.064,.096),hdri='baita_notte.hdr',k=.27,gira=0,tinta=(1,1,1),max=.30,vista=1.0,foto=1.6,sat=1.0,cielo='cielo_baita.jpg',fuori=[-.50,2.70,11.30,12.10],mappa=[8192,5120])
SALTA=('floor','suolo','w_','ceil','tetto','battiscopa','spalletta','davanzale','tappeto','tenda','abete','ramo','festone','cavo','lucina','pallina_s','neve_s','ghiacciolo','rotaia','riga','freccia','trave','stella','cuscino','calza','fuori','ghiaccio_p','cornice','manifesto')
OPACHI=('assi_i','tronchi_f','ceiling_assi','sasso','tetto_b'); DENTRO=[(XA,XB,YA,YB,-1,2.7)]
QUOTE=[(-.05,14.05,.05,11.55,-.22,.85)]
TEXTILE=dict(floor_assi=2048,suolo_neve=2048,ghiaccio_l=1024,tronchi_f=1024,assi_i=1024,ceiling_assi=1024,sasso=1024,rametto=1024,rametto_neve=512,tartan=512,quadretti=512,lana_r=512,lana_b=512,neve_g=512,montone=512)
nuovi(floor_assi=T_((.27,.148,.072),'wood_planks',1.55,rough=.85,nor=1.0,special=5,specchio=0,segni=0,grain='u'),suolo_neve=T_((.76,.81,.88),'acg:Snow010A',1.25,rough=.9,nor=1.0,special=5,specchio=0,segni=1),neve_g=T_((.76,.81,.88),'acg:Snow010A',.8,rough=.9,nor=1.2),ghiaccio_l=T_((.170,.235,.275),'acg:Ice002',1.3,rough=.20,nor=.10,special=5,specchio=1,segni=3),ghiaccio_c=C((.62,.72,.80),.07),
 assi_i=T_((.36,.205,.100),'wood_plank_wall',1.55,nor=1.2),tronchi_f=T_((.150,.082,.044),'wood_plank_wall',1.75,nor=1.5),ceiling_assi=T_((.27,.155,.078),'wood_planks',1.4,grain='u'),tetto_b=T_((.16,.09,.05),'wood_planks',1.4),trave_v=T_((.165,.095,.050),'rough_wood',.95,grain='v'),pino=T_((.42,.265,.135),'old_planks_02',.8,nor=.8),sasso=T_((.36,.325,.285),'stone_wall',1.15,nor=1.6),lastra=T_((.30,.285,.265),'plastered_stone_wall',1.1,nor=1.0),fuliggine=C((.018,.015,.013),.95),corteccia=T_((.125,.080,.050),'tree_bark_03',.45,nor=1.2),
 rametto=T('rametto',1,foglia=1,nor=.9,tint=(1.5,1.55,1.3)),rametto_neve=T('rametto_neve',1,foglia=1,nor=.9),lana_r=T_((.40,.022,.028),'knitted_fleece',.22,velluto=.45,nor=1.4),lana_b=T_((.74,.70,.62),'curly_teddy_natural',.30,velluto=.4,nor=1.1),tartan=T('tartan',.50,velluto=.35,rough=1),quadretti=T('gingham_check',.30,trans=.35),montone=T_((.72,.66,.56),'curly_teddy_natural',.34,velluto=.6,nor=1.2),
 rosso_m=C((.60,.012,.022),.13,1),oro=C((.88,.60,.22),.18,1),argento=C((.80,.80,.82),.15,1),verde_m=C((.018,.20,.065),.15,1),ferro_b=C((.045,.042,.040),.5),nero_c=C((.012,.022,.014),.6),carbone=C((.015,.015,.016),.6),carota=C((.72,.24,.03),.6),feltro=C((.022,.022,.026),.8),cera=C((.80,.72,.56),.4),smalto_r=C((.44,.030,.026),.3),pan=C((.36,.17,.06),.7),glassa=C((.86,.83,.78),.35),biscotto=C((.50,.27,.11),.8),
 lume_c=C((1,1,1),.5,emit=(17,8.8,3.1)),lume_r=C((1,1,1),.5,emit=(17,1.0,.45)),lume_v=C((1,1,1),.5,emit=(1.0,11.5,1.9)),lume_b=C((1,1,1),.5,emit=(1.2,3.6,19)),lume_g=C((1,1,1),.5,emit=(17,7.6,.9)),stella_o=C((1,1,1),.4,emit=(3.6,2.1,.62)),globo=C((1,1,1),.5,emit=(3.4,2.2,1.1)),brace=C((1,1,1),.6,emit=(-3.4,-.82,-.12)))
COL_L=dict(lume_c=(17,8.8,3.1),lume_r=(17,1.0,.45),lume_v=(1.0,11.5,1.9),lume_b=(1.2,3.6,19),lume_g=(17,7.6,.9))
TAPPETI={1:[.0072,.0240,.0046,'tappeto_baita_pelo.jpg',True],2:[.0072,.0110,.0029,'tappeto_baita_nordico.jpg']}; EMETTE={}; LAMPADA_MAX=8.0
SONDE=[[[XA,YA,0],[X0,YB,HK],[2.7,6.2,.75],[.2,3.5,-1],[X0+.06,11.4,3]],[[X1,YA,0],[XB,YB,HK],[8.72,5.2,.75],[X0+.06,3.5,-1],[10.5,11.4,3]],[[-30,-30,-1],[45,45,25],[12.2,3.6,.9],[-99,-99,-99],[99,99,99]]]
PE=(8.95,10.25,0,2.10); PS=(1.95,3.45,0,2.10); VP=(4.90,6.25,0,2.15); VPN=(9.35,10.55,0,2.04); FS1=(4.4,6.2,.85,2.02); FS2=(8.0,9.7,.95,2.02); FE1=(5.0,6.6,.95,2.02); FN1=(3.9,5.6,1.0,2.02); FO1=(9.0,9.9,1.0,1.95); ALB=(4.75,8.75); GIRO_R=.92
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,'f8')-a)/(b-a),0,1))
# ---------------------------------------------------------------- neve sulla terrazza: una pista scavata, piu alta ai lati
LANE=[(10.7,9.60),(11.45,9.50),(12.02,9.0),(12.30,8.2),(12.36,7.0),(12.32,5.6),(12.30,4.4),(12.18,3.4),(11.82,2.55),(11.10,2.0),(10.1,1.79),(8.9,1.75),(7.6,1.75),(6.3,1.75),(5.0,1.74),(3.95,1.84),(3.1,2.28),(2.76,2.9),(2.70,3.4)]
def _fitta(L,n=14):
    P=[Vector((*p,0)) for p in L]; return np.array([[p.x,p.y] for p in spline(P,n)])
LF=_fitta(LANE); ZG=-.100; GEL=((12.22,3.30,.56),(12.02,2.78,.60),(11.62,2.32,.58),(11.05,1.98,.50))
def lontano(x,y):
    s=np.broadcast(x,y).shape; X,Y=np.broadcast_to(x,s).reshape(-1),np.broadcast_to(y,s).reshape(-1); d=np.full(len(X),9e9)
    for a in range(0,len(LF),32): q=LF[a:a+32]; d=np.minimum(d,((X[:,None]-q[None,:,0])**2+(Y[:,None]-q[None,:,1])**2).min(1))
    return np.sqrt(d).reshape(s)
def gelo(x,y):
    """quanto si e dentro la lastra di ghiaccio (metri, positivo = dentro)"""
    q=np.full(np.broadcast(x,y).shape,-9.)
    for a,b,r in GEL: q=np.maximum(q,r-np.hypot(x-a,y-b))
    return q+.16*(ruvido(x,y,.33,41)-.5)+.07*(ruvido(x,y,.11,42)-.5)
def quota(x,y):
    x,y=np.asarray(x,'f8'),np.asarray(y,'f8'); d=lontano(x,y); bordo=sst(.42,1.18,d); z=-.088+bordo*(.235+.10*(ruvido(x,y,.75,31)-.5)+.05*(ruvido(x,y,.27,32)-.5))+(1-bordo)*(.012*(ruvido(x,y,.5,33)-.5)+.006*(ruvido(x,y,.14,34)-.5))
    z-=.010*np.exp(-((d-.10)/.035)**2)*(1-bordo) # due solchi lasciati dalle altre gare
    k=sst(8.35,7.42,x)*sst(7.30,7.36,x)*(1-sst(.40,.62,np.abs(y-1.75))); z+=.118*k # trampolino di neve
    g=gelo(x,y); z=z+(ZG-.007-z)*sst(-.10,.02,g)
    for dx,dy in ((np.maximum(0,x-10.68),np.maximum(0,np.abs(y-9.6)-.66)),(np.maximum(0,np.abs(x-2.70)-.76),np.maximum(0,3.42-y))): f=1-sst(.02,.98,np.hypot(dx,dy)); z=z*(1-f)-.0015*f # si raccorda alle soglie
    return z
CAMPI=[dict(rett=(.05,13.95,.10,3.60),s=.025,f=quota),dict(rett=(10.55,13.95,3.30,10.85),s=.025,f=quota)]
SOLATII=[(.1,13.9,.2,3.7,-.2,1.0),(10.5,13.9,3.4,10.8,-.2,1.0)]
fuori_z=lambda x,y:-1.05-.050*np.maximum(0,-y)-.030*np.maximum(0,x-14)-.02*np.maximum(0,-x)+.9*(ruvido(x,y,6.5,51)-.5)*sst(0,4,np.maximum(np.maximum(-x,x-14),np.maximum(-y,y-12)))+.25*(ruvido(x,y,1.7,52)-.5)
def casa():
    k=dict(batt=False,lm=50,sp=.10); pavimento((XA,X0,YA,YB),'floor_assi','legno',lm=88); pavimento((X1,XB,YA,YB),'floor_assi','legno',lm=88); pavimento((X0-.01,X1+.01,VP[0]-.02,VP[1]+.02),'floor_assi','legno',lm=60,nome='floor_s'); pavimento((X0-.01,X1+.01,VPN[0]-.02,VPN[1]+.02),'floor_assi','legno',lm=60,nome='floor_s'); pavimento((XB,XB+SP,PE[0]-.02,PE[1]+.02),'floor_assi','legno',lm=60,nome='floor_s'); pavimento((PS[0]-.02,PS[1]+.02,YA-SP,YA),'floor_assi','legno',lm=60,nome='floor_s')
    muro('s1',1,YA,(XA,X0),HK,'assi_i',1,[PS,FS1],**k); muro('o1',0,XA,(YA,YB),HK,'assi_i',1,[FO1],**k); muro('n1',1,YB,(XA,X0),HK,'assi_i',-1,[FN1],**k); muro('p1',0,X0,(YA,YB),HK,'assi_i',-1,[VP,VPN],**k); muro('p2',0,X1,(YA,YB),HK,'assi_i',1,[VP,VPN],**k); muro('s2',1,YA,(X1,XB),HK,'assi_i',1,[FS2],**k); muro('e2',0,XB,(YA,YB),HK,'assi_i',-1,[PE,FE1],**k); muro('n2',1,YB,(X1,XB),HK,'assi_i',-1,[],**k)
    stipite(0,X0,X1,*VP[:2],VP[3],'trave_v',t=.05); stipite(0,X0,X1,*VPN[:2],VPN[3],'trave_v',t=.02) # la seconda porta di solito e chiusa: la chiude il gioco
    for asse,p,v,q in ((0,XB,-1,PE),(1,YA,1,PS)): spalletta(asse,p,p-v*SP,q,'trave_v',lm=40); fascio(asse,p,*q,v,SP); mostra(asse,p,v,q[0],q[1],q[3],'trave_v',.12,.025); mostra(asse,p-v*SP,-v,q[0],q[1],q[3],'trave_v',.13,.03)
    for asse,p,v,q in ((1,YA,1,FS1),(0,XA,1,FO1),(1,YB,-1,FN1),(1,YA,1,FS2),(0,XB,-1,FE1)):
        finestra(asse,p,*q,v,SP,'pino',mur='trave_v',davanzale='pino',traverse=1); mostra(asse,p,v,q[0],q[1],q[3]-q[2],'trave_v',.09,.02,z0=q[2])
        a=[(q[0],q[2]+.0),(q[1],q[2]+.0)]; u=p-v*(SP+.05); cordone([(u,a[0][0]-.05,a[0][1]),(u,a[1][0]+.05,a[1][1])] if asse==0 else [(a[0][0]-.05,u,a[0][1]),(a[1][0]+.05,u,a[1][1])],.16,.075,seme=int(q[0]*10))
        # tendine a quadretti sulla meta alta
        t=p+v*.045; h=q[3]-.02; b=q[3]-.52; m=(q[0]+q[1])/2; f=(lambda u_,w:(t,u_,w)) if asse==0 else (lambda u_,w:(u_,t,w)); [telo([f(u0,h),f(u1,h),f(u2,b),f(u3,b)],'quadretti',.016,24,8,int(u0*7),'tenda') for u0,u1,u2,u3 in ((q[0]-.06,m-.02,m-.16,q[0]-.08),(m+.02,q[1]+.06,q[1]+.08,m+.16))]; tube('tenda',[f(q[0]-.12,h+.012),f(q[1]+.12,h+.012)],.010,'trave_v',8,lm=0,col=0)
    # fuori: tronchi
    k=dict(batt=False,lm=34,urti=False); a,b,c,d=XA-SP,XB+SP,YA-SP,YB+SP; muro('f_s',1,c,(a,b),HK+.35,'tronchi_f',-1,[PS,FS1,FS2],z0=-.3,**k); muro('f_e',0,b,(c,d),HK+.35,'tronchi_f',1,[PE,FE1],z0=-.3,**k); muro('f_n',1,d,(a,b),HK+.35,'tronchi_f',1,[FN1],z0=-.3,**{**k,'lm':0}); muro('f_o',0,a,(c,d),HK+.35,'tronchi_f',-1,[FO1],z0=-.3,**{**k,'lm':0})
    for x0,x1,y0,y1 in ((a,PS[0],c,YA),(PS[1],b,c,YA),(XB,b,YA,PE[0]),(XB,b,PE[1],d),(X0,X1,YA,VP[0]),(X0,X1,VP[1],VPN[0]),(X0,X1,VPN[1],YB),(a,XA,c,d),(XA,XB,YB,d)): urto(x0,x1,y0,y1,-.3,.95)
    # soffitto a travi, tetto carico di neve
    soffitto((XA,X0,YA,YB),HK,'ceiling_assi',lm=18); soffitto((X1,XB,YA,YB),HK,'ceiling_assi',lm=18); [trave((XA,y,HK-.10),(XB,y,HK-.10),.17,.20,'trave_v') for y in (4.55,5.95,7.35,8.75,10.15)]; trave((3.4,YA,HK-.32),(3.4,YB,HK-.32),.20,.24,'trave_v')
    m=(YA+YB)/2; e0,e1,x0,x1,zb,zt=c-.75,d+.75,a-.65,b+.65,2.60,4.55; plane_grid('tetto',2,HK+.12,(a,b),(c,d),[],'tetto_b',lm=0,col=0,tl=12)
    for y,s in ((e0,1),(e1,-1)):
        quad('tetto',[(x0,y,zb),(x1,y,zb),(x1,m,zt),(x0,m,zt)],'tetto_b',flip=s>0,lm=0,col=0); quad('tetto',[(x0,y,zb+.24),(x1,y,zb+.24),(x1,m,zt+.24),(x0,m,zt+.24)],'neve_g',flip=s<0,lm=0,col=0,tl=3); quad('tetto',[(x0,y,zb),(x1,y,zb),(x1,y,zb+.24),(x0,y,zb+.24)],'neve_g',flip=s<0,lm=0,col=0,tl=2); trave((x0,y+s*.03,zb-.03),(x1,y+s*.03,zb-.03),.05,.16,'trave_v'); [trave((x,y,zb-.05),(x,m,zt-.05),.10,.13,'trave_v',sm=0) for x in [x0+.35+i*1.02 for i in range(12)]]
        for x,q in ((x0,1),(x1,-1)): quad('tetto',[(x,y,zb),(x,m,zt),(x,m,zt+.24),(x,y,zb+.24)],'neve_g',flip=(s*q)<0,lm=0,col=0,tl=2); trave((x-q*.02,y,zb-.02),(x-q*.02,m,zt-.02),.05,.20,'trave_v')
    cordone([(x0,e0+.04,zb+.235),(x1,e0+.04,zb+.235)],.30,.10,seme=3); [quad('w_t',[(x,c,HK+.05),(x,d,HK+.05),(x,m,zt-.06)],'tronchi_f',flip=x<5,lm=0,col=0) for x in (a,b)]
    r=random.Random(9)
    for i in range(74): x=x0+.12+(x1-x0-.24)*i/73+r.uniform(-.05,.05); L=r.choice((.08,.12,.16,.24,.34))*r.uniform(.7,1.2); q=.006+.030*L; lathe('ghiacciolo',[(0,-L),(q*.35,-L*.62),(q*.72,-L*.28),(q,0),(0,.01)],'ghiaccio_c',7,(x,e0-.004,zb-.09),lm=0,col=0,tl=9)
def lucine():
    M=('lume_c','lume_r','lume_c','lume_v','lume_c','lume_b','lume_c','lume_g'); yb=3.42-.72; fila([(x,yb,2.50) for x in (-.1,1.8,3.7,5.6,7.5,9.4,11.2)],.30,('lume_c',),COL_L,pancia=.05,r=.012)
    P=[(.25,.36,.74)]+[(x,.36,.74) for x in np.linspace(1.95,13.6,8)]; fila(P,.42,M,COL_L,pancia=.10,r=.013); fila([(13.6,y,.74) for y in np.linspace(.36,10.6,7)],.42,M,COL_L,pancia=.10,r=.013)
    Z=[(10.72,9.0,2.42),(13.6,7.9,2.02),(10.72,6.4,2.42),(13.6,5.0,2.02),(10.72,3.6,2.42),(13.6,2.2,2.02)]; fila(Z,.36,M,COL_L,pancia=.16,r=.014); [trave((13.6,y,-.3),(13.6,y,2.06),.07,.07,'trave_v') for y in (7.9,5.0,2.2)]
def terrazza():
    k=dict(passo=.055); terreno((.12,13.88,.12,3.45),'suolo_neve',quota,lm=62,**k); terreno((10.66,13.88,3.45,10.80),'suolo_neve',quota,lm=62,**k); sup('neve',x0=.05,x1=13.95,y0=.10,y1=3.46,campo=0,sotto=.4); sup('neve',x0=10.66,x1=13.95,y0=3.44,y1=10.85,campo=1,sotto=.4)
    terreno((10.3,12.95,1.2,4.1),'ghiaccio_l',lambda x,y:np.full(np.shape(x),ZG),passo=.06,lm=0,nome='ghiaccio_p',dentro=lambda x,y:gelo(x,y)>-.13); [sup('ghiaccio',z=ZG,cx=a,cy=b,r=r,sotto=.4) for a,b,r in GEL]
    # parapetto di legno
    def tratto(P,h=.80):
        for (x0,y0),(x1,y1) in zip(P,P[1:]):
            L=math.hypot(x1-x0,y1-y0); n=max(1,round(L/1.65)); f=lambda t:(x0+(x1-x0)*t,y0+(y1-y0)*t); a=math.atan2(y1-y0,x1-x0); [box('palo',(f(i/n)[0]-.05,f(i/n)[1]-.05,-.35),(f(i/n)[0]+.05,f(i/n)[1]+.05,h+.06),'trave_v',bevel=.006,lm=30,grain=2) for i in range(n+1)]; [trave((x0,y0,z),(x1,y1,z),b,g,'trave_v',sm=0) for z,b,g in ((h,.11,.05),(.42,.05,.10),(.10,.05,.10))]; cordone([(x0,y0,h+.025),(x1,y1,h+.025)],.12,.065,seme=int(x0*3+y0)); cordone([(x0,y0,.47),(x1,y1,.47)],.06,.030,seme=int(x0*3+y0)+1)
            for i in range(n): p,q=f((i+.05)/n),f((i+.95)/n); trave((*p,.45),(*q,.77),.035,.05,'trave_v',sm=0,tl=5); trave((*p,.77),(*q,.45),.035,.05,'trave_v',sm=0,tl=5)
            urto_gir((x0+x1)/2,(y0+y1)/2,a,L/2+.05,.05,-.35,1.0)
    tratto([(.20,3.30),(.20,.30)]); tratto([(.20,.30),(13.65,.30)]); tratto([(13.65,.30),(13.65,10.65)]); tratto([(13.65,10.65),(10.75,10.65)])
    for a,b in (((.1,.05),(13.95,.13)),((13.87,.05),(13.95,10.85)),((.02,.05),(.13,3.45)),((10.7,10.79),(13.95,10.86))): box('fuori',(*a,-1.6),(*b,.02),'tronchi_f',bevel=0,lm=0,col=0,tl=4)
    # pupazzo di neve nell'angolo interno della curva
    x,y=11.02,3.02; z=float(quota(x,y))-.03; sfera('pupazzo',(x,y,z+.25),.29,'neve_g',28,18,.94,1,.012,tl=.8); sfera('pupazzo',(x,y,z+.64),.205,'neve_g',26,16,.95,2,.012,tl=.8); sfera('pupazzo',(x,y,z+.94),.145,'neve_g',24,14,1,3,.010,tl=.8); g=group([lathe('naso',[(0,.15),(.012,.09),(.019,.02),(.018,0),(0,-.01)],'carota',12,lm=0,col=0)],(0,0,0),(90,0,0)); H=Vector((.62,-.78,0)); w=math.degrees(math.atan2(H.y,H.x))+90; group(g,(x+H.x*.13,y+H.y*.13,z+.935),(0,0,w)); T=Vector((-H.y,H.x,0))
    for a,b in ((-.050,.985),(.050,.985)): sfera('occhio',tuple(Vector((x,y,z+b))+H*.128+T*a),.0125,'carbone',10,6)
    for i in range(6): a=(i-2.5)*.026; sfera('occhio',tuple(Vector((x,y,z+.875+6*a*a))+H*(.128-1.6*a*a)+T*a),.0075,'carbone',8,5)
    for i in range(3): sfera('occhio',tuple(Vector((x,y,z+.74-.085*i))+H*(.178+.012*i)),.0145,'carbone',10,6)
    cyl('cappello',(x,y,z+1.050),.165,.012,'feltro',seg=32,lm=0); cyl('cappello',(x,y,z+1.060),.105,.150,'feltro',seg=32,r2=.112,lm=0); cyl('cappello',(x,y,z+1.066),.1075,.030,'smalto_r',seg=32,r2=.1082,lm=0); cordone([(x-.09,y,z+1.212),(x+.09,y,z+1.212)],.19,.035,seme=4); tube('sciarpa',[(x+.132*math.cos(a),y+.132*math.sin(a),z+.815+.012*math.sin(3*a)) for a in [6.2832*i/22 for i in range(22)]],.030,'tartan',10,closed=True,lm=0); q=Vector((x,y,z+.80))+H*.15+T*.05; move(box('sciarpa',(-.034,-.012,-.30),(.034,.012,0),'tartan',bevel=.008,lm=0),(0,0,0),(-14,0,w)); move(bpy.context.collection.objects[-1],tuple(q))
    for s in (-1,1): A=Vector((x,y,z+.70))+T*s*.17; B=A+T*s*.26+Vector((0,0,.17))+H*.05; tube('braccio',spline([A,(A+B)/2+Vector((0,0,.03)),B],4),.0085,'corteccia',6,lm=0); [tube('braccio',[B,B+T*s*.05+Vector((0,0,.06*c+.02))+H*.03*c],.005,'corteccia',5,lm=0) for c in (-.5,.4,1.1)]
    urto_gir(x,y,.6,.25,.25,-.3,1.0)
    # catasta di legna, slitta e sci contro la parete
    r=random.Random(8); y0=3.20
    for j in range(8):
        for i in range(17-j%2): cyl('legna',(8.15+i*.108+(j%2)*.054,y0-.20,-.02+.055+j*.093),.051*r.uniform(.85,1.1),.42,'corteccia' if r.random()<.6 else 'pino',seg=9,axis=1,lm=0,tl=2)
    cordone([(8.08,3.17,.78),(9.95,3.17,.78)],.42,.10,seme=12); urto(8.08,9.98,2.96,3.42,-.3,.85)
    slitta(6.55,3.28); sci()
    for x,y,s in ((9.55,2.86,1),(5.15,.92,1),(11.05,7.85,1),(13.05,5.95,1),(3.75,3.10,1),(12.95,1.05,1),(11.02,5.0,1)): z=float(quota(x,y))-.01; model('wooden_lantern_01',(x,y,z),(0,0,x*70),.80,tris=5000,tl=2); cyl('candela',(x,y,z+.045),.026,.085,'cera',seg=16,lm=0,col=0); fiamma(x,y,z+.132,1.15,0); lampada(x,y,z+.165,.020,[26,11,2.9],1); urto_gir(x,y,rad(x*70),.10,.10,z,z+.5)
def slitta(x,y):
    """slitta di legno appoggiata al muro"""
    o=[]
    for s in (-1,1): o+=[tube('slitta',spline([(-.50,s*.17,.0),(.30,s*.17,.0),(.47,s*.17,.045),(.55,s*.165,.14),(.50,s*.16,.22)],5),.0125,'smalto_r',8,lm=0),*[box('slitta',(a-.014,s*.17-.012,.01),(a+.014,s*.17+.012,.15),'pino',bevel=.003,seg=1,lm=0) for a in (-.36,.0,.30)]]
    o+=[box('slitta',(a-.013,-.19,.145),(a+.013,.19,.165),'pino',bevel=.003,seg=1,lm=0) for a in (-.36,.0,.30)]+[box('slitta',(-.46,b-.033,.165),(.42,b+.033,.181),'pino',bevel=.004,seg=1,lm=0,grain=0) for b in (-.165,-.083,0,.083,.165)]; o.append(tube('slitta',spline([(.50,-.16,.22),(.62,-.08,.12),(.66,0,.05),(.62,.08,.12),(.50,.16,.22)],4),.006,'nero_c',6,lm=0)); group(o,(0,0,0),(0,-72,0)); group(o,(0,0,0),(0,0,90)); group(o,(x,y-.22,float(quota(x,y-.25))+.50)); urto(x-.22,x+.22,y-.30,y+.14,-.3,1.0)
def sci():
    for i,(x,a) in enumerate(((4.05,3),(4.17,-2))): P=spline([(0,0,0),(0,0,.9),(0,.005,1.45),(0,.05,1.66),(0,.10,1.72)],5); bm=bmesh.new(); R=[[bm.verts.new((s*(.040 if j<len(P)-3 else .040-.012*(j-len(P)+3)),p.y+t,p.z)) for s,t in ((-1,-.008),(1,-.008),(1,.008),(-1,.008))] for j,p in enumerate(P)]; [bm.faces.new((A[k],A[(k+1)%4],B[(k+1)%4],B[k])) for A,B in zip(R,R[1:]) for k in range(4)]; bm.faces.new(R[0][::-1]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); o=_finish_('sci',bm,'smalto_r',lm=0); move(o,(0,0,0),(-9,a,180)); move(o,(x,3.13,float(quota(x,3.1))-.03)); b=box('sci',(-.034,-.03,.72),(.034,.012,.90),'ferro_b',bevel=.004,lm=0); move(b,(0,0,0),(-9,a,0)); move(b,(x,3.13,float(quota(x,3.1))-.03))
    for x in (3.86,4.34): tube('sci',[(x,3.06,.02),(x+.03,3.38,1.22)],.007,'argento',7,lm=0); cyl('sci',(x+.03,3.38,1.10),.014,.14,'nero_c',seg=10,lm=0,col=0)
    urto(3.80,4.42,2.98,3.42,-.3,1.0)
def bosco():
    x0,x1,y0,y1=-46,60,-52,58; rett=((x0,x1,y0,-.02),(13.92,x1,-.02,y1),(x0,.05,-.02,y1),(.05,13.92,10.85,y1)); [terreno(r,'neve_g',fuori_z,passo=1.6 if r[1]-r[0]>20 else 1.2,lm=0,nome='fuori') for r in rett]
    for i,(x,y,H,R_) in enumerate(((-1.6,-1.9,3.9,1.35),(2.6,-3.6,5.2,1.75),(6.9,-2.6,3.4,1.25),(10.3,-4.4,5.8,1.9),(14.9,-2.2,4.4,1.5),(16.6,2.6,5.0,1.7),(15.9,7.2,3.8,1.35),(18.9,5.2,6.4,2.1),(-3.2,2.6,5.0,1.7),(17.5,10.6,5.6,1.9),(5.0,-8.2,6.6,2.1),(13.4,-8.6,6.8,2.2),(-6.0,-6.5,6.2,2.0),(12.4,13.8,5.4,1.8))): abete(x,y,float(fuori_z(np.array(x*1.),np.array(y*1.)))-.1,H,R_,30+i,'rametto_neve',fitto=.85,foglia=.46 if H<4.5 else .60,rami=False,tl=14,nome='abete_f')
def albero():
    x,y=ALB; z=.285; model('wooden_bucket_02',(x,y,0),(0,0,20),1.0,tl=2); cyl('terra',(x,y,.27),.27,.02,'soil',seg=32,lm=0); H,R_=2.18,.80; P=abete(x,y,z,H,R_,7,'rametto',fitto=1.35,foglia=.235,basso=.11); r=random.Random(11); M=('rosso_m','oro','rosso_m','argento','rosso_m','oro','verde_m')
    for i,(p,h,t) in enumerate(P):
        if t>.93 or r.random()<.36: continue
        q=r.uniform(.022,.034)*(1.15-.35*t); c=p-h*r.uniform(.0,.05)-Vector((0,0,.030+q)); m=M[i%7]; sfera('pallina_s',c,q,m,16,10,tl=9); cyl('pallina_s',(c.x,c.y,c.z+q*.96),q*.22,q*.24,'oro',seg=8,bevel=0,lm=0,col=0,tl=9)
    # il filo gira attorno all'albero
    N=104; L=[]
    for k in range(N): t=k/(N-1); a=k*.50+.3; rr=(R_*(1-t)**.80+.235*.35)*(.98+.05*math.sin(k*2.3)); L.append((x+rr*math.cos(a),y+rr*math.sin(a),z+H*(.115+.80*t)+.02*math.sin(k*1.7)))
    tube('cavo',L,.0022,'nero_c',4,lm=0,col=0,tl=9)
    for p in L: lathe('lucina',[(0,.004),(.006,.0),(.0085,-.010),(.005,-.021),(0,-.025)],'lume_c',7,p,lm=0,col=0,lamp=1,tl=9); lampada(p[0],p[1],p[2]-.011,.0085,[c*2.6 for c in COL_L['lume_c']])
    # stella in cima
    bm=bmesh.new(); V=[bm.verts.new((q*math.cos(a),0,q*math.sin(a))) for a,q in [(math.pi/2+math.pi*i/5,.105 if i%2==0 else .044) for i in range(10)]]; f,b=bm.verts.new((0,-.022,0)),bm.verts.new((0,.022,0)); [bm.faces.new((V[i],V[(i+1)%10],c)) for i in range(10) for c in (f,b)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); o=_finish_('stella',bm,'stella_o',lm=0,col=0,lamp=1); move(o,(x,y,z+H+.085),(0,0,-42)); lampada(x,y,z+H+.085,.05,[2.0,1.15,.36])
    # binario del trenino
    for q in (-.026,.026): tube('rotaia',[(x+(GIRO_R+q)*math.cos(a),y+(GIRO_R+q)*math.sin(a),.0075) for a in [6.2832*i/96 for i in range(96)]],.0024,'argento',5,closed=True,lm=0,col=0,tl=6)
    for i in range(84): a=6.2832*i/84; o=box('rotaia',(-.044,-.0065,0),(.044,.0065,.0052),'trave_v',bevel=0,lm=0,col=0,tl=6); move(o,(x+GIRO_R*math.cos(a),y+GIRO_R*math.sin(a),0),(0,0,math.degrees(a)))
    # regali grossi appoggiati al secchio, dalla parte opposta alla scorciatoia
    for a,q,b,h,m,n in ((62,.60,(.38,.30),.30,'carta_stelle','oro'),(118,.62,(.44,.34),.22,'carta_puntini','glassa'),(95,.60,(.26,.24),.52,'carta_fiocchi','argento'),(12,.56,(.30,.30),.34,'carta_righe','verde_m'),(165,.60,(.34,.26),.28,'carta_oro','rosso_m')): regalo(x+q*math.cos(rad(a)),y+q*math.sin(rad(a)),0,*b,h,m,n,a+r.uniform(-14,14)); urto_gir(x+q*math.cos(rad(a)),y+q*math.sin(rad(a)),rad(a),b[0]/2,b[1]/2,-.05,h)
CARTE=dict(carta_righe=.30,carta_stelle=.34,carta_fiocchi=.40,carta_puntini=.36,carta_oro=.34,carta_avana=.40); nuovi(**{n:T(n,s,rough=1.0,nor=.6) for n,s in CARTE.items()}); TEXTILE|={n:512 for n in CARTE}
def fiocco(z,s,mat):
    """fiocco con quattro asole e due code"""
    o=[]
    for a in (35,145,215,325): c=Vector((math.cos(rad(a)),math.sin(rad(a)),0)); o.append(tube('fiocco',spline([(0,0,z),tuple(c*s*.45+Vector((0,0,z+s*.42))),tuple(c*s*.95+Vector((0,0,z+s*.30))),tuple(c*s*.60+Vector((0,0,z+s*.04))),(0,0,z+.002)],5),lambda t:s*.085,mat,5,lm=0,col=0,tl=4))
    o.append(sfera('fiocco',(0,0,z+s*.10),s*.13,mat,10,7,tl=4)); return o
def regalo(x,y,z,l,w,h,carta,nastro,rot=0,lm=0,nome='regalo'):
    b=min(.03,l*.1); o=[box(nome,(-l/2,-w/2,0),(l/2,w/2,h),carta,bevel=.004,lm=lm),box(nome,(-b/2,-w/2-.002,-.0),(b/2,w/2+.002,h+.002),nastro,bevel=0,lm=0,col=0),box(nome,(-l/2-.002,-b/2,-.0),(l/2+.002,b/2,h+.002),nastro,bevel=0,lm=0,col=0),*fiocco(h,min(l,w)*.42,nastro)]; return group(o,(x,y,z),(0,0,rot))
def camino():
    X,Y=XA,7.0; box('focolare',(X,Y-1.0,0),(X+1.02,Y+1.0,.075),'lastra',bevel=.012,lm=60); [box('focolare',(X,Y+a,.075),(X+.62,Y+b,1.16),'sasso',bevel=.02,lm=50,grain=2) for a,b in ((-.86,-.50),(.50,.86))]; trave((X+.34,Y-1.02,1.27),(X+.34,Y+1.02,1.27),.72,.20,'trave_v',lm=50); box('focolare',(X,Y-.84,1.37),(X+.46,Y+.84,HK),'sasso',bevel=.015,lm=44); box('focolare',(X+.002,Y-.52,.075),(X+.03,Y+.52,1.2),'fuliggine',bevel=0,lm=0,col=0); urto(X,X+1.02,Y-1.0,Y+1.0,-.05,.08); urto(X,X+.64,Y-.88,Y+.88,-.05,.95)
    for s in (-1,1): tube('alare',spline([(X+.14,Y+s*.22,.15),(X+.44,Y+s*.22,.15),(X+.50,Y+s*.22,.20),(X+.51,Y+s*.22,.40)],4),.013,'ferro_b',8,lm=0); sfera('alare',(X+.51,Y+s*.22,.425),.026,'oro',14,9)
    for a,b,dx,t in ((4,.0,-.05,0),(-7,.0,.09,1),(14,.085,.02,2),(-24,.15,.0,3)): c=cyl('ceppo',(-.30,0,0),(.055,.050,.047,.040)[t],.60,'corteccia',seg=14,axis=0,lm=0,col=0); move(c,(0,0,0),(0,0,90+a)); move(c,(X+.30+dx,Y+.02*t,.215+b))
    r=random.Random(4); [move(box('brace',(-.022,-.017,-.013),(.022,.017,.013),'brace',bevel=.005,seg=1,lm=0,col=0,lamp=1),(X+.28+r.uniform(-.16,.16),Y+r.uniform(-.33,.33),.092+r.uniform(0,.012)),(r.uniform(-30,30),0,r.uniform(0,180))) for _ in range(34)]; [fiamma(X+.30+a,Y+b,.235,s,1) for a,b,s in ((0,0,1.55),(.03,.17,1.15),(-.03,-.18,1.25),(.05,-.06,.95),(.0,.30,.70),(.01,-.31,.72))]
    [lampada(X+.36,Y+b,h,.085,[c*k for c in (36,12.8,3.0)],1) for b,h,k in ((0,.46,1.0),(.20,.36,.55),(-.21,.38,.6))]
    # sulla mensola: ghirlanda, candele, orologio; sotto, le calze
    z=1.37; festone([(X+.62,Y-1.0+i*.1,z+.045+.018*math.sin(i*1.3)) for i in range(21)],.115,seme=3,fitto=1.3); fila([(X+.68,Y-1.0,z+.10),(X+.70,Y-.34,z+.07),(X+.70,Y+.34,z+.07),(X+.68,Y+1.0,z+.10)],.115,('lume_c',),COL_L,pancia=.05,r=.0075); q=random.Random(5); [sfera('pallina_s',(X+.655+q.uniform(-.03,.04),Y-.92+i*.185,z+.055+q.uniform(-.01,.03)),q.uniform(.019,.027),('rosso_m','oro','argento')[i%3],14,9,tl=9) for i in range(11)]
    model('mantel_clock_01',(X+.22,Y,z),(0,0,90),1.25,tris=9000,col=0); [(cyl('candela',(X+.24,Y+b,z),.030,h,'cera',seg=18,lm=0,col=0),fiamma(X+.24,Y+b,z+h+.006,1.25,0),lampada(X+.24,Y+b,z+h+.035,.022,[24,10.4,2.8],1)) for b,h in ((-.66,.17),(-.54,.11),(.55,.14),(.68,.20))]
    [calza(X+.735,Y-.72+i*.36,1.235,1,.33,*m,rot=(i-2)*4,seme=i) for i,m in enumerate((('lana_r','lana_b'),('tartan','lana_b'),('lana_r','lana_b'),('lana_b','lana_r'),('lana_r','lana_b')))]
    model('fancy_picture_frame_01',(X+.475,Y,2.02),(0,0,90),1.25,col=0)
    # cesta della legna e attizzatoi
    model('wicker_basket_01',(.78,8.42,0),(0,0,70),1.35); [move(cyl('ceppo',(-.19,0,0),.040,.38,'corteccia',seg=11,axis=0,lm=0,col=0),(.78+.05*(i%3-1),8.42+.05*(i//3)-.02,.13+.07*(i//3)),(0,0,62+i*7)) for i in range(5)]; urto(.55,1.02,8.16,8.70,-.05,.3)
def soggiorno():
    tappeto_tondo(2.42,7.02,1.02,1,alto=.022); tappeto((5.62,6.78,6.15,9.35),2,alto=.014)
    model('painted_wooden_sofa',(4.30,6.05,0),(0,0,-90),.92,tl=2.5);
    for y,m,s,a in ((5.20,'tartan',.42,10),(5.62,'lana_r',.38,-8),(6.62,'lana_b',.40,6),(6.98,'tartan',.40,-12)): o=cushion('cuscino',(s,.14,s),m,2.6,int(y*50),res=.03,lm=0); move(o,(0,0,0),(-16,a,0)); move(o,(0,0,0),(0,0,-90)); move(o,(4.38,y,.62))
    # angolo accanto al fuoco
    model('Rockingchair_01',(1.05,5.05,-.10),(0,0,165),1.0,tl=2); o=cushion('cuscino',(.40,.12,.40),'tartan',2.4,3,res=.03,lm=0); move(o,(1.03,5.10,.62),(-22,0,165)); model('painted_wooden_nightstand',(.72,4.10,0),(0,0,90),.95); model('vintage_oil_lamp',(.70,4.12,.59),(0,0,30),.62,col=0,skip=['flame']); sfera('globo',(.70,4.12,.86),.030,'globo',12,8,1.5,lamp=1); lampada(.70,4.12,.86,.035,[20,11.5,4.8])
    model('painted_wooden_cabinet',(.74,10.05,0),(0,0,90),.95,tl=2); z=1.12; model('book_encyclopedia_set_01',(.62,9.62,z),(0,0,90),.9,tris=6000,col=0); model('antique_ceramic_vase_01',(.66,10.45,z),(0,0,0),.72,tris=3000,col=0); festone([(.66+.02*math.cos(i),10.45+.02*math.sin(i),z+.30+.03*i) for i in range(8)],.16,seme=9,fitto=1.6)
    model('painted_wooden_shelves',(3.10,10.98,0),(0,0,0),1.0); model('chess_set',(3.10,10.90,1.13),(0,0,8),.72,tris=5000,col=0)
    # valigie, stivali, scatola delle decorazioni sotto la finestra
    model('vintage_suitcase',(4.95,3.98,0),(0,0,0),.62,tris=9000,tl=2); model('rubber_boots',(3.75,3.92,0),(0,0,12),.95,tris=6000); model('painted_wooden_stool',(6.52,4.15,0),(0,0,20),.95); model('jug_01',(6.52,4.15,.55),(0,0,40),1.1,col=0); festone([(6.50,4.15,.76+.02*i) for i in range(7)],.17,seme=12,fitto=1.8)
    ghirlanda(0,X0,-1,8.75,1.62,.27); ghirlanda(1,YA-SP,-1,(PS[0]+PS[1])/2,2.32 if 0 else 2.36,.20) if 0 else None
    # festoni e lucine sulla trave e attorno alla porta
    for x in (3.4,): [festone([(x+.0,YA+.2+i*.12,HK-.48-.06*abs(math.sin(i*.42))) for i in range(int((YB-YA-.4)/.12))],.12,seme=21,fitto=1.0)]; fila([(x,YA+.2+i*1.40,HK-.46) for i in range(6)],.30,('lume_c',),COL_L,pancia=.10,r=.009)
    bulbo(5.6,5.2,2.02,.040,(1.0,.64,.32),20,mat='globo'); lathe('paralume',[(.030,.13),(.055,.12),(.17,-.045),(.166,-.048),(.05,.112),(.03,.12)],'smalto_r',32,(5.6,5.2,2.04),lm=0,col=0); tube('cavo',[(5.6,5.2,2.16),(5.6,5.2,HK)],.004,'nero_c',6,lm=0,col=0)
def ghirlanda(asse,c,verso,u,w,r):
    f=(lambda t,a,b:(t,a,b)) if asse==0 else (lambda t,a,b:(a,t,b)); t=c+verso*.05; P=[f(t,u+r*math.cos(a),w+r*math.sin(a)) for a in [6.2832*i/28 for i in range(28)]]; festone(P,.115,seme=int(u*10),fitto=1.5,chiuso=True); q=random.Random(int(u*7)); [sfera('pallina_s',f(t+verso*.055,u+r*math.cos(a),w+r*math.sin(a)),q.uniform(.017,.025),('rosso_m','oro','rosso_m')[i%3],14,9,tl=9) for i,a in enumerate([6.2832*i/11+.2 for i in range(11)])]; o=fiocco(0,.13,'smalto_r'); group(o,(0,0,0),(90,0,0)); group(o,(0,0,0),(0,0,{(0,-1):-90,(0,1):90,(1,-1):0,(1,1):180}[(asse,verso)])); group(o,f(t+verso*.06,u,w-r-.0))
def cucina():
    x,y=8.72,7.30; z=.768; box('tavola',(x-.54,y-1.28,z-.045),(x+.54,y+1.28,z),'pino',bevel=.007,lm=60,grain=1); [box('tavola',(x+a*.46-.045,y+b*1.16-.045,0),(x+a*.46+.045,y+b*1.16+.045,z-.045),'pino',bevel=.008,lm=40,grain=2) for a in (-1,1) for b in (-1,1)]; [box('tavola',(x+a*.46-.013,y-1.12,z-.15),(x+a*.46+.013,y+1.12,z-.045),'pino',bevel=.003,seg=1,lm=0,grain=1) for a in (-1,1)]; [box('tavola',(x-.42,y+b*1.16-.013,z-.15),(x+.42,y+b*1.16+.013,z-.045),'pino',bevel=.003,seg=1,lm=0,grain=0) for b in (-1,1)]
    for a,b,q in ((7.80,6.62,90),(7.80,7.98,90),(9.64,6.62,-90),(9.64,7.98,-90)): model('painted_wooden_bench',(a,b,0),(0,0,q),(1.05,.86,.86),tl=2)
    box('tovaglia',(x-.24,y-1.24,z),(x+.24,y+1.24,z+.004),'tartan',bevel=0,lm=0,col=0); [box('tovaglia',(x-.24,y+s*1.24-.002,z-.20),(x+.24,y+s*1.24+.002,z+.003),'tartan',bevel=0,lm=0,col=0) for s in (-1,1)]
    model('carrot_cake',(x+.02,y-.72,z),(0,0,20),1.05,col=0); model('strawberry_chocolate_cake',(x-.02,y+.80,z),(0,0,40),1.0,tris=9000,col=0); lathe('panettone',[(0,.185),(.06,.180),(.105,.155),(.112,.13),(.098,.115),(.092,0),(0,0)],'pan',36,(x+.02,y+.02,z+.004),lm=0,col=0); lathe('panettone',[(0,.190),(.055,.187),(.090,.170),(.080,.168),(0,.180)],'glassa',30,(x+.02,y+.02,z+.004),lm=0,col=0)
    [(cyl('candela',(x+a,y+b,z+.004),.016,h,'cera' if i%2 else 'smalto_r',seg=16,lm=0,col=0),fiamma(x+a,y+b,z+h+.010,1.2,0),lampada(x+a,y+b,z+h+.038,.020,[25,10.8,2.9],1)) for i,(a,b,h) in enumerate(((.10,-.36,.20),(-.10,-.32,.15),(.09,.40,.16),(-.09,.44,.22)))]
    model('carved_wooden_plate',(x-.36,y-.35,z),(0,0,0),1.0,col=0); r=random.Random(3); [move(cyl('biscotto',(0,0,0),.026,.009,'biscotto',seg=6 if i%2 else 14,lm=0,col=0),(x-.36+r.uniform(-.055,.055),y-.35+r.uniform(-.055,.055),z+.020+.008*(i//4)),(r.uniform(-14,14),r.uniform(-14,14),r.uniform(0,90))) for i in range(12)]
    for a,b in ((-.40,.12),(.40,-.10),(.40,.50),(-.40,.62)): lathe('tazza',[(0,.004),(.030,0),(.036,.02),(.038,.082),(.034,.082),(.032,.02),(0,.012)],'smalto_r',20,(x+a,y+b,z),lm=0,col=0); lathe('tazza',[(0,.066),(.033,.066)],'pan',14,(x+a,y+b,z),lm=0,col=0); tube('tazza',spline([(x+a+.036,y+b,z+.065),(x+a+.062,y+b,z+.055),(x+a+.060,y+b,z+.03),(x+a+.036,y+b,z+.022)],4),.005,'smalto_r',6,lm=0,col=0)
    model('tea_set_01',(x+.0,y-1.08 if 0 else y+1.08,z),(0,0,90),.62,tris=9000,col=0)
    # lampada sul tavolo, con un rametto
    bulbo(x,y,1.62,.045,(1.0,.62,.30),40,mat='globo'); lathe('paralume',[(.03,.15),(.06,.14),(.23,-.05),(.225,-.053),(.055,.13),(.03,.14)],'smalto_r',40,(x,y,1.64),lm=0,col=0); tube('cavo',[(x,y,1.78),(x,y,HK)],.005,'nero_c',6,lm=0,col=0)
    # stufa di ghisa con il tubo, credenza, mensole
    model('barrel_stove',(9.92,10.66,0),(0,0,-35),.92,tl=2); tube('tubo',[(9.92,10.66,.78),(9.92,10.66,HK)],.062,'ferro_b',18,lm=0); cyl('tubo',(9.92,10.66,HK-.03),.10,.03,'ferro_b',seg=28,lm=0,col=0); lampada(9.68,10.34,.36,.03,[20,5.8,1.1],1); box('lastra',(9.46,10.30,0),(10.36,11.06,.012),'lastra',bevel=.003,lm=50)
    model('painted_wooden_cabinet',(8.45,10.76,0),(0,0,0),1.0,tl=2); z=1.18; model('jug_01',(8.1,10.74,z),(0,0,120),1.0,col=0); festone([(8.52+.12*math.cos(a),10.72+.10*math.sin(a),z+.02) for a in [6.2832*i/16 for i in range(16)]],.11,seme=33,fitto=1.5,chiuso=True); cyl('candela',(8.52,10.72,z),.034,.14,'smalto_r',seg=18,lm=0,col=0); fiamma(8.52,10.72,z+.146,1.3,0); lampada(8.52,10.72,z+.18,.022,[24,10.4,2.8],1)
    box('mensola',(7.05,8.05 if 0 else 6.55,1.50),(7.24,8.6,1.53),'pino',bevel=.004,lm=0,col=0); r=random.Random(6);
    for i in range(12): h=r.uniform(.10,.17); lathe('vasetto',[(0,0),(.040,0),(.043,.01),(.043,h*.76),(.034,h*.88),(.034,h),(0,h)],r.choice(('smalto_r','cera','pan','verde_m','glassa')),16,(7.15,6.68+i*.165,1.53),lm=0,col=0)
    model('painted_wooden_shelves',(10.24,7.75,0),(0,0,-90),1.0); model('bull_head',(10.36,8.35,1.72),(0,0,-90),.9,tris=7000,col=0) if 0 else None; model('painted_wooden_chair_01',(9.98,4.12,0),(0,0,-140),.95,tl=2); model('wooden_barrels_01',(0,0,-9),col=0) if 0 else None; ghirlanda(0,XB,-1,7.30,1.80,.24)
    festone([(X1+.3+i*.12,YA+.10,2.20-.10*abs(math.sin(i*.5))) for i in range(25)],.115,seme=41,fitto=1.0); fila([(X1+.3,YA+.14,2.22),(8.7,YA+.14,2.22),(XB-.25,YA+.14,2.22)],.24,('lume_c',),COL_L,pancia=.10,r=.009)
def segni():
    for i in range(9): striscia('riga',[(2.02+i*.145,5.10),(2.095+i*.145,5.10)],.10,'tape_white' if i%2 else 'tape_red',.0004)
def passi(): return [('casa',casa),('lucine',lucine),('terrazza',terrazza),('bosco',bosco),('albero',albero),('camino',camino),('soggiorno',soggiorno),('cucina',cucina),('segni',segni)]
def dettaglio(m): z=m[:,2]; q=(m[:,0]<-.2)|(m[:,0]>14.1)|(m[:,1]<-.1)|(m[:,1]>11.6); return np.where(q,2.0,np.where(z<.5,.10,np.where(z<1.3,.17,.34)))
INFO=dict(quote=[-.12,.05],cose=1,specchio=ZG,espo=[1.0,9],occhio=.55,tremola=.16,notte=dict(faro=.42),vampa=.38,neve=1,raggi=0)
FOTO_COSE=dict(regalo_a='mat:carta_righe',regalo_b='mat:carta_stelle',regalo_c='mat:carta_fiocchi',regalo_d='mat:carta_puntini',regalo_e='mat:carta_avana',ceppo='mat:corteccia',porta_b='mat:pino'); RUVIDE={}
def cose():
    nuovi(palla_t=C((1,1,1),.13,.92,modo=3),nastro_r=C((.50,.02,.03),.35),nastro_o=C((.86,.58,.22),.25,.8),nastro_b=C((.82,.80,.76),.4),zenzero=C((.40,.185,.065),.8),zucchero=C((.88,.86,.82),.5),neve_p=C((.80,.84,.90),.85),pigna_m=C((.17,.095,.05),.8),loco_r=C((.42,.022,.022),.22,0,vernice=1),loco_n=C((.020,.020,.023),.30),loco_v=C((.022,.13,.055),.25,0,vernice=1),loco_o=C((.88,.60,.22),.2,1),legno_g=C((.46,.27,.12),.6)); out={}
    def reg(l,w,h,c,n): o=regalo(0,0,-h/2,l,w,h,c,n); return o
    out['regalo_a']=reg(.30,.24,.20,'carta_righe','nastro_o'); out['regalo_b']=reg(.22,.16,.12,'carta_stelle','nastro_r'); out['regalo_c']=reg(.15,.15,.14,'carta_fiocchi','nastro_b'); out['regalo_d']=reg(.32,.20,.09,'carta_puntini','nastro_b'); out['regalo_e']=reg(.20,.20,.20,'carta_avana','nastro_r')
    o=[box('a',(-.016,-.60+i*.2+.001,-1.015),(.016,-.40+i*.2-.001,1.015),'pino',bevel=.004,seg=1,grain=2) for i in range(6)]+[box('a',(s*.026-.010,-.58,zz-.055),(s*.026+.010,.58,zz+.055),'pino',bevel=.004,seg=1,grain=1) for s in (-1,1) for zz in (-.70,.70)]+[tube('a',spline([(s*.018,.50,-.05),(s*.060,.50,-.045),(s*.060,.50,.105),(s*.018,.50,.11)],5),.008,'loco_n',8) for s in (-1,1)]; out['porta_b']=o
    out['pallina']=[sfera('p',(0,0,0),.036,'palla_t',26,16),cyl('p',(0,0,.034),.008,.009,'loco_o',seg=10)]
    out['ceppo']=[cyl('c',(0,0,-.15),.044,.30,'corteccia',seg=14)]; out['palla_neve']=[sfera('n',(0,0,0),.048,'neve_p',20,13,1,3,.02)]
    # pigna: scaglie a spirale
    g=[lathe('g',[(0,-.045),(.014,-.040),(.021,-.015),(.018,.018),(.008,.040),(0,.046)],'pigna_m',10)]
    for i in range(64): t=i/63; a=i*2.399; z=-.040+.080*t; q=.013+.018*math.sin(math.pi*min(1,.18+.82*(1-t)))*(1-.35*t); s=box('g',(-.0075,0,-.0016),(.0075,.0145,.0016),'pigna_m',bevel=0); move(s,(0,0,0),(28,0,math.degrees(a)-90)); move(s,(q*math.cos(a)*.72,q*math.sin(a)*.72,z)); g.append(s)
    out['pigna']=g
    # omino di pan di zenzero, disteso
    def estruso(P,h,mat): bm=bmesh.new(); f=bm.faces.new([bm.verts.new((a,b,-h/2)) for a,b in P]); f.normal_update(); f.normal.z>0 and f.normal_flip(); g_=bmesh.ops.extrude_face_region(bm,geom=[f]); [setattr(v.co,'z',h/2) for v in g_['geom'] if isinstance(v,bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bmesh.ops.triangulate(bm,faces=[q for q in bm.faces if len(q.verts)>4]); return _finish_('omino',bm,mat)
    P=[(.022*math.cos(a),.052+.022*math.sin(a)) for a in [rad(-50+i*28) for i in range(11)]]; P+=[(-.050,.030),(-.060,.020),(-.056,.008),(-.024,.008),(-.022,-.020),(-.036,-.058),(-.026,-.068),(-.012,-.062),(0,-.030),(.012,-.062),(.026,-.068),(.036,-.058),(.022,-.020),(.024,.008),(.056,.008),(.060,.020),(.050,.030)]
    out['omino']=[estruso(P,.013,'zenzero')]+[sfera('o',(a,b,.0070),.0030,'zucchero',8,5) for a,b in ((-.008,.058),(.008,.058),(0,.020),(0,.004),(0,-.012))]+[tube('o',[(-.010,.046,.0072),(0,.042,.0074),(.010,.046,.0072)],.0014,'zucchero',5)]+[tube('o',[(s*.050,.024,.0072),(s*.050,.012,.0072)],.0014,'zucchero',5) for s in (-1,1)]+[tube('o',[(s*.034-.006,-.055,.0072),(s*.034+.002,-.050,.0072)],.0014,'zucchero',5) for s in (-1,1)]
    # bastoncino di zucchero, disteso
    B=spline([(0,-.080,0),(0,.040,0),(.006,.066,0),(.026,.080,0),(.046,.066,0),(.050,.045,0)],6); n=len(B)-1; out['bastoncino']=[tube('b',[B[i],B[i+1]],.0085,'nastro_r' if (i//2)%2 else 'zucchero',10) for i in range(n)]
    # il trenino: locomotiva e due vagoni, lunghi verso +y, quota zero alle ruote
    def ruote(o,Y,r_,m='loco_n'): [o.extend([cyl('r',(s*.030-(.0035 if s<0 else 0),y,r_),r_,.0035,m,seg=18,axis=0,bevel=0),cyl('r',(s*.034-(.001 if s<0 else 0),y,r_),r_*.35,.001,'loco_o',seg=10,axis=0,bevel=0)]) for y in Y for s in (-1,1)]
    o=[box('l',(-.030,-.088,.020),(.030,.080,.032),'loco_n',bevel=.002,seg=1),cyl('l',(0,-.030,.058),.026,.105,'loco_r',seg=24,axis=1),cyl('l',(0,.075,.058),.022,.006,'loco_n',seg=24,axis=1),box('l',(-.033,-.088,.032),(.033,-.030,.090),'loco_r',bevel=.003,seg=1),box('l',(-.040,-.096,.090),(.040,-.022,.097),'loco_n',bevel=.003,seg=1),cyl('l',(0,.050,.080),.008,.030,'loco_n',seg=14,r2=.0135),sfera('l',(0,.012,.084),.012,'loco_o',14,9),sfera('l',(0,.082,.074),.0085,'led',12,8),box('l',(-.034,.078,.012),(.034,.086,.026),'loco_r',bevel=.002,seg=1)]+[cyl('l',(0,y,.058),.0268,.0035,'loco_o',seg=24,axis=1) for y in (-.018,.018,.054)]+[box('l',(s*.0336-.0004,-.074,.056),(s*.0336+.0004,-.044,.080),'led',bevel=0) for s in (-1,1)]+[tube('l',[(s*.0355,-.066,.018),(s*.0355,.030,.018)],.0018,'loco_o',6) for s in (-1,1)]; ruote(o,(-.066,-.018,.030),.018); ruote(o,(.062,),.011); out['loco']=o
    def vagone(m,carico): o=[box('v',(-.030,-.066,.018),(.030,.066,.026),'loco_n',bevel=.002,seg=1),box('v',(-.036,-.068,.026),(.036,.068,.030),m,bevel=.001,seg=1)]+[box('v',(s*.0345-.0015,-.068,.030),(s*.0345+.0015,.068,.058),m,bevel=.001,seg=1) for s in (-1,1)]+[box('v',(-.036,s*.0665-.0015,.030),(.036,s*.0665+.0015,.058),m,bevel=.001,seg=1) for s in (-1,1)]+[cyl('v',(0,-.080,.022),.003,.014,'loco_o',seg=8,axis=1)]; ruote(o,(-.044,.044),.012); return o+carico
    out['vagone_a']=vagone('loco_v',[box('v',(-.026,-.055,.030),(.010,-.012,.072),'loco_r',bevel=.001,seg=1),box('v',(-.010,-.0555,.030),(-.006,-.0115,.0726),'loco_o',bevel=0),box('v',(-.022,.002,.030),(.024,.050,.064),'nastro_b',bevel=.001,seg=1),box('v',(-.0005,.0015,.030),(.0035,.0505,.0646),'nastro_r',bevel=0),box('v',(.012,-.050,.030),(.030,-.020,.058),'loco_o',bevel=.001,seg=1)]); r=random.Random(2); out['vagone_b']=vagone('loco_r',[sfera('v',(r.uniform(-.02,.02),-.052+.026*i/1.6,.048+r.uniform(0,.016)),.0145,('loco_o','loco_r','loco_v','nastro_b')[i%4],12,8) for i in range(9)])
    return out
