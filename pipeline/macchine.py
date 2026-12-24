"""le macchinine dei boss: gusci su misura sopra lo stesso telaio (stesse ruote, stessa fisica). Assi: x destra, y avanti, z alto. -> build/macchine.npz
python macchine.py [solo le macchine da rifare]   (il salvataggio sta in packauto.py)"""
from radice import RADICE
import sys, math, bpy, bmesh, random, numpy as np
import kit
from kit import *
from carrozza import *
PALB=['oro','cromo','argento','crema','pelle','leopardo_p','giallo','asfalto','fieno','legno_c','rugg','verdino','rosso_l','bianco_l','vetro_n','tenda_v','ottone','grafite','celeste','gommapiu','spia','lampa'] # materiali in piu
for p in PALB+['livrea','nylon','gomma','cerchio','alu','acciaio','acc','nero','vetro','led','ledr','molla','rame','batt','lucido','antenna','bianco','tinta','scuro']: 
    if p not in MATS: MATS[p]=C((.5,.5,.5),.5)
def vasca_interna(x,y0,y1,z0,z1,mat='nero'):
    """abitacolo: una vaschetta aperta sopra"""
    t=.0012; return [box('vasca',(-x,y0,z0),(x,y1,z0+t),mat,bevel=0),box('vasca',(-x-t,y0,z0),(-x,y1,z1),mat,bevel=0),box('vasca',(x,y0,z0),(x+t,y1,z1),mat,bevel=0),box('vasca',(-x,y0-t,z0),(x,y0,z1),mat,bevel=0),box('vasca',(-x,y1,z0),(x,y1+t,z1),mat,bevel=0)]
def sedile(x,y,z,mat,w=.030,h=.034,d=.026):
    o=[box('sedile',(x-w/2,y,z),(x+w/2,y+d,z+.010),mat,bevel=.0038,seg=3),box('sedile',(x-w/2,y-.008,z+.004),(x+w/2,y+.002,z+h),mat,bevel=.0040,seg=3)]
    for i in range(1,5): u=x-w/2+w*i/5; o.append(box('cuc',(u-.0004,y+.0022,z+.008),(u+.0004,y+.0032,z+h-.004),'nero',bevel=0)); 
    return o
def volante(x,y,z,r=.0105,tilt=28,mat='nero'):
    P=[(r*math.cos(t),0,r*math.sin(t)) for t in np.linspace(0,2*math.pi,25)[:-1]]; o=[tube('volante',P,.0011,mat,7,closed=True)]+[tube('volante',[(0,0,0),(r*math.cos(a),0,r*math.sin(a))],.0007,'cromo',5) for a in(math.pi/2+2.1,math.pi/2,math.pi/2-2.1)]+[cyl('volante',(0,-.0012,0),.0024,.0024,'cromo',seg=14,axis=1,bevel=.0003)]; [move(q,(x,y,z),(-tilt,0,0)) for q in o]; return o+[tube('piantone',[(x,y,z),(x,y+.020,z-.011)],.0014,'nero',6)]
def faro_tondo(x,y,z,r,l=.004,mat='led',ghiera='cromo',tilt=0): 
    o=[lathe('ghiera',[(r*.80,l),(r*.92,l+.0006),(r*1.08,l+.0002),(r*1.14,-.002),(r*1.05,-.004)],ghiera,26),lathe('faro',[(0,l*.95),(r*.5,l*.85),(r*.86,l*.45)],mat,22)]; [move(q,(0,0,0),(-90,0,0)) for q in o]; return [move(q,(x,y,z),(tilt,0,0)) for q in o]
def paraurti(P,r=.0030,mat='cromo',n=6,seg=10): return tube('paraurti',spline(P,n),r,mat,seg)
def linea(P,r,mat,n=5,seg=6): return tube('linea',spline(P,n) if len(P)>2 else P,r,mat,seg)
def fondo(y0=-.118,y1=.118,x=.050,z=.0115): return box('fondo',(-x,y0,z),(x,y1,z+.003),'nylon',bevel=.001,seg=1)
def base_antenna(x,y,z): return [lathe('presa',[(0,.0062),(.0016,.0060),(.0024,.0040),(.0040,.0020),(.0044,0)],'nero',14,(x,y,z))]
def plate_yz(nome,P,x,t,mat,bevel=.0006):
    """piastra verticale: contorno (y,z) a quota x, spessa t"""
    bm=bmesh.new(); f=bm.faces.new([bm.verts.new((x-t/2,y,z)) for y,z in P]); r=bmesh.ops.extrude_face_region(bm,geom=[f]); [setattr(v,'co',v.co+Vector((t,0,0))) for v in r['geom'] if isinstance(v,bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
    if bevel: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=bevel,segments=2,affect='EDGES')
    return kit._finish(nome,bm,mat,smooth=True)
def elli(p,r,mat,nome='elli',seg=20): 
    """un ellissoide"""
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=seg,v_segments=seg//2,radius=1); bm.transform(Matrix.Translation(Vector(p))@Matrix.Diagonal((*r,1))); return kit._finish(nome,bm,mat,smooth=True)
def liv(*L): return [uv_viste(o) for o in L]
# ---------------------------------------------------------------- Gianfranco: cabrio dorata
def dorata():
    Y=[-.150,-.143,-.122,-.086,-.050,-.018,.012,.046,.086,.118,.139,.147]
    b=guscio('scocca',Y,dict(zb=[.028,.020,.015,.014,.014,.014,.014,.014,.014,.016,.020,.028],zs=[.0500,.0615,.0722,.0757,.0690,.0640,.0626,.0660,.0745,.0705,.0590,.0480],zt=[.0508,.0625,.0712,.0728,.0686,.0652,.0642,.0670,.0690,.0650,.0578,.0490],wb=[.044,.058,.067,.0705,.069,.068,.068,.069,.0705,.066,.055,.042],ws=[.050,.0655,.0752,.0785,.0762,.0745,.0745,.0762,.0785,.0742,.0622,.0470],wc=[.040,.050,.055,.0560,.0600,.0615,.0610,.0590,.0540,.0510,.0440,.0350],wt=[.030,.038,.041,.042,.046,.047,.046,.043,.039,.036,.030,.024],co=[.001,.0022,.0036,.0044,.0040,.0034,.0030,.0040,.0058,.0052,.0030,.0012]),'oro',ns=44)
    passaruota(b,r=.0350); taglia(b,[ferro_box((-.050,-.056,.034),(.050,.026,.12),.010,5)])
    S=[b,fondo()]+vasca_interna(.0485,-.054,.024,.022,.060,'pelle')+sedile(-.0245,-.030,.028,'pelle')+sedile(.0245,-.030,.028,'leopardo_p')+[box('cruscotto',(-.047,.008,.048),(.047,.026,.0645),'pelle',bevel=.004,seg=3)]+[cyl('strumento',(x,.0070,.057),.0032,.0010,'cromo',seg=16,axis=1,bevel=.0002) for x in(-.032,-.022,.0,.010)]+volante(-.0245,.000,.0640)
    S+=[tube('bordo',spline([(-.050,-.050,.0700),(-.0505,-.010,.0662),(-.049,.020,.0660),(-.030,.029,.0682),(0,.031,.0692),(.030,.029,.0682),(.049,.020,.0660),(.0505,-.010,.0662),(.050,-.050,.0700),(.030,-.060,.0728),(0,-.061,.0738),(-.030,-.060,.0728),(-.050,-.050,.0700)],6),.0013,'cromo',7)]
    S+=[tube('parabrezza',spline([(-.052,.022,.066),(-.049,.012,.088),(-.042,.006,.0955),(0,.004,.0980),(.042,.006,.0955),(.049,.012,.088),(.052,.022,.066)],7),.0014,'cromo',8),tube('parabrezza',[(0,.031,.069),(0,.0042,.0975)],.0007,'cromo',6),tube('specchio',[(0,.006,.093),(0,.000,.089)],.0006,'cromo',5),box('specchio',(-.0075,-.0020,.0855),(.0075,.0005,.0900),'cromo',bevel=.0010,seg=2)]
    m=lathe('bocca',[(.0,.0),(.0105,.0002),(.0120,.0012),(.0128,-.0020)],'cromo',36); m.matrix_world=Matrix.Translation((0,.1462,.0385))@Matrix.Rotation(-math.pi/2,4,'X')@Matrix.Diagonal((2.05,.80,1,1)); S+=[m,box('bocca',(-.0205,.1470,.0322),(.0205,.1480,.0448),'nero',bevel=.0004,seg=1)]+[box('listello',(x-.0004,.1474,.0316),(x+.0004,.1490,.0454),'cromo',bevel=0) for x in np.linspace(-.019,.019,15)]
    for s in(-1,1):
        S+=[elli((s*.0560,.1200,.0600),(.0118,.0270,.0118),'oro')]+faro_tondo(s*.0560,.1440,.0600,.0092,.0040)+faro_tondo(s*.0335,.1470,.0300,.0032,.0025)+[paraurti([(s*.0190,.1545,.0265),(s*.0400,.1515,.0265),(s*.0600,.1410,.0270),(s*.0760,.1230,.0280)],.0032),cyl('rostro',(s*.0235,.1540,.0205),.0034,.0140,'cromo',seg=12,bevel=.0012)]
        S+=[plate_yz('pinna',[(-.151,.054),(-.150,.0790),(-.142,.0800),(-.112,.0790),(-.070,.0735),(-.095,.066),(-.130,.060)],s*.0630,.0050,'oro',.0018),*faro_tondo(s*.0630,-.1505,.0660,.0052,-.0030,'ledr')]; S[-2].matrix_world=Matrix.Translation((s*.0630,-.1500,.0660))@Matrix.Rotation(math.pi/2,4,'X'); S[-1].matrix_world=S[-2].matrix_world.copy()
        S+=[tube('scarico',[(s*.034,-.120,.0165),(s*.034,-.1560,.0165)],.0036,'cromo',14),tube('scarico',[(s*.034,-.1545,.0165),(s*.034,-.1564,.0165)],.0027,'nero',12),linea([(s*.0752,-.046,.0465),(s*.0757,-.018,.0465),(s*.0757,.012,.0465),(s*.0765,.046,.0465)],.0011,'cromo'),box('maniglia',(s*.0752-.0012,-.034,.0560),(s*.0752+.0012,-.022,.0578),'cromo',bevel=.0005,seg=1)]
    S+=[paraurti([(-.0760,-.1250,.0290),(-.0620,-.1450,.0280),(-.0300,-.1560,.0275),(.0300,-.1560,.0275),(.0620,-.1450,.0280),(.0760,-.1250,.0290)],.0032),box('targa',(-.0150,-.1530,.0340),(.0150,-.1505,.0425),'crema',bevel=.0004,seg=1),lathe('stemma',[(0,.0018),(.0024,.0016),(.0034,.0004),(.0036,0)],'cromo',18,(0,.1330,.0625)),tube('freccia_c',spline([(0,.140,.0600),(0,.110,.0712),(0,.070,.0750),(0,.040,.0712)],6),.0009,'cromo',6),lathe('tappo',[(0,.0030),(.0040,.0028),(.0046,.0010),(.0046,0)],'cromo',18,(.030,-.112,.0745))]+base_antenna(.022,-.076,.0765)
    return S
# ---------------------------------------------------------------- Nonna Ines: furgoncino a tre ruote
def treruote():
    Y=[-.014,.000,.028,.056,.082,.103,.121,.133]
    c=guscio('cabina',Y,dict(zb=[.022,.020,.020,.022,.028,.032,.036,.044],zs=[.0720,.0725,.0720,.0705,.0680,.0640,.0590,.0540],zt=[.1130,.1165,.1180,.1150,.1040,.0860,.0665,.0555],wb=[.052,.053,.052,.048,.042,.035,.026,.016],ws=[.060,.0625,.0620,.0580,.0510,.0425,.0315,.0190],wc=[.056,.0585,.0580,.0540,.0470,.0385,.0275,.0160],wt=[.048,.0505,.0500,.0455,.0370,.0270,.0175,.0100],co=[.003,.004,.0045,.0045,.0040,.0030,.0018,.0008]),ns=30)
    taglia(c,[ferro_cil((-.021,WB,WR),.0365,.042),ferro_box((-.021,.085,.0),(.021,.150,.030),.001,1)])
    k=box('cassone',(-.0735,-.150,.034),(.0735,-.018,.112),'livrea',bevel=.009,seg=5); taglia(k,[ferro_cil((x,-WB,WR),.0365,.06) for x in(.046,-.106)])
    S=liv(c,k)+[box('fondo',(-.046,-.140,.014),(.046,.060,.018),'nylon',bevel=.001,seg=1),box('gomma_g',(-.050,-.0185,.040),(.050,-.0135,.100),'nero',bevel=.001,seg=1)]
    S+=[parafango_pieno(WB,0,.030,.0365,.034,'crema',-10,150)]+[tube('forcella',[(s*.0150,.086,.034),(s*.0160,.080,.060)],.0024,'cromo',10) for s in(-1,1)]
    S+=faro_tondo(0,.1335,.0640,.0105,.0050)+[lathe('stemma',[(0,.002),(.004,.0012),(.0046,0)],'cromo',20,(0,0,0))]; S[-1].matrix_world=Matrix.Translation((0,.1360,.0460))@Matrix.Rotation(-math.pi/2,4,'X')
    for s in(-1,1): S+=faro_tondo(s*.0330,.1140,.0560,.0034,.0025,'led','cromo')+faro_tondo(0,0,0,.0040,.0030,'ledr','cromo'); [setattr(o,'matrix_world',Matrix.Translation((s*.058,-.1505,.046))@Matrix.Rotation(math.pi/2,4,'X')) for o in S[-2:]]; S+=[tube('specchio',spline([(s*.0610,.040,.080),(s*.0720,.050,.086),(s*.0760,.050,.094)],5),.0009,'cromo',6),lathe('specchio',[(0,.0016),(.0052,.0012),(.0058,0),(.0050,-.0014),(0,-.0018)],'cromo',20)]; S[-1].matrix_world=Matrix.Translation((s*.0765,.0500,.0990))@Matrix.Rotation(math.pi/2,4,'X'); S+=[box('maniglia',(s*.0618-.0012,.004,.0670),(s*.0618+.0012,.0140,.0688),'cromo',bevel=.0005,seg=1),box('para',(s*.030-.014,-.153,.020),(s*.030+.014,-.1525,.036),'nero',bevel=0)]
    S+=[paraurti([(-.0600,-.1535,.0370),(0,-.1545,.0370),(.0600,-.1535,.0370)],.0022)]+[tube('portapacchi',P,.0013,'cromo',7) for P in(spline([(-.060,-.138,.112),(-.060,-.138,.121),(-.060,-.080,.1215),(-.060,-.030,.121),(-.060,-.030,.112)],4),spline([(.060,-.138,.112),(.060,-.138,.121),(.060,-.080,.1215),(.060,-.030,.121),(.060,-.030,.112)],4),[(-.060,-.120,.1205),(.060,-.120,.1205)],[(-.060,-.048,.1205),(.060,-.048,.1205)])]
    # sul tetto: mattarello e gomitoli
    m=lathe('mattarello',[(0,-.052),(.0036,-.050),(.0040,-.044),(.0026,-.037),(.0092,-.034),(.0098,-.030),(.0098,.030),(.0092,.034),(.0026,.037),(.0040,.044),(.0036,.050),(0,.052)],'legno_c',26); m.matrix_world=Matrix.Translation((.004,-.112,.1310))@Matrix.Rotation(.16,4,'Z')@Matrix.Rotation(math.pi/2,4,'Y'); S.append(m)
    for (x,y,r,mt) in((-.030,-.060,.0150,'rosso_l'),(.006,-.052,.0130,'celeste'),(.036,-.062,.0140,'verdino')):
        S.append(elli((x,y,.1215+r*.92),(r*.97,)*3,mt,'gomitolo',18)); rr=random.Random(int(x*1e4))
        for i in range(9): q=tube('filo',[(r*math.cos(t),r*math.sin(t),0) for t in np.linspace(0,2*math.pi,19)[:-1]],.0010,mt,5,closed=True); q.matrix_world=Matrix.Translation((x,y,.1215+r*.92))@Euler((rr.random()*6,rr.random()*6,0)).to_matrix().to_4x4(); S.append(q)
    return S+base_antenna(.030,.020,.1180)
# ---------------------------------------------------------------- Viktor: prototipo
def prototipo():
    Y=[-.150,-.120,-.080,-.040,-.010,.020,.050,.085,.120,.150]
    f=guscio('fusoliera',Y,dict(zb=.014,zs=[.050,.054,.056,.055,.052,.049,.045,.040,.032,.024],zt=[.054,.066,.080,.0900,.0910,.0830,.0600,.0450,.0350,.0260],wb=[.030,.034,.038,.040,.040,.038,.036,.034,.032,.028],ws=[.030,.035,.040,.043,.043,.041,.038,.036,.034,.030],wc=[.020,.024,.028,.032,.033,.032,.030,.028,.026,.022],wt=[.006,.009,.014,.020,.022,.020,.020,.018,.016,.012],co=[.001,.002,.003,.004,.004,.004,.003,.002,.0015,.001]),ns=40)
    S=[f]; P=[]
    for s in(-1,1):
        a=guscio('ala',[.038,.052,.070,.086,.104,.126,.146,.153],dict(zb=[.020,.018,.018,.018,.018,.018,.018,.022],zs=[.044,.060,.0700,.0720,.0690,.0560,.0380,.0290],zt=[.045,.0615,.0718,.0738,.0706,.0572,.0390,.0296],wb=[.010,.017,.0185,.019,.0185,.017,.014,.010],ws=[.012,.0185,.0200,.0205,.0200,.0185,.0155,.011],wc=[.010,.0165,.018,.0185,.018,.0165,.0135,.009],wt=[.007,.012,.0135,.014,.0135,.012,.010,.006],co=.0014),ns=26); move(a,(s*.0640,0,0)); passaruota(a,.0350,(WB,)); S.append(a)
        a=guscio('ala',[-.156,-.146,-.124,-.104,-.086,-.066,-.046,-.030],dict(zb=[.030,.020,.018,.018,.018,.018,.018,.020],zs=[.056,.0640,.0715,.0745,.0745,.0710,.0620,.0480],zt=[.057,.0652,.0730,.0762,.0762,.0726,.0634,.0490],wb=[.017,.0195,.0205,.021,.021,.0205,.019,.015],ws=[.018,.0210,.0222,.0226,.0226,.0220,.0205,.016],wc=[.016,.019,.020,.0205,.0205,.020,.0185,.014],wt=[.012,.0145,.0155,.016,.016,.0155,.014,.010],co=.0014),ns=26); move(a,(s*.0625,0,0)); passaruota(a,.0350,(-WB,)); S.append(a)
        P+=[box('pancia',(s*.050-.022,-.045,.013),(s*.050+.022,.045,.030),'grafite',bevel=.004,seg=3),box('luce',(s*.0640-.0130,.1470,.0300),(s*.0640+.0130,.1530,.0330),'led',bevel=.0006,seg=1),box('luce',(s*.0640-.0130,.1410,.0365),(s*.0640+.0050,.1460,.0385),'led',bevel=.0006,seg=1),box('stop',(s*.0625-.0165,-.1575,.0480),(s*.0625+.0165,-.1545,.0505),'ledr',bevel=.0006,seg=1),box('derivina',(s*.0815-.0008,.110,.030),(s*.0815+.0008,.150,.052),'grafite',bevel=.0003,seg=1)]
    S=liv(*S)+P+[box('splitter',(-.082,.112,.0105),(.082,.1600,.0135),'grafite',bevel=.0008,seg=1),box('fondo',(-.056,-.140,.0110),(.056,.120,.0140),'grafite',bevel=.0008,seg=1),plate_yz('pinna',[(-.030,.0885),(-.060,.1040),(-.140,.1080),(-.150,.1060),(-.150,.0560),(-.100,.0660),(-.050,.0830)],0,.0022,'grafite')]
    # alettone, estrattore, antenne a piastra e cavi di prova
    S+=[box('ala_p',(-.076,-.1660,.1030),(.076,-.1380,.1055),'grafite',bevel=.0010,seg=2),box('ala_p',(-.076,-.1740,.1080),(.076,-.1640,.1098),'acc',bevel=.0008,seg=1)]+[plate_yz('paratia',[(-.176,.090),(-.134,.092),(-.134,.110),(-.176,.114)],s*.0768,.0014,'grafite',.0003) for s in(-1,1)]+[box('estrattore',(x-.0008,-.158,.012),(x+.0008,-.128,.030),'grafite',bevel=0) for x in np.linspace(-.036,.036,7)]
    S+=[box('piastra_a',(-.0130,-.0300,.0960),(.0130,-.0060,.0985),'bianco',bevel=.0008,seg=1),box('piastra_a',(-.0090,-.0260,.0985),(.0090,-.0100,.0992),'rame',bevel=.0002,seg=1),tube('palo',[(0,-.018,.090),(0,-.018,.0965)],.0024,'alu',10),tube('cavo',spline([(.010,-.028,.0965),(.022,-.040,.0860),(.020,-.062,.0800),(.012,-.075,.0800)],6),.0010,'ledr',6),tube('cavo',spline([(-.010,-.028,.0965),(-.022,-.044,.0860),(-.018,-.066,.0790)],6),.0010,'batt',6),tube('pitot',[(0,.148,.027),(0,.170,.030)],.0011,'acciaio',7),box('nastro_p',(-.020,.030,.0800),(.020,.034,.0806),'crema',bevel=0)]
    return S+base_antenna(.0,-.128,.0650)
# ---------------------------------------------------------------- Zio Armando: pick-up
def mulo():
    Y=[-.150,-.144,-.120,-.086,-.050,-.012,.020,.050,.086,.118,.138,.146]
    b=guscio('scocca',Y,dict(zb=[.026,.021,.018,.018,.018,.018,.018,.018,.018,.020,.024,.030],zs=[.0720,.0745,.0752,.0752,.0752,.0752,.0752,.0750,.0745,.0730,.0690,.0600],zt=[.0722,.0750,.0758,.0758,.0758,.0758,.0758,.0762,.0765,.0752,.0712,.0615],wb=[.062,.068,.071,.072,.072,.072,.072,.072,.072,.070,.066,.056],ws=[.066,.0725,.0765,.0775,.0772,.0770,.0770,.0772,.0772,.0750,.0705,.0600],wc=[.060,.066,.070,.071,.0708,.0706,.0706,.0700,.0690,.0660,.0610,.0510],wt=[.050,.055,.058,.059,.059,.059,.058,.054,.050,.046,.040,.032],co=[.0005,.001,.001,.001,.001,.001,.0015,.003,.0044,.0042,.003,.001]),ns=42)
    passaruota(b,r=.0365); taglia(b,[ferro_box((-.066,-.143,.040),(.066,-.026,.12),.003,2)])
    c=guscio('cabina',[-.026,-.022,-.008,.014,.034,.050,.062],dict(zb=.070,zs=[.0735,.0740,.0745,.0745,.0745,.0745,.0740],zt=[.1120,.1180,.1205,.1205,.1160,.0960,.0760],wb=[.068,.0700,.0705,.0705,.0700,.0690,.0670],ws=[.066,.0695,.0705,.0705,.0698,.0685,.0660],wc=[.064,.0675,.0685,.0685,.0676,.0660,.0630],wt=[.053,.0570,.0585,.0585,.0560,.0560,.0590],co=[.001,.0025,.0035,.0035,.0028,.0012,.0005]),ns=24)
    S=liv(b,c)+[box('cassone',(-.0665,-.1435,.0400),(.0665,-.0255,.0412),'legno_c',bevel=0),*[box('sponda',(s*.0665-.0008,-.1435,.0400),(s*.0665+.0008,-.0255,.0750),'nero',bevel=0) for s in(-1,1)],box('sponda',(-.0665,-.1440,.0400),(.0665,-.1425,.0750),'nero',bevel=0),box('sponda',(-.0665,-.0265,.0400),(.0665,-.0250,.0760),'nero',bevel=0),box('fondo',(-.056,-.135,.0130),(.056,.130,.0185),'nylon',bevel=.001,seg=1)]
    # carico: balla di fieno legata, cassetta, forcone
    r=random.Random(4); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=9,use_grid_fill=True); [setattr(v,'co',Vector((v.co.x*.086+r.uniform(-.0016,.0016),v.co.y*.050+r.uniform(-.0016,.0016),v.co.z*.042+r.uniform(-.0014,.0014)))) for v in bm.verts]; h=kit._finish('balla',bm,'fieno'); move(h,(.012,-.066,.0625),(0,0,6)); S.append(h)
    for i in range(60): a=Vector((r.uniform(-.04,.04)+.012,r.uniform(-.024,.024)-.066,.0835)); S.append(tube('stelo',[a,a+Vector((r.uniform(-.010,.010),r.uniform(-.010,.010),r.uniform(.000,.004)))],.00035,'fieno',3)) if i<44 else None
    S+=[tube('spago',spline([(x,-.0925,.043),(x+.002,-.0930,.082),(x+.003,-.066,.0850),(x+.004,-.0400,.082),(x+.004,-.0398,.043)],4),.0007,'crema',5) for x in(-.012,.034)]
    S+=[box('cassetta',(-.058,-.138,z),(-.012,-.1365,z+.009),'legno_c',bevel=.0004,seg=1) for z in(.042,.053)]+[box('cassetta',(-.058,-.1100,z),(-.012,-.1085,z+.009),'legno_c',bevel=.0004,seg=1) for z in(.042,.053)]+[box('cassetta',(x,-.138,z),(x+.0015,-.1085,z+.009),'legno_c',bevel=.0004,seg=1) for x in(-.058,-.0135) for z in(.042,.053)]+[elli((-.048+.012*(i%4)-.002*(i//4),-.130+.011*(i//4),.0560+.002*(i%2)),(.0058,.0058,.0050),'rosso_l','pomo',12) for i in range(8)]
    S+=[tube('manico',[(.052,-.150,.0790),(.056,.004,.1270)],.0017,'legno_c',7)]+[tube('rebbio',spline([(.052+dx*.4,-.150,.0790),(.052+dx,-.158,.0765),(.052+dx,-.176,.0715)],4),.0008,'acciaio',5) for dx in(-.007,0,.007)]
    S+=[tube('rollbar',spline([(-.060,-.030,.075),(-.0585,-.031,.116),(-.050,-.031,.1255),(.050,-.031,.1255),(.0585,-.031,.116),(.060,-.030,.075)],5),.0026,'nero',10)]+[q for s in(-1,1) for q in faro_tondo(s*.030,-.0280,.1290,.0075,.0040)]
    # muso: calandra a sbarre, fari tondi, paraurti e rostro di tubo
    S+=[box('calandra',(-.042,.1440,.0400),(.042,.1475,.0610),'nero',bevel=.001,seg=1)]+[box('barra',(-.041,.1470,z-.0010),(.041,.1492,z+.0010),'cromo',bevel=.0004,seg=1) for z in(.0430,.0480,.0530,.0580)]
    for s in(-1,1):
        S+=faro_tondo(s*.0535,.1440,.0520,.0092,.0040)+faro_tondo(s*.0600,.1390,.0360,.0032,.0024,'led')+[box('stop',(s*.0650-.0050,-.1515,.0480),(s*.0650+.0050,-.1490,.0660),'ledr',bevel=.0006,seg=1),tube('specchio',[(s*.0690,.046,.078),(s*.0800,.050,.086)],.0010,'cromo',6),box('specchio',(s*.0835-.0055,.0490,.0830),(s*.0835+.0055,.0515,.0970),'nero',bevel=.0010,seg=2),box('maniglia',(s*.0785-.0010,-.006,.0660),(s*.0785+.0010,.006,.0678),'cromo',bevel=.0004,seg=1),box('paraspruzzi',(s*.066-.0140,-.1290,.012),(s*.066+.0140,-.1280,.034),'nero',bevel=0)]
    S+=[box('paraurti',(-.0745,.1500,.0240),(.0745,.1580,.0340),'cromo',bevel=.0022,seg=2),box('paraurti',(-.0700,-.1580,.0240),(.0700,-.1520,.0330),'cromo',bevel=.0020,seg=2),box('gancio',(-.004,-.166,.022),(.004,-.156,.026),'nero',bevel=.0006,seg=1)]+[tube('rostro',spline([(-.036,.156,.026),(-.036,.164,.050),(-.030,.164,.066),(.030,.164,.066),(.036,.164,.050),(.036,.156,.026)],5),.0026,'nero',9),tube('rostro',[(-.036,.1640,.046),(.036,.1640,.046)],.0020,'nero',8)]
    return S+base_antenna(-.050,.090,.0790)
# ---------------------------------------------------------------- Oscar: mini ruspa
def cingolo(s,fase=0):
    """cingolo a tasselli attorno alle due ruote dentate"""
    x=s*TR; r=.0300; L=[]; P=[(WB+r*math.cos(a),WR+r*math.sin(a)) for a in np.linspace(-math.pi/2,math.pi/2,17)]+[(-WB+r*math.cos(a),WR+r*math.sin(a)) for a in np.linspace(math.pi/2,3*math.pi/2,17)]; P.append(P[0]); P=np.array(P); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; T=d[-1]; n=46
    bm=bmesh.new(); N=120; R=[]
    for i in range(N): 
        t=T*i/N; y,z=np.interp(t,d,P[:,0]),np.interp(t,d,P[:,1]); y2,z2=np.interp((t+.001)%T,d,P[:,0]),np.interp((t+.001)%T,d,P[:,1]); u=Vector((0,y2-y,z2-z)).normalized(); nn=Vector((0,u.z,-u.y)); c=Vector((x,y,z)); R.append([bm.verts.new(c+Vector((dx*.0165,0,0))+nn*dr) for dx,dr in((-1,-.0008),(1,-.0008),(1,-.0036),(-1,-.0036))])
    for i in range(N): a,b=R[i],R[(i+1)%N]; [bm.faces.new((a[k],a[(k+1)%4],b[(k+1)%4],b[k])) for k in range(4)]
    for i in range(n):
        t=(T*(i+fase)/n)%T; y,z=np.interp(t,d,P[:,0]),np.interp(t,d,P[:,1]); y2,z2=np.interp((t+.001)%T,d,P[:,0]),np.interp((t+.001)%T,d,P[:,1]); u=Vector((0,y2-y,z2-z)).normalized(); nn=Vector((0,u.z,-u.y)); M=Matrix.Translation(Vector((x,y,z))-nn*.0010)@Matrix((( 1,0,0,0),(0,u.y,nn.y,0),(0,u.z,nn.z,0),(0,0,0,1))); v=[bm.verts.new(M@Vector((ix*.0172*(1-.05*q),iy*.0021*(1-.25*q),q*.0034))) for q in(0,1) for ix,iy in((-1,-1),(1,-1),(1,1),(-1,1))]
        for q in((4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)): bm.faces.new([v[k] for k in q])
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); L.append(kit._finish('cingolo',bm,'gommapiu')); return L
def ruspa():
    S=[]
    for s in(-1,1):
        S+=cingolo(s)+[box('longherone',(s*TR-.0100,-.074,.0230),(s*TR+.0100,.074,.0410),'giallo',bevel=.0025,seg=2),box('fianco',(s*.0830-.0012,-.050,.0260),(s*.0830+.0012,.050,.0390),'giallo',bevel=.0010,seg=1)]
        for y,r in((WB,.0225),(-WB,.0225)): S+=[lathe('ruota',[(0,.0150),(.0070,.0150),(.0085,.0110),(.0190,.0090),(r,.0110),(r,-.0110),(0,-.0110)],'giallo',30)]; S[-1].matrix_world=Matrix.Translation((s*TR,y,WR))@Matrix.Rotation(s*math.pi/2,4,'Y'); S+=[cyl('bullone',(s*(TR+.0112),y+.0130*math.cos(a),WR+.0130*math.sin(a)),.0014,.0014,'acciaio',seg=6,axis=0,bevel=0) for a in np.linspace(0,2*math.pi,9)[:-1]]
        S+=[cyl('rullo',(s*TR-.011,y,.0125),.0085,.022,'nero',seg=20,axis=0) for y in(-.052,-.018,.018,.052)]
        S+=[box('braccio_r',(s*.0480-.0045,.030,.0360),(s*.0480+.0045,.150,.0450),'giallo',bevel=.0016,seg=2),tube('pistone',[(s*.030,.074,.0720),(s*.034,.146,.0520)],.0042,'nero',12),tube('pistone',[(s*.0322,.110,.0620),(s*.034,.147,.0515)],.0024,'cromo',10)]
    S+=[box('corpo',(-.050,-.112,.0220),(.050,.084,.0480),'nero',bevel=.003,seg=2)]
    cof=box('cofano',(-.038,.006,.0440),(.038,.092,.0860),'giallo',bevel=.0050,seg=3); S+=[cof,box('griglia',(-.030,.0915,.0500),(.030,.0935,.0800),'nero',bevel=.0008,seg=1)]+[box('lamella',(-.0290,.0928,z),(.0290,.0944,z+.0012),'giallo',bevel=0) for z in np.linspace(.0520,.0770,7)]+[box('sfiato',(s*.0382-.0006,.020+i*.012,.0560),(s*.0382+.0006,.0275+i*.012,.0740),'nero',bevel=0) for s in(-1,1) for i in range(5)]
    # posto di guida con gabbia
    S+=[box('pedana',(-.046,-.108,.0440),(.046,.006,.0520),'giallo',bevel=.0025,seg=2),*sedile(0,-.062,.0520,'nero',.034,.040,.030),box('consolle',(-.028,-.010,.0520),(.028,.006,.0760),'nero',bevel=.002,seg=2),tube('leva',[(-.012,-.010,.074),(-.014,-.022,.090)],.0012,'acciaio',6),elli((-.014,-.022,.0905),(.0026,)*3,'rosso_l','pomello',10),tube('leva',[(.012,-.010,.074),(.014,-.020,.088)],.0012,'acciaio',6),elli((.014,-.020,.0885),(.0026,)*3,'nero','pomello',10)]
    for s in(-1,1): S+=[tube('gabbia',spline([(s*.044,.002,.052),(s*.044,.000,.116),(s*.043,-.010,.1235),(s*.043,-.090,.1235),(s*.044,-.100,.116),(s*.044,-.102,.052)],5),.0030,'giallo',10)]
    S+=[tube('gabbia',[(-.043,y,.1230),(.043,y,.1230)],.0028,'giallo',10) for y in(-.012,-.088)]+[box('tettuccio',(-.0480,-.100,.1245),(.0480,.000,.1285),'giallo',bevel=.0018,seg=2)]
    S+=[lathe('lampeg',[(0,.0150),(.0050,.0142),(.0066,.0110),(.0070,.0030),(.0070,.0008)],'lampa',20,(.026,-.080,.1290)),cyl('lampeg',(.026,-.080,.1280),.0082,.0022,'nero',seg=20)]+[tube('marmitta',spline([(.026,.040,.084),(.026,.040,.112),(.026,.038,.122),(.026,.030,.128)],5),.0036,'cromo',12)]+[q for s in(-1,1) for q in faro_tondo(s*.036,.0010,.1180,.0055,.0036,'led','nero')]+[box('stop',(s*.040-.005,-.1140,.034),(s*.040+.005,-.1118,.040),'ledr',bevel=.0006,seg=1) for s in(-1,1)]
    # lama curva con strisce
    bm=bmesh.new(); R=[]
    for i in range(13):
        t=i/12; a=-.55+1.25*t; R.append([bm.verts.new((x,.1500+.034*(1-math.cos(a-.15))+.004*abs(x/.082)**3,.0060+.056*t)) for x in np.linspace(-.082,.082,25)])
    for a,b in zip(R,R[1:]): [bm.faces.new((a[k],a[k+1],b[k+1],b[k])) for k in range(24)]
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); l=kit._finish('lama',bm,'giallo',smooth=True); m=l.modifiers.new('t','SOLIDIFY'); m.thickness=.0030; m.offset=0; S.append(l); S+=[box('tagliente',(-.082,.1475,.0045),(.082,.1560,.0085),'acciaio',bevel=.0008,seg=1)]
    for i in range(8): x=-.074+i*.0205; q=plate_yz('striscia',[(.1475,.0570),(.1500,.0570),(.1500,.0622),(.1475,.0622)],0,.0100,'nero',0); move(q,(x,.0155,.0))
    S+=[box('fascia_n',(x-.0050,.1650,.0600),(x+.0050,.1712,.0636),'nero',bevel=0) for x in np.linspace(-.070,.070,8)]
    return [o for o in S if o.name in bpy.data.objects]+base_antenna(-.030,-.086,.1285)
# ---------------------------------------------------------------- Greta: 4x4 da neve
def slalom():
    Y=[-.142,-.136,-.116,-.086,-.050,-.012,.020,.050,.086,.116,.134,.142]
    b=guscio('scocca',Y,dict(zb=[.030,.024,.020,.019,.019,.019,.019,.019,.019,.021,.026,.032],zs=[.0730,.0765,.0785,.0785,.0780,.0775,.0770,.0765,.0755,.0725,.0670,.0590],zt=[.0880,.1080,.1200,.1235,.1245,.1245,.1230,.1080,.0800,.0755,.0695,.0605],wb=[.058,.065,.070,.0715,.0715,.0710,.0710,.0710,.0710,.0680,.0610,.0500],ws=[.0620,.0695,.0755,.0772,.0768,.0762,.0762,.0765,.0768,.0735,.0660,.0540],wc=[.0580,.0655,.0705,.0715,.0712,.0708,.0706,.0700,.0690,.0650,.0570,.0460],wt=[.0540,.0575,.0590,.0595,.0595,.0595,.0590,.0580,.0560,.0480,.0400,.0310],co=[.001,.0025,.0035,.0040,.0040,.0040,.0038,.0030,.0040,.0040,.0026,.001]),ns=46)
    passaruota(b,r=.0370); S=liv(b)+parafango(WB,.0372,.0800,'nero',l=.0100)+parafango(-WB,.0372,.0800,'nero',l=.0100)+[box('fondo',(-.056,-.128,.0140),(.056,.126,.0190),'nylon',bevel=.001,seg=1)]
    S+=[box('soglia',(s*.0735-.0055,-.046,.0165),(s*.0735+.0055,.046,.0225),'nero',bevel=.002,seg=2) for s in(-1,1)]
    S+=[box('calandra',(-.044,.1395,.0420),(.044,.1435,.0590),'nero',bevel=.0015,seg=1),box('paraurti',(-.0700,.1400,.0240),(.0700,.1520,.0385),'nero',bevel=.0040,seg=3),box('paraurti',(-.0700,-.1520,.0240),(.0700,-.1400,.0385),'nero',bevel=.0040,seg=3)]
    for s in(-1,1):
        S+=faro_tondo(s*.0520,.1380,.0525,.0080,.0045)+faro_tondo(s*.0330,.1530,.0560,.0098,.0055,'led','nero')+faro_tondo(s*.0110,.1530,.0560,.0098,.0055,'led','nero')+[box('stop',(s*.0640-.0052,-.1455,.0560),(s*.0640+.0052,-.1420,.0760),'ledr',bevel=.0008,seg=1),box('specchio',(s*.0860-.0062,.0450,.0800),(s*.0860+.0062,.0520,.0900),'nero',bevel=.0018,seg=2),box('specchio',(s*.0765-.0060,.0470,.0800),(s*.0765+.0060,.0500,.0830),'nero',bevel=.0008,seg=1),box('paraspruzzi',(s*.066-.0150,-.1290,.010),(s*.066+.0150,-.1278,.036),'rosso_l',bevel=0),box('paraspruzzi',(s*.066-.0150,.0440,.010),(s*.066+.0150,.0452,.034),'rosso_l',bevel=0)]
    S+=[tube('barra_f',[(-.046,.1500,.0450),(.046,.1500,.0450)],.0022,'nero',8)]
    # sci e racchette sul tetto
    S+=[box('barra_t',(-.062,y-.0030,.1300),(.062,y+.0030,.1338),'nero',bevel=.0012,seg=1) for y in(-.070,.004)]+[cyl('piede',(s*.058,y,.1240),.0032,.0070,'nero',seg=10) for s in(-1,1) for y in(-.070,.004)]
    for x,m in((-.034,'celeste'),(-.018,'celeste')): S+=[nastro_sci(x,m)]+[box('attacco',(x-.0042,-.040,.1368),(x+.0042,-.012,.1420),'nero',bevel=.0010,seg=1),box('attacco',(x-.0038,-.004,.1368),(x+.0038,.010,.1408),'rosso_l',bevel=.0010,seg=1)]
    for x in(.014,.026): S+=[tube('racchetta',[(x,-.130,.1360),(x+.004,.110,.1360)],.0013,'alu',7),tube('manopola',[(x+.0036,.086,.1360),(x+.004,.112,.1360)],.0026,'nero',8),cyl('rotella',(x+.0003,-.1180,.1360),.0068,.0012,'nero',seg=16,axis=1,bevel=0)]
    S+=[tube('elastico',spline([(-.044,y,.1338),(-.040,y,.1440),(.030,y,.1420),(.034,y,.1338)],5),.0010,'ledr',5) for y in(-.0740,.0080)]
    return S+base_antenna(.046,-.110,.1230)
def nastro_sci(x,mat):
    P=spline([(0,-.150,.1366),(0,-.060,.1348),(0,.060,.1348),(0,.118,.1376),(0,.140,.1452),(0,.147,.1500)],8); bm=bmesh.new(); R=[]
    for i,p in enumerate(P): w=.0064*(1 if i<len(P)-7 else max(.25,1-((i-len(P)+7)/7)**2)); R.append([bm.verts.new((x+s*w,p.y,p.z)) for s in(-1,1)])
    for a,b in zip(R,R[1:]): bm.faces.new((a[0],a[1],b[1],b[0]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); o=kit._finish('sci',bm,mat); m=o.modifiers.new('t','SOLIDIFY'); m.thickness=.0016; m.offset=0; return o
# ---------------------------------------------------------------- il Custode: carro d'epoca
def carro():
    # cofano stretto e lungo, carrozza alta con le tende, parafanghi staccati, pedane
    b=guscio('carrozza',[-.152,-.147,-.130,-.090,-.040,.004,.018,.030],dict(zb=.026,zs=[.0760,.0790,.0800,.0800,.0800,.0800,.0795,.0780],zt=[.1200,.1290,.1335,.1345,.1345,.1330,.1270,.0960],wb=[.048,.052,.055,.056,.056,.055,.053,.050],ws=[.052,.0570,.0602,.0615,.0615,.0600,.0580,.0545],wc=[.0505,.0555,.0588,.0600,.0600,.0586,.0565,.0530],wt=[.0420,.0480,.0510,.0520,.0520,.0505,.0490,.0490],co=[.002,.0040,.0055,.0060,.0060,.0055,.0035,.001]),ns=36)
    c=guscio('cofano',[.024,.040,.070,.105,.130,.136],dict(zb=.028,zs=[.0740,.0740,.0735,.0725,.0712,.0700],zt=[.0800,.0800,.0790,.0775,.0760,.0745],wb=[.046,.042,.036,.030,.026,.025],ws=[.050,.0455,.0385,.0320,.0275,.0262],wc=[.044,.040,.0335,.0275,.0235,.0225],wt=[.028,.025,.020,.016,.013,.012],co=[.003,.003,.0028,.0026,.0024,.002]),ns=20)
    S=liv(b)+[c]; c.data.materials.clear(); c.data.materials.append(kit.material('vetro_n'))
    for s in(-1,1):
        S+=[parafango_pieno(WB,s*.0650,.020,.0375,.0300,'vetro_n',-14,205,.006),parafango_pieno(-WB,s*.0650,.020,.0385,.0330,'vetro_n',-25,198,.004),box('pedana',(s*.0660-.0120,-.050,.0180),(s*.0660+.0120,.048,.0215),'vetro_n',bevel=.0010,seg=1)]+[box('riga_p',(s*(.0580+.0050*i)-.0008,-.046,.0215),(s*(.0580+.0050*i)+.0008,.044,.0222),'argento',bevel=0) for i in range(4)]
        # lanterne di ottone con la fiamma e fari a uovo
        S+=[box('lanterna',(s*.0650-.0050,.0180,.0800),(s*.0650+.0050,.0280,.0960),'lampa',bevel=.0010,seg=1)]+[box('mont',(s*.0650+dx*.0052-.0007,.0230+dy*.0052-.0007,.0790),(s*.0650+dx*.0052+.0007,.0230+dy*.0052+.0007,.0970),'ottone',bevel=0) for dx in(-1,1) for dy in(-1,1)]+[lathe('cappello',[(0,.0100),(.0014,.0085),(.0024,.0060),(.0068,.0012),(.0072,0),(0,-.0002)],'ottone',4 if 0 else 16,(s*.0650,.0230,.0966)),cyl('piede',(s*.0650,.0230,.0772),.0040,.0022,'ottone',seg=14),tube('braccetto',[(s*.0540,.0230,.0760),(s*.0650,.0230,.0774)],.0013,'ottone',6)]
        S+=[elli((s*.0410,.1190,.0720),(.0098,.0150,.0098),'argento','faro_u')]+faro_tondo(s*.0410,.1310,.0720,.0084,.0034,'lampa','argento')+[tube('staffa',[(s*.0280,.1160,.0640),(s*.0410,.1170,.0640)],.0014,'argento',6)]
        S+=[box('stop',(s*.0480-.0036,-.1560,.0450),(s*.0480+.0036,-.1530,.0540),'ledr',bevel=.0008,seg=1),tube('maniglia',spline([(s*.0618,-.006,.0720),(s*.0640,-.004,.0720),(s*.0640,.006,.0720),(s*.0618,.008,.0720)],3),.0008,'argento',5)]
        # corrimano e pinnacoli sul tetto
        S+=[tube('corrimano',spline([(s*.0440,-.140,.1340),(s*.0445,-.138,.1410),(s*.0450,-.090,.1420),(s*.0450,-.030,.1420),(s*.0440,.000,.1400),(s*.0435,.002,.1330)],5),.0011,'argento',6)]+[lathe('pinnacolo',[(0,.0190),(.0012,.0170),(.0026,.0140),(.0012,.0110),(.0020,.0090),(.0038,.0050),(.0022,.0025),(.0042,.0)],'argento',14,(s*.0420,y,.1330)) for y in(-.142,.004)]
    # calandra verticale con listelli, statuina a pipistrello, paraurti
    S+=[box('calandra',(-.0255,.1350,.0300),(.0255,.1400,.0800),'argento',bevel=.0034,seg=3),box('calandra',(-.0215,.1396,.0345),(.0215,.1406,.0750),'nero',bevel=.0010,seg=1)]+[box('listello',(x-.0005,.1400,.0340),(x+.0005,.1418,.0755),'argento',bevel=0) for x in np.linspace(-.020,.020,13)]+[plate_yz('ala_s',[(.128,.0830),(.136,.0800),(.140,.0830),(.132,.0905)],s*.0030,.0012,'argento',.0003) for s in(-1,1)]
    for s in(-1,1): w=plate_yz('ala_p',[(0,0),(.010,.0060),(.0160,.0010),(.0105,.0018),(.0080,-.0010),(.0050,.0010),(.0030,-.0014)],0,.0010,'argento',.0002); w.matrix_world=Matrix.Translation((0,.1360,.0840))@Matrix.Rotation(-s*math.pi/2,4,'Z'); S.append(w)
    S+=[elli((0,.1362,.0845),(.0024,.0024,.0042),'argento','pipistrello',10),paraurti([(-.0720,.1360,.0300),(-.0500,.1500,.0295),(0,.1540,.0290),(.0500,.1500,.0295),(.0720,.1360,.0300)],.0026,'argento'),paraurti([(-.0660,-.1560,.0320),(0,-.1610,.0315),(.0660,-.1560,.0320)],.0026,'argento'),box('fondo',(-.044,-.140,.0150),(.044,.128,.0200),'nylon',bevel=.001,seg=1)]+[box('griglia_c',(s*.0330-.0004+dx,.050+i*.009,.0440),(s*.0330+.0004+dx,.0545+i*.009,.0640),'argento',bevel=0) for s in(-1,1) for i,dx in enumerate([s*.0075,s*.0055,s*.0036,s*.0018,s*.0002])]
    return S+base_antenna(.0,-.120,.1390)
AUTO=dict(treruote=(treruote,'coppa'),prototipo=(prototipo,'turbina'),dorata=(dorata,'raggi'),mulo=(mulo,'lamiera'),ruspa=(ruspa,None),slalom=(slalom,'rally'),carro=(carro,'legno'))
def ruote_prova(nome,gomma,r):
    import ruote
    for i,(sx,y) in enumerate(((1,WB),(-1,WB),(1,-WB),(-1,-WB))):
        if r is None: return
        w=.0265 if y>0 else .0305
        if nome in STRETTE: w=.0215
        L=ruote.gomma(gomma,w)+ruote.cerchio(r,w)
        if nome in TRE:
            if y>0 and sx<0: continue
            if y>0: sx=1; [move(o,(0,y,WR)) for o in L]; continue
        for o in L: move(o,(sx*TR,y,WR),(0,0,0 if sx>0 else 180))
STRETTE=('dorata','treruote','mulo','carro','slalom'); TRE=('treruote',)
