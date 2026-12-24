"""loft in un'ex officina: rettilineo sotto le vetrate, curve attorno ai pilastri, soppalco con salto sul divano"""
from stanze import *
from furn import tape, cushion, bookstack, bookrow, socket, terra
import random
DIM=(0,0,18,10.5); BANDE=[0]; X1,Y1,H=18,10.5,4.8; ZD=1.30
SOLE=dict(dir=(-.40,-.80,.47),col=(15.5,13.0,10.2),hdri='kloofendal_48d_partly_cloudy_puresky_2k.hdr',k=2.9,gira=-.174,tinta=(.98,1.0,1.05),max=9.0,cielo='cielo_loft.jpg',fuori=[-99,-.3,99,99],raggi=[-99,0,99,10.5],mappa=[8192,3072])
SALTA=('floor','w_','ceil','tetto','battiscopa','spalletta','davanzale','tappeto','lamiera','piano','seduta','pouf','nastro','riga','freccia','giunto')
OPACHI=('wall_mattoni','wall_bianchi','wall_calce','ceiling_legno','soil','facade')
DENTRO=[(-.31,18.31,-.31,10.81,-1,5.6)]; QUOTE=[(-.1,18.1,-.1,10.6,-.05,.78),(2.9,11.8,7.1,10.6,.6,2.15),(9.8,11.0,3.4,7.6,.3,2.1),(12.3,16.2,8.4,10.4,.3,1.3)]
TEXTILE=dict(floor_cemento=2048,wall_mattoni=1024,wall_bianchi=1024,wall_calce=1024,ceiling_legno=1024,lamiera=1024,cuoio=1024,noce=768)
nuovi(floor_cemento=T_((.205,.198,.186),'concrete_floor_worn_001',3.0,rough=.50,nor=.55,special=5,specchio=1,segni=0),wall_mattoni=T_((.40,.20,.135),'red_brick_03',1.12,nor=1.0),wall_bianchi=T_((.72,.71,.68),'painted_brick',1.45,nor=.9),wall_calce=T_((.70,.685,.65),'beige_wall_001',1.5,nor=.8),ceiling_legno=T_((.42,.33,.24),'brown_planks_03',1.6,grain='v'),
 lamiera=T_((.52,.52,.53),'acg:DiamondPlate008C',.62,metal=1,nor=1.3,rough=1.0),zoccolo_g=C((.16,.165,.165),.5),ferro=C((.055,.060,.062),.48,0),ferro_verde=C((.085,.155,.125),.42,0),zinco=C((.55,.56,.57),.42,1),cuoio=T_((.215,.092,.040),'brown_leather',.8,nor=.8,rough=.9),cemento_v=T_((.47,.465,.45),'acg:Concrete034',2.6,rough=.95,nor=.9),noce=T_((.20,.115,.065),'natural_walnut_veneer',1.0,grain='u'),riga=C((.62,.40,.035),.62),riga_bianca=C((.62,.61,.57),.6),giunto=C((.05,.048,.045),.8),kitchen_blu=C((.045,.075,.11),.36),lino=T_((.62,.60,.54),'rough_linen',.27),velluto_v=T_((.05,.16,.13),'cotton_jersey',.26),neon=C((1,1,1),.5,emit=(10,8.4,6.2)))
TAPPETI={1:[.0072,.0100,.0027,'tappeto_loft_persiano.jpg'],2:[.0072,.0150,.0036,'tappeto_loft_berbero.jpg']}
SONDE=[[[0,0,0],[18,10.5,4.8],[3.4,1.7,.9],[-1,-1,-9],[6.3,5.6,99]],[[0,0,0],[18,10.5,4.8],[9.2,1.6,.9],[6.3,-1,-9],[12.4,4.4,99]],[[0,0,0],[18,10.5,4.8],[15.8,3.6,1.0],[12.4,-1,-9],[19,8.2,99]],[[0,0,0],[18,10.5,4.8],[4.4,8.0,.9],[-1,5.6,-9],[7.6,11,99]],[[0,0,0],[18,10.5,4.8],[9.4,8.9,1.9],[7.6,7.2,1.25],[11.6,11,99]],[[8.2,7.4,0],[11.2,10.5,1.2],[9.6,8.4,.6],[7.9,7.2,-9],[11.3,11,1.25]],[[0,0,0],[18,10.5,4.8],[13.9,8.6,1.2],[11.3,8.2,-9],[19,11,99]],[[0,0,0],[18,10.5,4.8],[8.9,5.6,.9]]]
LUCERNARI=[(4.3,7.3,4.4,5.9),(12.0,15.0,4.4,5.9)]; VETRATE=[(1.15,4.25),(5.45,8.55),(9.75,12.85),(13.95,17.05)]
SOLATII=[(a,b,c,d,H,H+.5) for a,b,c,d in LUCERNARI]
def guscio():
    R=(0,X1,0,Y1); pavimento(R,'floor_cemento','cemento',lm=92); nomi=[(a,b,.72,3.95) for a,b in VETRATE]
    muro('sud',1,0,(0,X1),H,'wall_mattoni',1,nomi,matb='zoccolo_g',hb=.075,lm=42); muro('nord',1,Y1,(0,X1),H,'wall_bianchi',-1,[],matb='zoccolo_g',hb=.075,lm=42); muro('ovest',0,0,(0,Y1),H,'wall_calce',1,[],matb='zoccolo_g',hb=.075,lm=42); muro('est',0,X1,(0,Y1),H,'wall_mattoni',-1,[(4.35,7.43,0,2.42)],matb='zoccolo_g',hb=.075,lm=42); urto(X1,X1+.2,4.2,7.6)
    for a,b,c,d in nomi: finestrone(1,0,a,b,c,d,1,8,7,'ferro',apribile=(3,5,3,5)); spalletta(1,0,-.30,(a,b,c,d),'wall_calce',soglia='zinco')
    soffitto(R,H,'ceiling_legno',LUCERNARI,lm=16); involucro(0,0,X1,Y1,H,dict(s=nomi),buchi=LUCERNARI,mat='wall_calce')
    for a,b,c,d in LUCERNARI:
        for p in ([(a,c,H),(b,c,H),(b,c,H+.5),(a,c,H+.5)],[(b,d,H),(a,d,H),(a,d,H+.5),(b,d,H+.5)],[(b,c,H),(b,d,H),(b,d,H+.5),(b,c,H+.5)],[(a,d,H),(a,c,H),(a,c,H+.5),(a,d,H+.5)]): quad('spalletta',p,'wall_calce',flip=True,lm=20,col=0)
        for i in range(1,5): x=a+(b-a)*i/5; box('lucernario',(x-.02,c,H+.42),(x+.02,d,H+.46),'ferro',bevel=0,col=0)
        portale([a,c,H+.5],[b-a,0,0],[0,d-c,0],[0,0,-1])
    g=parte('rollershutter_door','rollershutter_door',(0,0,0),esatto=True,col=0); [move(o,(0,0,0),(0,0,0),(3.06/1.08,1,1)) for o in g]; group(g,(X1+.02,5.89,0),(0,0,-90)); mostra(0,X1,-1,4.35,7.43,2.42,'ferro',.10,.02)
    for x in (2.75,6.95,11.2,15.45): capriata(0,Y1,x,H-.62,.52,9,'ferro_verde')
    for y in (2.6,7.9): putrella((0,y,H-.70),(X1,y,H-.70),.18,.10,.01,'ferro_verde',tl=3,col=0)
    for x,y in COL: colonna(x,y,H-.62 if (x,y)!=COL[2] else H-.62,b=.18,mat='ferro_verde')
COL=[(2.75,3.0),(6.95,5.75),(11.32,7.28),(2.8,8.02),(15.45,2.45),(15.45,7.75)]
def soppalco():
    x0,x1,y0,y1=8.2,11.2,7.4,10.46; z=ZD; box('lamiera',(x0,y0,z-.012),(x1,y1,z),'lamiera',bevel=0,lm=110,col=0,grain=0); sup('lamiera',z,x0=x0-.01,x1=x1,y0=y0,y1=y1); urto(x0,x1,y0,y1,z-.10,z-.004)
    for y in (y0+.06,8.42,9.44,y1-.06): putrella((x0,y,z-.08),(x1,y,z-.08),.13,.075,.008,'ferro',tl=2.5,col=0)
    for x in (x0+.04,9.7,x1-.04): putrella((x,y0,z-.20),(x,y1,z-.20),.13,.075,.008,'ferro',tl=2.5,col=0)
    for x in (x0+.06,x1-.06):
        for y in (y0+.06,8.40,y1-.08): putrella((x,y,0),(x,y,z-.26),.10,.10,.008,'ferro',su=(0,1,0),lm=50,col=1); box('piastra',(x-.09,y-.09,0),(x+.09,y+.09,.012),'ferro',bevel=.001,lm=50)
    h=.92; ringhiera([(x0,y0,z),(10.04,y0,z)],h,'ferro'); ringhiera([(10.76,y0,z),(x1,y0,z),(x1,8.62,z)],h,'ferro'); ringhiera([(x1,9.68,z),(x1,y1-.02,z)],h,'ferro'); ringhiera([(x0,y0,z),(x0,8.80,z)],h,'ferro'); ringhiera([(x0,9.50,z),(x0,y1-.02,z)],h,'ferro')
    rampa('lamiera',(3.30,9.15,0),(8.21,9.15,z),.64,'lamiera','lamiera',.006,'ferro',.04); rampa('lamiera',(10.4,3.60,0),(10.4,7.41,z),.68,'lamiera','lamiera',.006,'ferro',.04)
    for x in (4.6,5.8,7.0): zz=(x-3.3)/4.91*z-.02; [putrella((x,y,0),(x,y,zz),.05,.05,.005,'ferro',su=(0,1,0),lm=40,col=1) for y in (8.90,9.40)]; box('traversa',(x-.02,8.86,zz-.04),(x+.02,9.44,zz),'ferro',bevel=0,col=0)
    for y in (4.7,5.8,6.7): zz=(y-3.6)/3.81*z-.02; [putrella((x,y,0),(x,y,zz),.05,.05,.005,'ferro',lm=40,col=1) for x in (10.12,10.68)]; box('traversa',(10.08,y-.02,zz-.04),(10.72,y+.02,zz),'ferro',bevel=0,col=0)
    rampa('lamiera',(10.72,9.15,z),(11.46,9.15,z+.062),.86,'lamiera','lamiera',.010,None,invito=.02) # trampolino
    for y in (8.80,9.50): tape('nastro',[(10.2,y),(11.2,y)],.035,'riga',z+.0006)
    bpy.data.objects['nastro'].data.update()
    # sotto: scaffali e magazzino
    model('steel_frame_shelves_01',(9.55,10.18,0),(0,0,180),(.23,.09,.050),tris=3000)
    parte('steel_frame_shelves_03','steel_frame_shelves_03',(9.6,10.12,0),(0,0,180),(1.0,.8,.52),esatto=True); model('wooden_crate_01',(8.95,8.15,0),(0,0,8)); model('wooden_crate_02',(9.45,8.05,0),(0,0,96),.9); model('metal_toolbox',(8.95,8.12,.35),(0,0,20),tris=5000,col=0); model('Barrel_01',(8.62,9.95,0),(0,0,40)); model('barrel_03',(10.85,9.95,0),(0,0,10)); model('metal_jerrycan',(10.75,8.15,0),(0,0,70),tris=5000)
def salotto():
    # divano basso senza braccioli lungo il muro: ci si atterra sopra
    x0,x1,y0,y1=12.70,15.10,8.72,9.70; box('divano',(x0+.02,y0+.03,.10),(x1-.02,y1+.22,.28),'cuoio',bevel=.02,seg=3,lm=60,grain=0); box('schienale',(x0+.03,y1+.02,.24),(x1-.03,y1+.26,.74),'cuoio',bevel=.05,seg=5,lm=60,grain=0)
    for i in range(3): w=(x1-x0)/3; s=cushion('seduta',(w-.006,y1-y0-.01,.17),'cuoio',2.4,40+i,lm=80); move(s,(x0+w*(i+.5),(y0+y1)/2,.28+.085),(0,0,(.4,-.3,.2)[i]))
    for i,a in ((0,-3),(2,2)): b=cushion('schienalino',(.74,.15,.40),'cuoio',2.4,50+i,lm=70); move(b,(x0+.4+.8*i,y1+.0,.66),(-14,0,a))
    for x in (x0+.12,x1-.12):
        for y in (y0+.12,y1+.12): cyl('piedino',(x,y,0),.018,.105,'ferro',seg=14,lm=0)
    urto(x0+.01,x1-.01,y0+.01,y1+.25,0.02,.405); sup('cuscino',.452,x0=x0,x1=x1,y0=y0,y1=y1,orlo=.04,alto=.03); p=cushion('pouf',(.66,.74,.25),'cuoio',2.0,60,.035,lm=70); move(p,(15.55,9.18,.125)); urto(15.24,15.86,8.83,9.53,0,.205); sup('cuscino',.247,x0=15.22,x1=15.88,y0=8.81,y1=9.55,orlo=.05,alto=.03)
    tappeto((14.35,17.45,5.95,8.62),2,alto=.0145)
    model('industrial_pipe_lamp',(17.55,9.9,.62),(0,0,-120),1.1,tris=5000,col=0); box('tavolino',(17.25,9.6,.58),(17.85,10.2,.62),'noce',bevel=.004); [box('tavolino',(x-.012,y-.012,0),(x+.012,y+.012,.58),'ferro',bevel=.002) for x in (17.28,17.82) for y in (9.63,10.17)]; bulbo(17.50,9.88,1.02,.035,(1.0,.72,.42),70)
    model('covered_car',(13.22,5.92,0),(0,0,-88)); urto_gir(13.22,5.92,rad(2),2.0,.70,-.05,.9)
    # zona pranzo fra i due rettilinei
    t=model('dining_table',(0,0,0)); group(t,(6.35,3.02,0),(0,0,0),(1.0,.72,.88)); [model('metal_stool_02',(x,y,0),(0,0,a),tris=3500) for x,y,a in ((5.6,2.30,8),(6.35,2.24,-14),(7.15,2.32,25),(5.7,3.74,190),(6.5,3.80,172),(7.2,3.70,205))]
    model('wine_bottles_01',(6.3,3.0,.775),only=['bottle_01','bottle_a'],tris=3000,col=0) if 0 else None; model('ceramic_vase_01',(6.05,3.05,.775),(0,0,20),tris=3500,col=0); model('wooden_bowl_01',(6.75,3.0,.775),tris=3500,col=0)
    # salottino fra il secondo e il terzo tratto
    model('sofa_02',(4.05,5.62,0),(0,0,180),1.05); model('ArmChair_01',(5.55,5.82,0),(0,0,150),.95,tris=5000); tappeto((2.55,6.85,3.92,5.40),1,alto=.0125); model('industrial_coffee_table',(2.45,5.75,0),(0,0,10),.62,tris=7000)
    model('Television_01',(2.45,5.78,.40),(0,0,-20),.8,col=0)
def cucina():
    z1=.88; mat='kitchen_blu'
    for i,(a,b) in enumerate(((4.55,5.15),(5.15,5.75),(6.35,6.95),(6.95,7.55),(7.55,8.15))):
        box('mobile',(.0,a+.002,.10),(.60,b-.002,z1),mat,bevel=.003,lm=45); tube('maniglia',[(.625,a+.12,z1-.09),(.625,b-.12,z1-.09)],.006,'brass',8,col=0)
        for zz in (.36,.62) if i in(1,3) else (): box('fuga',(.600,a+.004,zz-.002),(.602,b-.004,zz+.002),'plastic_black',bevel=0,col=0); tube('maniglia',[(.625,a+.12,zz-.05),(.625,b-.12,zz-.05)],.006,'brass',8,col=0)
    box('zoccolo',(.0,4.55,0),(.54,8.15,.10),'ferro',bevel=0,lm=40); box('forno',(0,5.77,.10),(.61,6.33,z1),'steel',bevel=.004,lm=45); box('forno',(.61,5.81,.30),(.616,6.29,.70),'glass_dark',bevel=.001,col=0); tube('forno',[(.65,5.83,.76),(.65,6.27,.76)],.009,'steel',10,col=0)
    box('piano_top',(-.0,4.53,z1),(.64,8.17,z1+.04),'noce',bevel=.003,lm=50,grain=1); plane_grid('w_piastrelle',0,.006,(4.4,8.3),(z1+.04,1.62),[],'tiles_wall',lm=45,col=0); [box('mensola',(.0,4.7,zz),(.26,8.0,zz+.035),'noce',bevel=.003,lm=40,col=0,grain=1) for zz in (1.62,2.02)]
    for i,(m,y,zz,s) in enumerate((('jug_01',4.95,1.655,1),('ceramic_vase_02',5.4,1.655,.55),('pot_enamel_01',6.1,z1+.04,1),('ceramic_vase_04',6.9,1.655,.7),('wooden_bowl_01',7.4,1.655,.8),('vintage_electric_kettle',7.2,z1+.04,.85),('wooden_cutting_board',7.7,z1+.18,1))): model(m,(.15 if zz>1.5 else .3,y,zz),(0,0,40*i),s,tris=3000,col=0)
    box('frigo',(.0,8.22,.02),(.66,8.88,1.88),'plastic_red',bevel=.04,seg=5,lm=40); box('frigo',(.655,8.25,1.30),(.668,8.85,1.31),'plastic_black',bevel=0,col=0); tube('frigo',[(.69,8.32,1.36),(.69,8.32,1.62)],.010,'chrome',10,col=0); tube('frigo',[(.69,8.32,.85),(.69,8.32,1.2)],.010,'chrome',10,col=0)
    for y,a in ((4.05,70),): model('hand_truck',(.35,y-.35,0),(0,0,90),tris=6000)
    model('pachira_aquatica_01',(.0,0,0),only=['zzz']) if 0 else None
    planta((.62,9.75),0,'d',.95,16000); planta((.55,.62),40,'c',.95,12000); planta((17.35,.70),200,'d',.9,16000); planta((8.95,4.35),120,'c',.8,9000)
def planta(p,rot,q,s,n):
    """pachira in un vaso di coccio"""
    cx={'c':(2.05,.12),'d':(4.06,.09)}[q]; o=model('pachira_aquatica_01',(0,0,0),only=['bark_'+q],tris=2500,col=0)+model('pachira_aquatica_01',(0,0,0),only=['leaves_'+q],tris=n,col=0); group(o,(-cx[0],-cx[1],0)); group(o,(*p,.30),(0,0,rot),s)
    lathe('vaso',[(0,0),(.155,0),(.165,.012),(.205,.33),(.222,.335),(.224,.372),(.205,.375),(.198,.33),(.0,.33)],'vaso_coccio',36,(*p,0)); terra((*p,0),.196,.335)
MATS['vaso_coccio']=C((.46,.20,.105),.82)
def setto():
    # il muro di cemento armato della vecchia officina: taglia in due la sala e ferma la radio
    x0,x1,y0,y1,h=9.37,9.60,4.58,7.22,2.62; box('setto',(x0,y0,0),(x1,y1,h),'cemento_v',bevel=.008,seg=2,lm=60,grain=1)
    for y in (5.02,5.90,6.78):
        for z in (.42,1.32,2.22): [cyl('foro',(x,y,z),.014,.004,'ferro',seg=14,axis=0,bevel=0,col=0) for x in (x0+.001,x1-.001)]
    for z in (.88,1.76): [box('ripresa',(x-.002,y0+.01,z-.004),(x+.002,y1-.01,z+.004),'giunto',bevel=0,col=0) for x in (x0,x1)]
    # spigoli a strisce gialle e nere: una volta qui passavano i muletti
    for y,s in ((y0,-1),(y1,1)):
        for i in range(8): box('spigolo',(x0-.004,y-(.004 if s<0 else .0),.02+i*.14),(x1+.004,y+(.004 if s>0 else .0),.02+(i+1)*.14),'riga' if i%2 else 'giunto',bevel=0,col=0)
def officina():
    setto()
    # banco da lavoro e macchine fra la curva e la discesa
    box('banco',(8.62,4.95,.80),(9.32,6.95,.86),'noce',bevel=.004,lm=50,grain=1); [box('banco',(x-.03,y-.03,0),(x+.03,y+.03,.80),'ferro_verde',bevel=.003) for x in (8.68,9.26) for y in (5.02,5.95,6.88)]; box('banco',(8.66,5.0,.18),(9.28,6.9,.20),'ferro_verde',bevel=.002,lm=40)
    model('bench_vice_01',(8.95,5.22,.95),(0,0,90),1.1,col=0); model('old_drill_press',(9.0,6.55,.86),(0,0,90),.8,tris=9000,col=0); model('metal_tool_chest',(8.95,5.95,.86),(0,0,90),.8,tris=6000,col=0); model('metal_toolbox',(8.98,5.4,.20),(0,0,80),tris=5000,col=0); None
    model('tool_cart',(9.0,4.30,0),(0,0,0),.72,tris=9000) if 0 else None; [move(o,(0,0,0)) for o in ()]
    for x,y,z,a in ((17.45,3.55,.30,0),(17.45,3.55,.46,10)): o=model('old_tyre',(0,0,0),(90,0,0)); group(o,(x,y,z-.22),(0,0,a))
    o=model('old_tyre',(0,0,0),(0,0,90)); group(o,(17.86,3.05,.30),(0,-12,0)); model('metal_tool_chest',(17.62,2.35,0),(0,0,-90),tris=6000); model('barrel_03',(17.55,8.0,0),(0,0,30)) if 0 else None
    model('korean_fire_extinguisher_01',(17.75,7.75,0),(0,0,-90),tris=5000); model('fire_alarm',(17.99,3.9,1.5),(0,0,-90),col=0); model('wall_clock',(.0,3.2,2.5),(0,0,90),1.6,col=0); model('dartboard',(3.4,10.49,1.9),(0,0,0),col=0); model('standing_chalkboard_01',(7.35,8.0,0),(0,0,205),.8) if 0 else None
    # tubi e canale dell'aria
    for y in (10.38,10.30): tube('tubo',spline([(.2,y,3.35+.0*y),(6,y,3.35),(12,y,3.35),(17.8,y,3.35)],4),.028,'zinco' if y>10.35 else 'ferro',10,col=0,tl=4)
    for x in (4.4,8.0,14.6): tube('tubo',[(x,10.38,3.35),(x,10.38,.12)],.022,'zinco',10,col=0,tl=3)
    tube('canale',[(.6,6.9,3.86),(17.4,6.9,3.86)],.19,'zinco',24,col=0,tl=2.5); [cyl('canale',(x,6.9,3.86),.198,.03,'zinco',seg=28,axis=0,col=0) for x in (2.2,4.6,7.0,9.4,11.8,14.2,16.6)]
    for x in (3.4,5.8,8.2,10.6,13.0,15.4): box('bocchetta',(x-.18,6.72,3.72),(x+.18,6.78,3.84),'ferro',bevel=.003,col=0)
    # lampade industriali a sospensione
    for x,y in ((6.35,3.0),(3.9,5.4),(14.1,7.4),(9.6,8.8),(1.4,6.4)): z=3.1 if (x,y)!=(9.6,8.8) else 3.3; model('hanging_industrial_lamp',(x,y,z+1.25),tris=4500,col=0); tube('filo',[(x,y,z+1.2),(x,y,H)],.006,'plastic_black',6,col=0); bulbo(x,y,z+.02,.055,(1.0,.74,.46),26)
    for x in (2.4,6.6,10.8): socket((x,0,.32),180)
def segnaletica():
    # vecchie righe gialle dell'officina, scolorite: tengono insieme il giro
    for y in (.72,1.98): striscia('riga',[(4.2,y),(14.2,y)],.075,'riga',.0003)
    for x,y,a in FRECCE: freccia(x,y,a,'riga')
    for i in range(10): box('riga',(12.80,.78+i*.12,.0002),(12.92,.84+i*.12,.0005),'riga_bianca' if i%2 else 'giunto',bevel=0,col=0,tape=1); box('riga',(12.68,.84+i*.12-.06*(i%2==0),.0002),(12.80,.90+i*.12-.06*(i%2==0),.0005),'riga_bianca',bevel=0,col=0,tape=1) if 0 else None
    for x in (3.0,6.0,9.0,12.0,15.0): striscia('giunto',[(x,.02),(x,10.48)],.005,'giunto',.00015)
    for y in (3.5,7.0): striscia('giunto',[(.02,y),(17.98,y)],.005,'giunto',.00015)
FRECCE=[(5.2,1.35,180),(1.35,3.3,75),(4.4,6.88,180),(1.85,8.3,100),(13.7,3.2,15),(16.5,3.3,-60)]
def passi(): return [('guscio',guscio),('soppalco',soppalco),('salotto',salotto),('cucina',cucina),('officina',officina),('segnaletica',segnaletica)]
def dettaglio(m): z=m[:,2]; return np.where(z<.5,.085,np.where(z<1.2,.15,np.where((z<2.2)&(m[:,0]>7.9)&(m[:,0]<11.8)&(m[:,1]>7.0),.12,.34)))
INFO=dict(quote=[0,1.30],cose=1)
FOTO_COSE=dict(scatoletta='tex:acg:Cardboard004')
def cose():
    nuovi(feltro=C((.52,.62,.06),.95),smalto=C((1,1,1),.28,modo=3,vernice=1)); s=lathe('t',[(.033*math.sin(math.pi*i/14),-.033*math.cos(math.pi*i/14)) for i in range(15)],'feltro',28); q=[]
    for i in range(80): a=2*math.pi*i/80; b=.44; x,y,z=math.cos(a)*(1-b)+b*math.cos(3*a),math.sin(a)*(1-b)-b*math.sin(3*a),2*math.sqrt(b*(1-b))*math.sin(2*a); q.append(Vector((x,y,z)).normalized()*.0330)
    out=dict(tennis=[s,tube('t',q,.0010,'bianco',6,closed=True)]); h=.095
    out['bombola']=[lathe('b',[(0,-h),(.030,-h),(.0325,-h+.004),(.0325,.045),(.031,.052),(.020,.066),(0,.066)],'smalto',28),lathe('b',[(.0331,-h+.003),(.0333,-h+.007),(.0331,-h+.011)],'alu',28),lathe('b',[(.0331,.043),(.0333,.047),(.0320,.052)],'alu',28),lathe('b',[(.0,.066),(.0245,.066),(.0255,.070),(.0250,h-.004),(.022,h),(0,h)],'nero',24)]
    bm=bmesh.new(); R1,R0,t=.0265,.0150,.0115; V=[[bm.verts.new((r*math.cos(a),r*math.sin(a),z)) for a in [math.pi*i/12 for i in range(24)]] for r,z in ((R0,-t),(R0,t))]; W=[[bm.verts.new((R1*math.cos(math.pi/6)/max(math.cos(((math.pi*i/12+math.pi/6)%(math.pi/3))-math.pi/6),.1)*math.cos(math.pi*i/12),R1*math.cos(math.pi/6)/max(math.cos(((math.pi*i/12+math.pi/6)%(math.pi/3))-math.pi/6),.1)*math.sin(math.pi*i/12),z)) for i in range(24)] for z in (-t,t)]
    for i in range(24): j=(i+1)%24; [bm.faces.new(f) for f in ((V[0][j],V[0][i],V[1][i],V[1][j]),(W[0][i],W[0][j],W[1][j],W[1][i]),(V[1][i],W[1][i],W[1][j],V[1][j]),(V[0][j],W[0][j],W[0][i],V[0][i]))]
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); out['dado']=[kit._finish('dado',bm,'acciaio')]; a,b,c=.085,.058,.045; out['scatoletta']=[box('s',(-a,-b,-c),(a,b,c),'cartone_f',bevel=.0012,seg=1),box('s',(-a-.0004,-.012,-c-.0004),(a+.0004,.012,c+.0005),'nastro_c',bevel=0)]; return out
MATS['cartone_f']=T('acg:Cardboard004',.35); MATS['nastro_c']=C((.45,.33,.18),.3,vernice=1)
