"""casale di campagna: portico, aia, fienile, dispensa e cucina. Si passa dal sole pieno al buio con le gomme sporche"""
from stanze import *; from stanze import _finish_
from furn import cushion, socket
DIM=(0,0,17,14); BANDE=[0]; X1,Y1=17,14; HK=2.75; SP=.5
SOLE=dict(dir=(-.60,-.60,.53),col=(25.0,17.4,9.4),hdri='farm_sunset_4k.hdr',k=1.9,gira=-.228,tinta=(1.03,.99,.98),max=9.0,vista=.95,foto=.28,sat=1.35,cielo='cielo_casale.jpg',fuori=[-.6,-.6,17.6,14.6],raggi=[10.4,8.4,16.8,13.7],mappa=[7168,6144])
SALTA=('floor','suolo','w_','ceil','tetto','spalletta','davanzale','erba','assito','coppi','trave','paglia_s','riga','freccia','grass','dandelion','weed','sasso','impronta','filo','cipolla','spago')
OPACHI=('wall_calce','wall_sasso','wall_giallo','ceiling_tavole','coppi','buio'); DENTRO=[(.4,6.4,4.0,12.7,-1,3.3),(10.3,16.9,8.3,13.8,-1,4.4)]
QUOTE=[(-.1,17.1,-.1,14.1,-.12,.85)]
TEXTILE=dict(floor_cotto=2048,floor_portico=1024,suolo_ghiaia=2048,suolo_terra=2048,suolo_erba=1024,floor_paglia=1024,wall_calce=1024,wall_sasso=1024,wall_giallo=1024,paglia_b=1024,assi_fienile=1024,ceiling_tavole=1024,muretto=1024)
nuovi(floor_cotto=T_((.30,.135,.070),'terracotta_floor_tiles',1.9,rough=.95,nor=1.6,special=5,specchio=0,segni=0),floor_portico=T_((.36,.275,.20),'floor_bricks_02',1.5,rough=1.0,nor=1.3,special=5,specchio=0,segni=0),suolo_ghiaia=T_((.50,.455,.385),'gravel_floor_02',1.3,nor=1.6,special=5,specchio=0,segni=2),suolo_terra=T_((.37,.255,.150),'dirt_floor',1.9,nor=1.5,special=5,specchio=0,segni=2),suolo_campo=T_((.36,.285,.13),'withered_grass',3.5,nor=1.0),suolo_erba=T_((.215,.200,.085),'grass_path_2',2.0,nor=1.4,special=5,specchio=0,segni=2),floor_paglia=T_((.47,.375,.20),'thatch_roof_angled',.95,nor=1.5,special=5,specchio=0,segni=2),
 wall_calce=T_((.68,.625,.52),'worn_plaster_wall',2.6,nor=.9),wall_sasso=T_((.46,.375,.27),'old_stone_wall',2.1,nor=1.4),wall_giallo=T_((.62,.46,.25),'yellow_plaster',2.2,nor=.8),muretto=T_((.42,.355,.265),'rustic_stone_wall_02',1.5,nor=1.4),pietra=T_((.45,.40,.325),'plastered_stone_wall',1.1,nor=1.0),ceiling_tavole=T_((.30,.195,.115),'weathered_brown_planks',1.7,grain='u'),trave_v=T_((.185,.120,.072),'rough_wood',.95,grain='v'),assi_fienile=T_((.29,.225,.165),'wood_planks_dirt',1.3,nor=1.0),coppi=T_((.50,.205,.095),'clay_roof_tiles_02',1.5,nor=1.6),
 paglia_b=T_((.56,.440,.225),'thatch_roof_angled',.62,nor=1.6,grain='v'),spago=C((.62,.45,.22),.9),legno_t=T_((.29,.170,.090),'old_planks_02',.9,nor=.8),persiana=C((.075,.15,.105),.6),ferro_b=C((.05,.045,.04),.6),acqua=C((.060,.044,.028),.05,special=5,specchio=1,segni=3),acqua_v=C((.050,.036,.022),.035),buio=C((.02,.018,.016),.95),riga=C((.80,.77,.70),.75),neve_c=C((.8,.78,.7),.9),rosso_c=C((.42,.035,.02),.6),cera=C((.80,.62,.30),.45),aglio=C((.80,.76,.66),.6),salame=C((.30,.085,.055),.55),brace=C((1,1,1),.6,emit=(3.0,.75,.12)))
TAPPETI={}; EMETTE={}
SONDE=[[[.4,4.0,0],[6.4,8.6,2.75],[3.2,6.0,.7]],[[.4,8.72,0],[6.4,12.7,2.75],[3.4,10.6,.7]],[[10.3,8.3,0],[16.9,13.8,4.0],[13.6,9.6,.8]],[[.4,.6,0],[9.3,3.6,2.8],[5.4,2.2,.8],[.2,.2,-1],[9.4,3.62,3]],[[-30,-30,-3],[40,40,25],[12.6,3.4,1.1],[-99,-99,-99],[99,99,99]]]
sst=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,'f8')-a)/(b-a),0,1))
def quota(x,y):
    """terreno: piatto accanto ai muri e alle soglie, cunette e solchi nell'aia"""
    x,y=np.asarray(x,'f8'),np.asarray(y,'f8'); d=np.maximum(np.maximum(.3-x,x-9.35),np.maximum(.3-y,y-3.9)); m=sst(.03,.55,d); e=np.maximum(np.maximum(10.2-x,x-17),np.maximum(8.15-y,y-14)); m*=sst(.0,.40,e); h=np.maximum(np.maximum(.2-x,x-6.5),np.maximum(3.6-y,y-13)); m*=sst(.0,.35,h); m*=sst(.0,.5,16.95-x)*sst(0,.5,y-.05)
    z=.085*(ruvido(x,y,1.35,3)-.5)+.030*(ruvido(x,y,.42,5)-.5)+.007*(ruvido(x,y,.12,6)-.5)
    c=sst(10.55,10.75,x)*(1-sst(13.35,13.55,x))*sst(.9,1.3,y)*(1-sst(2.9,3.3,y)); z=z*(1-.7*c)+c*.021*(1-np.cos(2*math.pi*(x-10.65)/.62)) # cunette
    r=np.hypot(x-13.15,y-4.55); s=sst(13.9,14.6,x); z-=s*.030*np.exp(-((r-2.35)/.075)**2)+s*.030*np.exp(-((r-2.78)/.075)**2) # solchi del trattore
    p=np.hypot((x-14.1)/.62,(y-6.45)/.44); z=z*(1-np.exp(-p**4*.4)*.0)-.045*np.exp(-(p*1.05)**4) # conca della pozza
    return m*z
CAMPI=[dict(rett=(6.4,17.2,-.3,8.7),s=.025,f=quota),dict(rett=(6.2,10.6,8.5,14.2),s=.025,f=quota)]
SOLATII=[(-.6,17.6,-.6,14.6,-.1,2.6)]
GH=lambda x,y:-np.asarray(y)+3.55+.75*(ruvido(x,y,.9,11)-.5)+.35*(ruvido(x,y,.22,12)-.5)-.55*np.clip((x-13.6)/3,0,1)
PK=(1.10,2.40,0,2.05); PC=(2.55,3.95,0,2.15); PD=(9.98,11.30,0,2.05); FS=(12.45,14.45,0,2.55); FO=(10.55,12.35,0,2.35) # porte: dispensa-cucina, cucina-portico, dispensa-aia, fienile sud, fienile ovest
F1=(5.05,5.95,.95,2.0); F2=(4.9,5.8,1.0,2.0); F3=(5.4,6.6,.95,2.05)
def casa():
    a,b,c,d,e=.4,6.4,4.0,8.6,12.7; k=dict(batt=False,lm=52,sp=.10)
    pavimento((a,b,c,8.72),'floor_cotto','cotto',lm=108,ys=(8.6,)); pavimento((a,b,8.72,e),'floor_cotto','cotto',lm=88); pavimento((PC[0]-.02,PC[1]+.02,c-SP,c),'floor_cotto','cotto',lm=60,nome='floor_s'); pavimento((b,b+SP,PD[0]-.02,PD[1]+.02),'floor_cotto','cotto',lm=60,nome='floor_s')
    # cucina
    muro('k_s',1,c,(a,b),HK,'wall_calce',1,[PC,F1],**k); muro('k_o',0,a,(c,d),HK,'wall_calce',1,[(5.6,6.5,1.0,2.0)],**k); muro('k_e',0,b,(c,d),HK,'wall_calce',-1,[F3],**k); muro('k_n',1,d,(a,b),HK,'wall_calce',-1,[PK],**k)
    # dispensa
    muro('d_s',1,8.72,(a,b),HK,'wall_sasso',1,[PK],**k); muro('d_o',0,a,(8.72,e),HK,'wall_sasso',1,[],**k); muro('d_e',0,b,(8.72,e),HK,'wall_sasso',-1,[PD],**k); muro('d_n',1,e,(a,b),HK,'wall_sasso',-1,[F2],**k)
    stipite(1,d,8.72,*PK[:2],2.05,'legno_t',t=.05,cornici=(0,0))
    for asse,p,v,q,m in ((1,c,1,PC,'pietra'),(0,b,-1,PD,'pietra')): spalletta(asse,p,p-v*SP,q,m,lm=40)
    for asse,p,v,q in ((1,c,1,F1),(0,a,1,(5.6,6.5,1.0,2.0)),(0,b,-1,F3),(1,e,-1,F2)): finestra(asse,p,*q,v,SP,'legno_t',mur='wall_calce',davanzale='pietra',traverse=1)
    fascio(1,c,*PC,1,SP); fascio(0,b,*PD,-1,SP)
    # muri fuori, a vista dall'aia e dal portico
    k=dict(batt=False,lm=30,urti=False); muro('f_s',1,c-SP,(a-SP,b+SP),3.1,'wall_giallo',-1,[PC,F1],**k); muro('f_e',0,b+SP,(c-SP,e+SP),3.1,'wall_sasso',1,[PD,F3],**{**k,'lm':34}); muro('f_n',1,e+SP,(a-SP,b+SP),3.1,'wall_sasso',1,[F2],**{**k,'lm':0}); muro('f_o',0,a-SP,(c-SP,e+SP),3.1,'wall_sasso',-1,[(5.6,6.5,1.0,2.0)],**{**k,'lm':0})
    for x0,x1,y0,y1 in ((a-SP,PC[0],c-SP,c),(PC[1],b+SP,c-SP,c),(b,b+SP,c,PD[0]),(b,b+SP,PD[1],e+SP),(a,PK[0],d,8.72),(PK[1],b,d,8.72),(a-SP,a,c,e),(a,b,e,e+SP)): urto(x0,x1,y0,y1)
    for asse,p,s,q in ((1,c-SP,-1,PC),(0,b+SP,1,PD)): mostra(asse,p,s,q[0],q[1],q[3],'pietra',.16,.03)
    [box('persiana',(b+SP+.005,y0,F3[2]-.04),(b+SP+.045,y1,F3[3]+.04),'persiana',bevel=.004,lm=0,col=0) for y0,y1 in ((F3[0]-.62,F3[0]-.02),(F3[1]+.02,F3[1]+.62))]; [box('persiana',(b+SP+.045,y0+.05,F3[2]+.03+i*.062),(b+SP+.052,y0+.55,F3[2]+.07+i*.062),'persiana',bevel=0,lm=0,col=0) for y0 in (F3[0]-.62,F3[1]+.02) for i in range(17)]
    # soffitti a travi e tavole
    for y0,y1 in ((c,d),(8.72,e)): soffitto((a,b,y0,y1),HK,'ceiling_tavole',lm=16); [trave((x,y0-.05,HK-.085),(x,y1+.05,HK-.085),.13,.17,'trave_v') for x in (1.1,2.1,3.1,4.1,5.1,6.0)]
    trave((3.6,c,HK-.26),(3.6,d,HK-.26),.22,.24,'trave_v')
    # tetto di coppi
    z0,z1,m=2.95,4.65,(a+b)/2; [quad('coppi',p,'coppi',lm=0,col=0) for p in ([(a-1.0,c-1.0,z0-.15),(m,c-1.0,z1),(m,e+1.0,z1),(a-1.0,e+1.0,z0-.15)],[(m,c-1.0,z1),(b+1.0,c-1.0,z0-.15),(b+1.0,e+1.0,z0-.15),(m,e+1.0,z1)])]; plane_grid('tetto',2,HK+.18,(a-SP,b+SP),(c-SP,e+SP),[],'buio',lm=0,col=0,tl=12)
def anta_rustica(w,h,mat='legno_t'):
    o=[box('anta',(i*w/6+.002,-.035,.01),((i+1)*w/6-.002,0,h),mat,bevel=.003,seg=1,lm=0,grain=2) for i in range(6)]+[box('anta',(.04,-.060,z),(w-.04,-.035,z+.12),mat,bevel=.003,seg=1,lm=0,grain=0,col=0) for z in (.25,h-.4)]+[box('anta',(0,.0,z+.03),(w*.7,.006,z+.075),'ferro_b',bevel=0,lm=0,col=0) for z in (.25,h-.4)]; return o
def portico():
    x0,x1,y0,y1=.4,9.3,.75,3.5; pavimento((x0,x1,y0-.15,y1),'floor_portico','cotto',lm=104); pavimento((6.9,x1,y1,3.86),'floor_portico','cotto',lm=60,nome='floor_s')
    for x in (.62,3.50,6.38,9.10):
        y=.92; box('pilastro',(x-.19,y-.19,0),(x+.19,y+.19,2.28),'muretto',bevel=.012,lm=42,grain=2); box('pilastro',(x-.24,y-.24,0),(x+.24,y+.24,.16),'pietra',bevel=.02,lm=42); box('pilastro',(x-.23,y-.23,2.28),(x+.23,y+.23,2.36),'pietra',bevel=.012,lm=0,col=0)
    trave((.2,.92,2.48),(9.5,.92,2.48),.22,.24,'trave_v'); [trave((x,.45,2.62-.0),(x,3.52,3.18),.10,.13,'trave_v') for x in [.6+i*.78 for i in range(12)]]
    quad('ceil',[(.1,.35,2.70),(9.6,.35,2.70),(9.6,3.5,3.27),(.1,3.5,3.27)],'ceiling_tavole',flip=True,lm=16,col=0); quad('coppi',[(.0,.25,2.80),(9.7,.25,2.80),(9.7,3.5,3.40),(.0,3.5,3.40)],'coppi',lm=0,col=0); quad('coppi',[(.0,.25,2.70),(9.7,.25,2.70),(9.7,.25,2.81),(.0,.25,2.81)],'coppi',lm=0,col=0)
    # lato ovest chiuso, muretto fra i primi pilastri
    muro('p_o',0,.4,(.75,3.5),2.9,'wall_sasso',1,[],batt=False,lm=34,sp=.3); box('muretto',(.4,.60,0),(3.31,.84,.52),'muretto',bevel=.02,lm=40); box('muretto',(.36,.56,.52),(3.35,.88,.57),'pietra',bevel=.012,lm=40)
    # roba sotto il portico
    model('outdoor_table_chair_set_01',(7.75,3.02,0),(0,0,90),.88,tl=2); model('planter_box_02',(4.95,3.18,0)); model('wooden_broom',(2.18,3.40,.12),(-8,0,8),col=0); model('watering_can_metal_01',(4.02,3.28,0),(0,0,-120)); [model('planter_pot_clay',(x,3.24+.03*math.sin(x*9),0),(0,0,x*50),s) for x,s in ((1.45,1.0),(1.76,.8),(6.02,1.0))]; model('wicker_basket_02',(.86,3.05,0),(0,0,20)); model('concrete_cat_statue',(9.18,3.24,0),(0,0,200)); model('industrial_wall_sconce',(4.55,3.49,1.95),(0,0,180),col=0)
    group(anta_rustica(PC[1]-PC[0]-.04,2.10),(PC[1]-.02,3.56,0),(0,0,-8)) if 0 else group(anta_rustica(1.30,2.10),(PC[1]+.05,3.49,0),(0,0,4)); group(anta_rustica(1.24,2.0),(6.94,PD[1]+.04,0),(0,0,86))
def aia():
    k=dict(passo=.075); terreno((9.3,17.2,-.3,8.25),'suolo_ghiaia',lambda x,y:quota(x,y)+np.clip(GH(x,y)*.05,-.02,.007),lm=68,dentro=lambda x,y:GH(x,y)>-.22,**k); terreno((9.3,17.2,-.3,8.25),'suolo_terra',quota,lm=68,dentro=lambda x,y:GH(x,y)<.22,**k); terreno((6.9,9.3,3.86,8.25),'suolo_terra',quota,lm=62,**k); terreno((6.9,10.38,8.25,14.3),'suolo_erba',quota,lm=58,**k); terreno((9.3,9.3+.0,0,0),'suolo_terra',quota) if 0 else None
    sup('ghiaia',x0=9.3,x1=17.2,y0=-.3,y1=3.45,campo=0,sotto=.4); sup('terra',x0=9.3,x1=17.2,y0=3.45,y1=8.30,campo=0,sotto=.4); sup('terra',x0=6.88,x1=9.3,y0=3.86,y1=8.52,campo=0,sotto=.4); sup('terra',x0=6.88,x1=10.40,y0=8.5,y1=14.2,campo=1,sotto=.4); sup('ghiaia',x0=9.28,x1=9.32,y0=-.3,y1=3.9,campo=0,sotto=.4)
    # campagna attorno
    for r_ in ((-40,57,-40,-.3),(17.2,57,-.3,14.3),(-40,57,14.3,54),(-40,-.1,-.3,14.3)): x0,x1,y0,y1=r_; bm=bmesh.new(); f_=bm.faces.new([bm.verts.new(p) for p in ((x0,y0,-.03),(x1,y0,-.03),(x1,y1,-.03),(x0,y1,-.03))]); f_.normal_update(); _finish_('erba',bm,'suolo_campo',lm=0,col=0,tl=12)
    pavimento((-.1,9.3,-.3,.60),'suolo_erba','terra',lm=40,nome='floor_e')
    # muretti a secco attorno all'aia
    for a,b,h in (((-.1,-.28),(17.0,-.05),.62),((16.95,-.28),(17.2,8.2),.66)): box('muretto',(*a,-.05),(*b,h),'muretto',bevel=.03,lm=30); box('muretto',(a[0]-.03,a[1]-.03,h),(b[0]+.03,b[1]+.03,h+.055),'pietra',bevel=.015,lm=30)
    r=random.Random(3); [parte('rock_07','rock_07',(r.uniform(.5,16.6),.02+r.uniform(0,.06),float(quota(9.5,.1))),(0,0,r.uniform(0,360)),r.uniform(.5,1.1),tris=500,col=1) for _ in range(12)]
    # il pozzo, al centro
    x,y=12.95,4.65; lathe('pozzo',[(.52,-.08),(.56,0),(.54,.60),(.60,.62),(.60,.70),(.40,.70),(.40,.60),(.38,.1),(0,.1)],'muretto',40,(x,y,0),lm=44); urto_gir(x,y,0,.52,.52); urto_gir(x,y,rad(45),.52,.52)
    for s in (-1,1): trave((x+s*.50,y,.55),(x+s*.50,y,2.02),.10,.10,'trave_v',lm=0)
    cyl('pozzo',(x-.62,y,1.42),.055,1.24,'legno_t',seg=20,axis=0,lm=0,col=0); tube('pozzo',spline([(x+.62,y,1.42),(x+.72,y,1.42),(x+.74,y,1.30),(x+.74,y,1.18),(x+.86,y,1.16)],4),.012,'ferro_b',8,lm=0,col=0); tube('spago',[(x+.05,y,1.40),(x+.05,y,.98)],.008,'spago',6,lm=0,col=0); model('wooden_bucket_01',(x+.05,y,.70),(0,0,20),.8,col=0)
    for s in (-1,1): quad('coppi',[(x-.85,y,2.40),(x+.85,y,2.40),(x+.85,y+s*.62,1.92),(x-.85,y+s*.62,1.92)],'coppi',flip=s>0,lm=0,col=0); quad('coppi',[(x-.85,y,2.36),(x+.85,y,2.36),(x+.85,y+s*.62,1.88),(x-.85,y+s*.62,1.88)],'ceiling_tavole',flip=s<0,lm=0,col=0)
    # abbeveratoio, botti, ruota, legna, attrezzi
    box('vasca_p',(15.05,7.42,0),(16.75,8.05,.46),'pietra',bevel=.03,lm=44); box('acqua',(15.15,7.52,.40),(16.65,7.95,.415),'acqua_v',bevel=0,lm=0,col=0); urto(15.05,16.75,7.42,8.05,-.05,.5)
    model('wine_barrel_01',(10.35,7.70,0),(0,0,40),tl=2); model('wine_barrel_01',(11.15,7.86,0),(0,0,140),.9,tl=2); model('old_tyre',(9.85,.35,.30),(12,0,90),1); model('wooden_crate_01',(7.35,7.62,0),(0,0,80)); model('compost_bags',(8.0,8.9 if 0 else 6.2,.02),(0,0,75),.8); model('tree_stump_02',(9.15,13.2,.14),(0,0,30),.75,tris=9000,tl=2); model('wooden_axe',(9.15,13.2,.60),(0,-38,40),1,col=0); model('garden_gnome',(16.35,.62,float(quota(16.35,.62))),(0,0,-140),tris=9000,tl=2); model('rusted_spade_01',(16.80,2.6,.50),(0,-9,90),col=0); model('metal_trash_can',(7.4,4.55,0),(0,0,-90),.8) if 0 else None; model('garden_hose_wall_mounted_01',(6.92,4.75,1.0),(0,0,90),col=0)
    for i in range(3): model('planter_pot_clay',(7.22+.02*i,4.35+.42*i,.0),(0,0,i*70),(1.2,1,1.3)[i])
    # catasta di legna contro il muro
    r=random.Random(8)
    for j in range(5):
        for i in range(12-j%2): cyl('legna',(6.98,8.62+i*.105+(j%2)*.052-.45,.055+j*.092),.05*r.uniform(.85,1.08),.40,'trave_v' if r.random()<.5 else 'legno_t',seg=9,axis=0,lm=0,tl=2)
    urto(6.9,7.40,8.1,9.45,-.05,.55)
    # la pozzanghera nella conca
    bm=bmesh.new(); n=46; R_=[bm.verts.new((14.1+.60*(1+.10*math.sin(3*a+1)+.06*math.sin(7*a))*math.cos(a),6.45+.42*(1+.12*math.sin(2*a+.5)+.05*math.sin(5*a))*math.sin(a),-.0185)) for a in [6.2832*i/n for i in range(n)]]; bm.faces.new(R_); _finish_('acqua',bm,'acqua',lm=0,col=0,tl=4)
    # erba ai piedi dei muri e lungo i muretti
    q=lambda x,y:quota(x,y); G=dict(quota=q,tris=1100); g=['grass_medium_01_'+c for c in 'abcdefg']; src=[p for p in load('grass_medium_01')]
    sparsi('grass_medium_01',60,(.2,16.7,-.02,.26),1,(.9,1.9),parti=src,**G); sparsi('grass_medium_01',34,(16.55,16.93,.4,7.2),2,(.9,1.8),parti=src,**G); sparsi('grass_medium_01',46,(6.95,9.9,11.9,14.1),3,(1.0,2.0),parti=src,**G); sparsi('grass_medium_01',16,(6.92,7.10,4.0,8.0),4,(.7,1.3),parti=src,**G); sparsi('grass_medium_01',24,(7.5,10.2,8.45,9.4),5,(.8,1.6),parti=src,evita=[(7.0,7.6,8,9.6)],**G); sparsi('grass_medium_01',16,(9.8,10.3,8.5,10.3),6,(.9,1.7),parti=src,**G)
    sparsi('dandelion_01',9,(7.4,10.1,12.2,13.9),7,(.6,.9),quota=q,tris=1600); sparsi('weed_plant_02',14,(9.6,16.8,.15,.8),8,(.6,1.0),quota=q,tris=900); sparsi('weed_plant_02',8,(11.9,14.0,3.75,3.98),9,(.5,.8),quota=q,tris=900); sparsi('stone_01',26,(9.5,16.8,.3,8.0),10,(.25,.6),quota=lambda x,y:quota(x,y)-.012,tris=260,evita=[(9.4,16.2,1.1,3.2),(14.4,16.4,2.4,6.2),(12.6,15.4,5.2,8.2)]); [parte('shrub_02',p,(x,y,0),(0,0,a),s,tris=9000,col=0,tl=2) for p,x,y,a,s in (('shrub_02_a',17.9,3.2,20,.8),('shrub_02_b',18.2,6.4,120,.8),('shrub_02_a',3.0,-1.3,200,.7),('shrub_02_c',9.0,-1.2,60,.8),('shrub_02_b',14.6,-1.4,300,.8)) if p in load('shrub_02')]
def fienile():
    x0,x1,y0,y1=10.4,16.8,8.35,13.7; pavimento((x0,x1,y0,y1),'floor_paglia','paglia',lm=84); [pavimento(q,'floor_paglia','paglia',lm=50,nome='floor_s') for q in ((x0-.16,x0,FO[0]-.05,FO[1]+.05),(FS[0]-.05,FS[1]+.05,y0-.14,y0))]; H=3.0
    assito(1,y0,(x0,x1),.0,H+.05,'assi_fienile',.19,.030,seme=2,buchi=[(FS[0],FS[1],-1,FS[3])]); assito(0,x0,(y0,y1),.0,H-.02,'assi_fienile',.19,.034,seme=3,buchi=[(FO[0],FO[1],-1,FO[3])]); assito(1,y1,(x0,x1),.0,H,'assi_fienile',.19,.018,seme=4); assito(0,x1,(y0,y1),.0,H-.02,'assi_fienile',.19,.018,seme=5)
    for a,b,c,d in ((x0-.06,x0+.06,y0,FO[0]),(x0-.06,x0+.06,FO[1],y1),(x1-.05,x1+.1,y0,y1),(x0,FS[0],y0-.05,y0+.05),(FS[1],x1,y0-.05,y0+.05),(x0,x1,y1-.05,y1+.1)): urto(a,b,c,d)
    m=(x0+x1)/2
    for x in (x0+.10,m-1.02,m+1.02,x1-.10):
        for y in (y0+.10,y1-.10): trave((x,y,0),(x,y,H),.16,.16,'trave_v',lm=0,col=0)
    for y in (y0+.10,y0+1.85,y0+3.6,y1-.10): trave((x0,y,H-.05),(x1,y,H-.05),.18,.22,'trave_v'); trave((m,y,H),(m,y,H+1.25),.14,.14,'trave_v'); [trave((m,y,H+1.25),(m+s*3.55,y,H-.08),.13,.16,'trave_v') for s in (-1,1)]
    for s in (-1,1): quad('ceil',[(m,y0-.4,H+1.42),(m+s*3.7,y0-.4,H-.02),(m+s*3.7,y1+.4,H-.02),(m,y1+.4,H+1.42)],'ceiling_tavole',flip=s>0,lm=14,col=0); quad('coppi',[(m,y0-.5,H+1.55),(m+s*3.9,y0-.5,H+.02),(m+s*3.9,y1+.5,H+.02),(m,y1+.5,H+1.55)],'coppi',flip=s<0,lm=0,col=0)
    # timpani
    for y,sm in ((y0,6),(y1,7)): assito(1,y,(x0,x1),H,H+.01,'assi_fienile',.19,.02,seme=sm) if 0 else None
    r=random.Random(5); n=34; w=(x1-x0)/n
    for y in (y0,y1):
        for i in range(n): xx=x0+i*w; h=1.36*(1-abs((xx+w/2-m)/3.4)); h>.06 and box('assito',(xx+.008,y-.011,H-.02),(xx+w-.008,y+.011,H+h),'assi_fienile',bevel=0,grain=2,lm=0,col=0)
    # balle: catasta sul fondo, isola in mezzo, qualcuna spaiata
    for j in range(5):
        for i in range(6-(j>2)*2): balla(11.35+i*.95+(j%2)*.10,13.36-.02*(j%2),j*.355,r.uniform(-2,2),seme=i+j*7)
    for j in range(4):
        for i in range(3): balla(16.50,9.35+i*.96+(j%2)*.12,j*.355,90+r.uniform(-2,2),seme=40+i+j*5)
    for j in range(3):
        for i in range(2 if j<2 else 1): balla(13.02+(.03 if j%2 else 0),10.72+i*.50+(.24 if j==2 else 0),j*.355,r.uniform(-3,3),seme=70+i+j*3)
    balla(11.10,9.05,0,28,seme=90); balla(11.18,9.02,.355,-14,seme=91); balla(12.02,12.72,0,8,seme=92) if 0 else None
    urto(12.55,13.50,10.48,11.46,-.05,.75); model('wooden_ladder',(15.75,12.72,0),(0,0,200),1.2,tris=7000,tl=2) if 0 else None; model('wooden_barrels_01',(0,0,-9),col=0) if 0 else None; model('picke_dirty_01',(10.52,10.18,.55),(0,-8,90),col=0); model('horse_head',(10.44,9.4,1.75),(0,0,-90),1.1,col=0)
    # forcone e lanterna
    trave((11.05,8.52,.02),(11.32,8.44,1.45),.034,.034,'legno_t',sm=.012); [tube('ferro',spline([(11.32+q*.05,8.44,1.45),(11.33+q*.09,8.45,1.55),(11.34+q*.09,8.47,1.78)],4),.006,'ferro_b',6,lm=0,col=0) for q in (-1,-.33,.33,1)]
    # paglia sfusa: ciuffi di steli
    paglia_sfusa([(12.0,9.6,.9),(15.4,9.2,.9),(15.9,12.0,.8),(14.0,12.55,.9),(11.4,12.6,.8),(13.4,8.6,.9),(10.7,11.4,.7),(9.9,11.2,.5)],2600)
def paglia_sfusa(C,n):
    r=random.Random(4); bm=bmesh.new(); D=[]
    for i in range(n):
        x,y,s=r.choice(C); q=s*math.sqrt(r.random())*r.uniform(.6,1.3); a=r.uniform(0,6.28); px,py=x+q*math.cos(a),y+q*math.sin(a)
        if not(10.45<px<16.7 and 8.4<py<13.6) and not(9.3<px<10.4 and 10.6<py<12.2): continue
        l=r.uniform(.04,.13); t=r.uniform(0,6.28); z=float(quota(px,py))+.003+r.uniform(0,.008); up=r.uniform(-.006,.014); w=.0016; dx,dy=math.cos(t),math.sin(t); V=[(px-dx*l/2-dy*w,py-dy*l/2+dx*w,z),(px-dx*l/2+dy*w,py-dy*l/2-dx*w,z),(px+dx*l/2+dy*w,py+dy*l/2-dx*w,z+up),(px+dx*l/2-dy*w,py+dy*l/2+dx*w,z+up)]; bm.faces.new([bm.verts.new(v) for v in V])
    for f in bm.faces: f.normal_update(); f.normal.z<0 and f.normal_flip()
    _finish_('paglia_s',bm,'paglia_b',lm=0,col=0,tl=9)
def cucina():
    # tavolone rustico: ci si passa sotto per il lungo
    x0,x1,y0,y1=2.55,5.05,6.00,7.02; box('tavolo',(x0,y0,.735),(x1,y1,.79),'legno_t',bevel=.008,lm=60,grain=0); [box('tavolo',(x,y,0),(x+.085,y+.085,.735),'legno_t',bevel=.006,lm=40,grain=2) for x in (x0+.06,x1-.145) for y in (y0+.05,y1-.135)]; box('tavolo',(x0+.12,y0+.075,.62),(x1-.12,y0+.10,.735),'legno_t',bevel=.003,lm=0,grain=0); box('tavolo',(x0+.12,y1-.10,.62),(x1-.12,y1-.075,.735),'legno_t',bevel=.003,lm=0,grain=0)
    for x,y,a in ((3.05,5.62,176),(4.35,5.58,186),(3.2,7.42,4),(4.3,7.45,-8)): model('painted_wooden_chair_02',(x,y,0),(0,0,a),.86,tl=2)
    z=.79; model('wicker_basket_01',(3.5,6.5,z),(0,0,20),col=0); r=random.Random(2); [model('yellow_onion',(3.5+r.uniform(-.09,.09),6.5+r.uniform(-.06,.06),z+.05+r.uniform(0,.03)),(r.uniform(0,60),r.uniform(0,60),r.uniform(0,360)),1,tris=700,col=0) for _ in range(6)]; model('jug_01',(4.05,6.62,z),(0,0,40),col=0); model('CheeseBox_01',(4.45,6.35,z),(0,0,-15),col=0); lathe('forma',[(0,.09),(.13,.09),(.14,.08),(.14,.01),(.13,0),(0,0)],'cera',36,(2.95,6.62,z),lm=0,col=0); model('wooden_spoon',(3.9,6.3,z+.02),(0,0,70),col=0)
    # camino con la cappa, credenza, stufa
    X,Y=.4,7.35; box('focolare',(X,Y-.75,0),(X+.62,Y+.75,.32),'pietra',bevel=.02,lm=46); box('focolare',(X,Y-.75,.32),(X+.50,Y-.55,1.45),'pietra',bevel=.012,lm=40); box('focolare',(X,Y+.55,.32),(X+.50,Y+.75,1.45),'pietra',bevel=.012,lm=40); trave((X+.42,Y-.85,1.55),(X+.42,Y+.85,1.55),.22,.20,'trave_v'); bm=bmesh.new(); V=[bm.verts.new(p) for p in ((X,Y-.80,1.65),(X+.52,Y-.80,1.65),(X+.52,Y+.80,1.65),(X,Y+.80,1.65),(X,Y-.40,HK),(X+.26,Y-.40,HK),(X+.26,Y+.40,HK),(X,Y+.40,HK))]; [bm.faces.new([V[i] for i in f]) for f in ((0,1,5,4),(1,2,6,5),(2,3,7,6))]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); _finish_('cappa',bm,'wall_calce',lm=36,col=0); box('focolare',(X+.002,Y-.55,.32),(X+.02,Y+.55,1.5),'buio',bevel=0,lm=0,col=0)
    for a,b,t in ((10,.0,0),(-22,.05,1),(4,.10,2)): c=cyl('ceppo',(-.26,0,0),.045,.52,'trave_v',seg=12,axis=0,lm=0,col=0); move(c,(0,0,0),(0,0,90+a)); move(c,(X+.30,Y+.03*t,.37+b))
    r=random.Random(4); [move(box('brace',(-.02,-.015,-.012),(.02,.015,.012),'brace',bevel=.004,seg=1,lm=0,col=0,lamp=1),(X+.28+r.uniform(-.12,.12),Y+r.uniform(-.26,.26),.335),(r.uniform(-30,30),0,r.uniform(0,180))) for _ in range(18)]; [fiamma(X+.30+a,Y+b,.40,s,1) for a,b,s in ((0,0,1.0),(.02,.15,.7),(-.02,-.16,.75))]; lampada(X+.40,Y,.62,.08,[34,13,3.4]); urto(X,X+.64,Y-.77,Y+.77,-.05,.6)
    model('vintage_cabinet_01',(5.30,8.22,0),(0,0,0),(.92,.95,.92),tris=26000,tl=3); model('scandinavian_masonry_heater',(5.95,4.62,0),(0,0,-90),.0001) if 0 else None; model('wooden_barrels_01',(0,0,-9),col=0) if 0 else None
    # pentole di rame appese, trecce di cipolle, mensola
    tube('ferro',[(3.55,8.55,2.05),(4.15,8.55,2.05)],.008,'ferro_b',8,lm=0,col=0) if 0 else None; box('mensola',(.42,4.35,1.55),(.66,5.35,1.58),'legno_t',bevel=.004,lm=0,col=0); [model(n,(.54,y,1.58),(0,0,a),s,col=0) for n,y,a,s in (('brass_pot_01',4.55,20,.8),('metal_jug',4.90,60,.8),('jug_01',5.18,120,.8))]
    for i,y in enumerate((4.45,4.72,5.0,5.25)): model(('brass_pan_01','brass_pot_02','brass_pan_01','brass_pan_01')[i],(.46,y,1.30),(90,0,90),(.8,.7,.9,.65)[i],col=0)
    for x,yy in ((3.35,4.10),(2.2,8.52)): 
        for j in range(9): a=j*2.4; model('yellow_onion',(x+.05*math.cos(a),yy+.035*math.sin(a),2.18-j*.062),(r.uniform(0,90),0,j*40),1.05,tris=500,col=0)
        tube('spago',[(x,yy,2.5),(x,yy,1.65)],.007,'spago',5,lm=0,col=0)
    [lathe('salame',[(0,-.17),(.022,-.155),(.032,-.10),(.034,0),(.032,.10),(.022,.155),(0,.17)],'salame',14,(5.0+i*.13,6.51+.02*(i%2),2.18-.02*(i%2)),lm=0,col=0) for i in range(4)]; [tube('spago',[(5.0+i*.13,6.51,2.33),(5.0+i*.13,6.51,2.62)],.003,'spago',5,lm=0,col=0) for i in range(4)]
    for x,y in ((3.8,6.5),): lathe('lume',[(0,.10),(.05,.10),(.15,.0),(.145,-.004),(.045,.09),(0,.09)],'persiana',28,(x,y,1.62),lm=0,col=0); tube('filo',[(x,y,1.72),(x,y,HK-.1)],.004,'ferro_b',6,lm=0,col=0); bulbo(x,y,1.60,.032,(1.0,.72,.42),15)
def dispensa():
    y=12.32
    for i,x in enumerate((1.0,1.95,2.9)): model('wine_barrel_01',(x,y,0),(0,0,i*50),.92,tl=2)
    trave((3.75,12.45,.16),(6.2,12.45,.16),.16,.16,'trave_v',lm=0,col=1) if 0 else None; [box('scaffale',(3.70,12.28,zz),(6.25,12.68,zz+.035),'legno_t',bevel=.004,lm=40 if zz<1 else 0,col=1 if zz<.9 else 0) for zz in (.32,.86,1.40,1.94)]; [box('scaffale',(x-.03,12.30,0),(x+.03,12.36,2.0),'legno_t',bevel=.004,lm=0) for x in (3.74,4.98,6.21)]; r=random.Random(6)
    for zz in (.355,.895,1.435):
        x=3.90
        while x<6.05:
            t=r.random()
            if t<.35: lathe('forma',[(0,.10),(.13,.10),(.142,.085),(.142,.015),(.13,0),(0,0)],r.choice(('cera','aglio','cera')),30,(x+.05,12.48,zz),lm=0,col=0); x+=.32
            elif t<.75: h=r.uniform(.13,.19); lathe('vasetto',[(0,0),(.042,0),(.045,.01),(.045,h*.75),(.036,h*.86),(.036,h),(0,h)],r.choice(('salame','cera','persiana','rosso_c')),16,(x,12.45+r.uniform(-.05,.06),zz),lm=0,col=0); lathe('vasetto',[(.038,h*.88),(.038,h*1.02),(0,h*1.02)],'aglio',14,(x,12.45,zz),lm=0,col=0) if 0 else None; x+=.115
            else: model('metal_jug',(x+.04,12.46,zz),(0,0,r.uniform(0,360)),.8,tris=1500,col=0); x+=.24
    urto(3.7,6.25,12.28,12.7); model('wooden_crate_01',(5.95,9.15,0),(0,0,86),tl=2); r=random.Random(7); [model('sweet_potato',(5.95+r.uniform(-.12,.12),9.15+r.uniform(-.26,.26),.30+r.uniform(0,.05)),(r.uniform(0,90),r.uniform(0,90),r.uniform(0,360)),1.1,tris=400,col=0) for _ in range(14)]; model('spinning_wheel_01',(3.55,9.10,0),(0,0,80),.95,tris=9000,tl=2); model('ceramic_pot',(4.72,9.02,0),(0,0,30),.8); model('wicker_basket_02',(.75,11.3,0),(0,0,-30)); model('wooden_bucket_02',(.80,9.45,0),(0,0,20),.85,tl=2) if 0 else None
    bulbo(3.4,10.7,1.95,.035,(1.0,.70,.40),11); lathe('lume',[(0,.09),(.05,.09),(.14,.0),(.135,-.004),(.045,.08),(0,.08)],'persiana',28,(3.4,10.7,1.98),lm=0,col=0); tube('filo',[(3.4,10.7,2.07),(3.4,10.7,HK)],.004,'ferro_b',6,lm=0,col=0)
def segni():
    for i in range(12): striscia('riga',[(6.02,1.20+i*.17),(6.02,1.285+i*.17)],.10,'riga' if i%2 else 'persiana',.0004)
    for x,y,a in ((8.4,2.3,0),(4.8,6.51,0),(2.9,10.4,190)): freccia(x,y,a,'riga',.36,.04)
def passi(): return [('casa',casa),('portico',portico),('aia',aia),('fienile',fienile),('cucina',cucina),('dispensa',dispensa),('segni',segni)]
def dettaglio(m): z=m[:,2]; q=(m[:,0]<-.2)|(m[:,0]>17.3)|(m[:,1]<-.5)|(m[:,1]>14.4); return np.where(q,2.5,np.where(z<.5,.10,np.where(z<1.2,.18,.36)))
INFO=dict(quote=[-.1,.05],cose=1,specchio=-.0185,espo=[.22,10],occhio=.62,fango=[.23,.150,.082,.92])
FOTO_COSE=dict(ballina='mat:paglia_m',secchio='ph:wooden_bucket_01',cesto='ph:wicker_basket_01',cipolla='ph:yellow_onion',sasso='ph:rock_09'); RUVIDE={}
def cose():
    nuovi(zucca=C((.70,.23,.03),.45),picciolo=C((.22,.20,.07),.8),paglia_m=T_((.56,.440,.225),'thatch_roof_angled',.62),spago_m=C((.62,.45,.22),.9),pannocchia=C((.80,.55,.09),.5),foglia_s=C((.62,.55,.30),.85)); out={}
    out['secchio']=scansito('wooden_bucket_01',2200,.62); out['cesto']=scansito('wicker_basket_01',2600,.85); out['cipolla']=scansito('yellow_onion',700,1.1); out['sasso']=scansito('rock_09',600,1.0)
    def zucca(R_,sch,n=60,m=16):
        bm=bmesh.new(); L=[]
        for j in range(m+1):
            p=math.pi*j/m; row=[]
            for i in range(n): a=6.2832*i/n; c=.90+.10*abs(math.cos(a*5))**.6; row.append(bm.verts.new((R_*c*math.sin(p)*math.cos(a),R_*c*math.sin(p)*math.sin(a),R_*sch*math.cos(p)*(1-.16*math.exp(-(math.sin(p)/.28)**2)))))
            L.append(row)
        for A,B in zip(L,L[1:]):
            for i in range(n): bm.faces.new((A[i],B[i],B[(i+1)%n],A[(i+1)%n]))
        bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); o=[_finish_('zucca',bm,'zucca',smooth=True),tube('zucca',spline([(0,0,R_*sch*.80),(.004,0,R_*sch*1.0),(.018,.006,R_*sch*1.22)],5),lambda t:.012*(1-.35*t),'picciolo',8)]; return o
    out['zucca']=zucca(.105,.76); out['zucchetta']=zucca(.058,.80,40,12); q=balla(0,0,-.09,0,'paglia_m',.34,.18,.18,seme=3); [setattr(o.data.materials,'dummy',0) if 0 else None for o in q]; [o.data.materials.__setitem__(0,material('spago_m')) for o in q[1:]]; out['ballina']=q
    out['pannocchia']=[lathe('p',[(0,-.085),(.012,-.08),(.021,-.05),(.022,.02),(.016,.07),(0,.088)],'pannocchia',18)]; return out
