"""la villetta del rampollo playboy, due piani: soggiorno con bar e camino, scala con rampa di libri e assi, camera con letto tondo"""
from stanze import *; from stanze import _finish_
from furn import tape, cushion, bookstack, bookrow, socket, curtain
DIM=(0,0,12.5,9); X1,Y1=12.5,9; Z2,HS,HT=2.80,2.60,5.30; BANDE=[0,HS,Z2]; SOLAIO=2.70; SX,PED,ALZ,NG,YS=3.6,.38,.175,16,6.5; SF=SX+PED*NG
SOLE=dict(dir=(-.90,-.33,.255),col=(21.0,11.2,4.9),hdri='belfast_sunset_puresky_2k.hdr',k=2.0,gira=-.305,tinta=(1.04,.98,.98),max=7.0,cielo='cielo_villetta.jpg',vista=.62,foto=.30,sat=1.25,fuori=[-.36,-.36,99,99],raggi=[-.02,-.02,12.5,9],mappa=[8192,3072])
SALTA=('floor','w_','ceil','tetto','battiscopa','spalletta','davanzale','tappeto','tenda','manifesto','cornice','neon','supporto','cuscino_r','riga','freccia','nastro','rampa','fascia','naso','glass')
OPACHI=('wall_crema','wall_sasso','wall_palissandro','wall_damasco','wall_boiserie','ceiling','laterizio'); DENTRO=[(-.36,12.86,-.36,9.36,-1,6)]
QUOTE=[(-.1,12.6,-.1,9.1,-.05,.80),(2.7,9.9,6.2,9.1,.7,3.6),(3.4,12.6,-.1,9.1,2.7,3.6)]
TEXTILE=dict(floor_spina=2048,floor_moquette=1024,wall_sasso=1024,wall_palissandro=1024,wall_damasco=1024,wall_boiserie=1024,manifesti=2048,leopardo=1024,velluto_a=512,velluto_r=512,raso=512)
nuovi(floor_spina=T_((.155,.080,.038),'herringbone_parquet',2.3,rough=.62,nor=.5,special=5,specchio=1,segni=0),floor_spina2=T_((.155,.080,.038),'herringbone_parquet',2.3,rough=.70,nor=.5,special=5,specchio=0,segni=0),floor_moquette=T_((.40,.115,.022),'curly_teddy_natural',.42,nor=1.3,special=5,specchio=0,segni=3,velluto=.7),
 wall_crema=T_((.70,.60,.45),'beige_wall_001',1.5,nor=.6),wall_sasso=T_((.27,.155,.095),'stacked_stone_wall',1.7,nor=1.4),wall_palissandro=T_((.185,.058,.024),'rosewood_veneer1',1.2,rough=.75),wall_damasco=T_((.115,.050,.022),'floral_jacquard',.62,rough=.9,nor=.8),wall_boiserie=T_((.085,.032,.018),'dark_paneled_wood',1.9,rough=.9,nor=1.2),laterizio=C((.40,.36,.30),.9),
 legno_scala=T_((.17,.082,.036),'walnut_veneer',1.0,rough=.6),alzata=C((.60,.52,.40),.5),asse_r=T_((.40,.245,.12),'oak_veneer_01',1.83,rough=.95),marmo=T_((.60,.585,.56),'acg:Marble012',.95,rough=.35,nor=.2),noce=T_((.17,.082,.036),'walnut_veneer',.8,rough=.55),pelle=T_((.70,.655,.565),'leather_white',.55,nor=.9,rough=.8,velluto=.12),pelle_n=T_((.030,.026,.024),'leather_white',.5,nor=1.0,rough=.7),
 velluto_r=T_((.27,.010,.026),'velour_velvet',.5,velluto=1.3),velluto_a=T_((.045,.16,.17),'velour_velvet',.5,velluto=1.1),velluto_o=T_((.52,.27,.045),'velour_velvet',.5,velluto=.9),raso=T_((.42,.008,.030),'crepe_satin',.7,rough=.42,velluto=.35),leopardo=T('leopardo',.50,velluto=.7,rough=1.1),tenda_v=T_((.25,.013,.026),'velour_velvet',.5,trans=.18,velluto=.8),manifesti=T('manifesti_villetta',1,rough=1.0),
 rame=C((.70,.32,.17),.30,1),specchio_m=C((.86,.86,.87),.035,1),oro=C((.86,.60,.24),.24,1),smalto_n=C((.016,.015,.017),.16),smalto_b=C((.80,.78,.73),.22),vetro_v=C((.012,.050,.020),.06),vetro_m=C((.075,.022,.006),.06),neon_r=C((1,1,1),.4,emit=(24,2.6,9.5)),braci=C((1,1,1),.6,emit=(2.6,.62,.10)),lava=C((1,1,1),.5,emit=(7,1.5,.25)),globo=C((1,1,1),.5,emit=(6.2,4.5,2.7)),led_o=C((1,1,1),.5,emit=(5.2,3.0,1.2)),cenere=C((.10,.09,.085),.95),riga=C((.80,.77,.70),.6),ghiaccio=C((.75,.80,.84),.08),vinile=C((.012,.012,.013),.22),etich=C((.62,.10,.05),.5),carta_o=C((.80,.58,.24),.35,.8))
TAPPETI={1:[.0072,.0210,.0044,'tappeto_villetta_pelo.jpg',True],2:[2.8072,.0125,.0030,'tappeto_villetta_leopardo.jpg'],3:[.0072,.0100,.0028,'tappeto_villetta_persiano.jpg']}
SONDE=[[[0,0,0],[12.5,6.5,2.6],[10.9,3.0,.9],[8.4,-1,-1],[13,6.55,2.68]],[[0,0,0],[12.5,6.5,2.6],[6.4,5.3,.7],[3.6,-1,-1],[8.4,6.55,2.68]],[[0,0,0],[9.7,9,5.3],[1.75,5.7,1.5],[-1,-1,-1],[3.6,10,9]],[[0,0,0],[9.7,9,5.3],[6.4,7.7,3.0],[3.6,6.5,-1],[9.7,10,9]],[[3.6,0,2.8],[12.5,4.84,5.3],[8.0,1.6,3.6],[3.5,-1,2.66],[13,4.9,9]],[[3.6,4.96,2.8],[12.5,9,5.3],[11,6.9,3.6],[3.5,4.88,2.66],[13,10,9]]]
EMETTE={}; W1=(1.75,4.95,.32,4.80); S1=(4.3,7.7,.04,2.35); S2=(9.1,11.7,.95,2.2); U1=(5.3,7.9,2.98,5.02); U2=(9.5,11.3,3.75,5.02); D1=(11.30,12.40,Z2,Z2+2.12); D2=(4.35,5.90,Z2,Z2+2.12)
zr=lambda x:.105+.4605*(x-3.26) # quota della rampa
def guscio():
    pavimento((0,X1,0,Y1),'floor_spina','legno',[(SX,X1,YS,Y1)],lm=80); pavimento((SX,X1,0,4.9),'floor_moquette','moquette',z=Z2,lm=70,sotto=.3,nome='floor2'); pavimento((SX,X1,4.9,Y1),'floor_spina2','legno',[(SX,SF,YS,Y1)],z=Z2,lm=78,sotto=.3,nome='floor2')
    soffitto((SX,X1,0,YS),HS,'ceiling',lm=20); soffitto((0,X1,0,Y1),HT,'ceiling',lm=18); 
    involucro(0,0,X1,Y1,HT,dict(s=[S1,S2,U1,U2],o=[W1]))
    k=dict(lm=44,matb='smalto_b',sp=.3); muro('o',0,0,(0,Y1),HT,'wall_crema',1,[W1],**k); muro('s0',1,0,(0,SX),HT,'wall_boiserie',1,[],**k); muro('s1',1,0,(SX,X1),HS,'wall_crema',1,[S1,S2],**k); muro('s2',1,0,(SX,X1),HT-Z2,'wall_damasco',1,[U1,U2],z0=Z2,**k)
    muro('n0',1,Y1,(0,SX),HT,'wall_crema',-1,[],**k); muro('n1',1,Y1,(SX,SF),HT,'wall_crema',-1,[],batt=False,sp=.3,lm=44); muro('n2',1,Y1,(SF,X1),HT-Z2,'wall_boiserie',-1,[],z0=Z2,**k); muro('e1',0,X1,(0,YS),HS,'wall_sasso',-1,[],batt=False,sp=.3,lm=44); muro('e2',0,X1,(0,4.84),HT-Z2,'wall_damasco',-1,[],z0=Z2,**k); muro('e3',0,X1,(4.96,Y1),HT-Z2,'wall_boiserie',-1,[],z0=Z2,**k)
    muro('bar',1,YS,(SF,X1),HS,'wall_palissandro',-1,[],batt=False,sp=.3,lm=44)
    # fianco della scala: segue i gradini
    bm=bmesh.new(); V={}; v=lambda x,z:V.setdefault((round(x,4),round(z,4)),None) or V.__setitem__((round(x,4),round(z,4)),bm.verts.new((x,YS,z))) or V[(round(x,4),round(z,4))]
    for i in range(NG): x=SX+PED*i; z=[ALZ*j for j in range(i+2)]; [bm.faces.new((v(x,z[j]),v(x+PED,z[j]),v(x+PED,z[j+1]),v(x,z[j+1]))) for j in range(i+1)]
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); o=_finish_('w_scala',bm,'wall_palissandro',lm=44,col=1); o.data.flip_normals() if o.data.polygons[0].normal.y>0 else None; urto(SX-.02,SF,YS-.004,YS+.2,-.05,.12)
    for i in range(NG): urto(SX+PED*i-.02,SX+PED*(i+1),YS-.004,YS+.10,-.05,ALZ*(i+1)-.01)
    # tramezzo di sopra, con due passaggi ad arco basso
    muro('t1',1,4.84,(SX,X1),HT-Z2,'wall_damasco',-1,[D1,D2],z0=Z2,**{**k,'sp':.12}); muro('t2',1,4.96,(SX,X1),HT-Z2,'wall_boiserie',1,[D1,D2],z0=Z2,**{**k,'sp':.12}); [stipite(1,4.84,4.96,a,b,h-Z2,'smalto_b',z0=Z2) for a,b,_,h in (D1,D2)]
    # bordo del solaio
    k=dict(lm=40,col=0); quad('fascia',[(SX,0,HS),(SX,YS,HS),(SX,YS,Z2),(SX,0,Z2)],'smalto_b',flip=True,**k); quad('fascia',[(SX,YS,HS),(SF,YS,HS),(SF,YS,Z2),(SX,YS,Z2)],'smalto_b',flip=True,**k); urto(SX,X1,0,YS,HS,Z2-.004); urto(SF,X1,YS,Y1,HS,Z2-.004)
    finestrone(0,0,*W1,1,4,6,'smalto_n',prof=.35); spalletta(0,0,-.35,W1,'wall_crema',soglia='marmo'); finestrone(1,0,*S1,1,4,1,'smalto_n',prof=.35,fr=.06); spalletta(1,0,-.35,S1,'wall_crema',soglia='marmo'); finestra(1,0,*S2,1,.35,'smalto_b',mur='wall_crema',davanzale='marmo',traverse=0,montanti=2); finestrone(1,0,*U1,1,4,1,'smalto_n',prof=.35,fr=.06); spalletta(1,0,-.35,U1,'wall_damasco',soglia='marmo'); finestra(1,0,*U2,1,.35,'smalto_b',mur='wall_damasco',davanzale='marmo',traverse=0)
    if 1: urto(S1[0]-.1,S1[1]+.1,-.25,.0,-.05,.95); urto(U1[0]-.1,U1[1]+.1,-.25,.0,Z2-.05,Z2+.95)
def scala():
    gradini(0,YS,Y1,SX,1,NG,ALZ,PED,0,'legno_scala','legno',naso=.026,sp=.040,matalz='alzata')
    for i in range(NG): x=SX+PED*i-.026; box('naso',(x-.0015,6.54,ALZ*(i+1)-.030),(x+.022,7.62,ALZ*(i+1)+.0016),'brass',bevel=.001,seg=1,lm=0,col=0,tl=4)
    P=[(2.74,0,0),(3.26,0,.105),(5.20,0,zr(5.20)),(7.12,0,zr(7.12)),(9.02,0,zr(9.02)),(9.42,0,2.828),(9.82,0,2.803)]
    passerella([(x,8.65,z) for x,_,z in P],.64,3,'asse_r','compensato',.024,3,sponde='noce',hs=.030)
    # la discesa comoda: materassini di velluto sulle assi, frenano da soli
    h=.055; passerella([(x,7.98,max(0,z-h*1.05)) for x,_,z in P[1:]],.60,3,'asse_r',None,.024,8); [sup('materasso',(a[2]+b[2])/2,cx=(a[0]+b[0])/2,cy=7.98,a=0,hx=(b[0]-a[0])/2+.012,hy=.32,s=(b[2]-a[2])/(b[0]-a[0])) for a,b in zip(P,P[1:])]
    L=8; dx=(9.36-3.20)/L; an=math.degrees(math.atan(.4605))
    for i in range(L): xc=3.20+dx*(i+.5); o=materassino(dx/math.cos(rad(an))-.012,.64,h,('velluto_r','velluto_o','velluto_a','leopardo')[i%4],i); move(o,(0,0,0),(0,-an if 0<i<L-1 else -an*(.97 if i else .86),0)); move(o,(xc,7.98,min(zr(xc),2.80)))
    for a,b in ((P[0],P[1]),): o=materassino(b[0]-a[0]+.10,.64,.05,'velluto_a',9); move(o,(0,0,0),(0,-9,0)); move(o,((a[0]+b[0])/2-.04,7.98,(a[2]+b[2])/2+.004))
    # le pile di libri che reggono le assi
    r=random.Random(12)
    for y in (8.65,7.98):
        for i in range(1,NG-1):
            if i%2==0 and y>8: continue
            if i%2 and y<8: continue
            x=SX+PED*i+.205; z0=ALZ*(i+1); g=zr(x)-.027-z0-.045; n=3; t=[r.uniform(.7,1.3) for _ in range(n)]; t=[g*v/sum(t) for v in t]
            for q in (-.16,.17): bookstack((x+.02,y+q,z0),[(r.randrange(28),r.uniform(.14,.18),r.uniform(.20,.24),v) for v in t],90+r.uniform(-12,12),r.randrange(99))
    bookstack((2.98,8.95,0),[(5,.17,.24,.03),(11,.16,.23,.028)],10,3) if 0 else None
    parapetto([(SX+.02,YS-.03,ALZ+.02),(SF-.38,YS-.03,Z2)]); parapetto([(SF-.38,YS-.03,Z2),(SX+.03,YS-.03,Z2)],passo=1.2) if 0 else parapetto([(SX+.03,.02,Z2),(SX+.03,YS-.03,Z2),(SF-.40,YS-.03,Z2)],passo=1.25)
def materassino(l,w,h,mat,seme=1):
    """cuscino piatto trapuntato, faccia di sopra a z=0"""
    nx,ny=max(8,int(l/.04)),max(8,int(w/.04)); bm=bmesh.new(); r=random.Random(seme); B=[(-l/4,-w/4),(l/4,-w/4),(-l/4,w/4),(l/4,w/4),(0,0)]; V=[]
    for j in range(ny+1):
        row=[]
        for i in range(nx+1): x,y=-l/2+l*i/nx,-w/2+w*j/ny; e=min(x+l/2,l/2-x,y+w/2,w/2-y); d=min(math.hypot(x-a,y-b) for a,b in B); row.append(bm.verts.new((x,y,-h+h*min(1,max(0,e)/.06)**.42-.012*max(0,1-d/.07)**1.5+r.uniform(-.0008,.0008))))
        V.append(row)
    for j in range(ny):
        for i in range(nx): bm.faces.new((V[j][i],V[j][i+1],V[j+1][i+1],V[j+1][i]))
    bm.faces.new([v for v in V[0]]+[V[j][nx] for j in range(1,ny+1)]+V[ny][nx-1::-1]+[V[j][0] for j in range(ny-1,0,-1)]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); bm.faces.ensure_lookup_table(); bmesh.ops.reverse_faces(bm,faces=bm.faces[:]) if bm.faces[nx+2].normal.z<0 else None; return _finish_('cuscino_r',bm,mat,smooth=True,lm=70,col=0)
def bottiglia(x,y,z,col='vetro_v',h=.30,r=.038,capsula='oro'):
    a=[lathe('bottiglia',[(0,.004),(r*.8,.0),(r,.006),(r,h*.52),(r*.86,h*.62),(r*.42,h*.78),(r*.36,h*.90),(r*.42,h*.905),(r*.42,h*.93),(r*.36,h*.94),(r*.36,h),(0,h)],col,18,(x,y,z),lm=0,col=0),lathe('bottiglia',[(r*.40,h*.80),(r*.45,h*.81),(r*.45,h*1.003),(0,h*1.005)],capsula,14,(x,y,z),lm=0,col=0),lathe('bottiglia',[(r*1.008,h*.14),(r*1.008,h*.42)],'paper',18,(x,y,z),lm=0,col=0)]; return a
def calice(x,y,z,h=.21,r=.026,vino=None):
    o=[lathe('calice',[(0,.003),(.030,.0),(.031,.002),(.006,.007),(.0035,.02),(.0035,h*.42),(.010,h*.47),(r*.92,h*.62),(r,h*.80),(r*.82,h)],'glass',16,(x,y,z),lm=0,col=0)]
    if vino: o.append(lathe('vino',[(0,h*.46),(.010,h*.48),(r*.88,h*.62),(r*.95,h*.72),(0,h*.72)],vino,14,(x,y,z),lm=0,col=0))
    return o
def secchiello(x,y,z=0,r=.105,h=.20):
    lathe('secchiello',[(0,.004),(r*.72,.0),(r*.76,.008),(r*.98,h*.93),(r*1.04,h*.95),(r*1.05,h),(r*.98,h*.985),(r*.92,h*.93),(r*.72,.02),(0,.018)],'chrome',36,(x,y,z),lm=0); [lathe('secchiello',[(0,-.012),(.012,0),(0,.012)],'oro',12,(x+q*(r+.004),y,z+h*.82),lm=0,col=0) for q in (-1,1)]; g=bottiglia(0,0,0,h=.32,r=.044); group(g,(0,0,0),(0,17,25)); group(g,(x-.02,y-.01,z+.045)); R_=random.Random(int(x*77))
    for i in range(14): a=6.28*i/14*2.4; q=r*.78*math.sqrt((i+.5)/14); o=box('ghiaccio',(-.013,-.013,-.013),(.013,.013,.013),'ghiaccio',bevel=.004,seg=1,lm=0,col=0); move(o,(x+q*math.cos(a),y+q*math.sin(a),z+h*.90+R_.uniform(-.006,.010)),(R_.uniform(0,90),R_.uniform(0,90),R_.uniform(0,90)))
def soggiorno():
    # divano a moduli curvi attorno al tavolino, aperto verso il camino
    cx,cy=5.55,3.10; r=random.Random(4); n=6; a0,a1=-128,128; q=(a1-a0)/n
    for i in range(n):
        a=a0+q*i+.35; b=a0+q*(i+1)-.35; arco('divano',cx,cy,.98,1.66,.02,.20,a+.8,b-.8,'smalto_n',10,12,8,14,lm=0); arco('divano',cx,cy,.92,1.52,.17,.43,a,b,'pelle',18,20,4.2,7,.012,lm=48); arco('divano',cx,cy,1.42,1.74,.17,.78,a,b,'pelle',18,20,4.0,7,.015,lm=48)
        for g in (.33,.67): p=rad(a+(b-a)*g); 
    for i in range(n): p,p2=a0+q*i+2,a0+q*(i+1)-2; urto_gir(cx+1.33*math.cos(rad((p+p2)/2)),cy+1.33*math.sin(rad((p+p2)/2)),rad((p+p2)/2+90),1.33*math.sin(rad(q/2))+.05,.40,-.05,.6)
    for a,rr,z,m,s,t in ((-104,1.30,.60,'velluto_a',.42,25),(-52,1.30,.60,'leopardo',.44,-10),(-34,1.26,.58,'velluto_o',.36,12),(38,1.30,.60,'velluto_r',.42,8),(66,1.28,.60,'leopardo',.42,-14),(108,1.30,.60,'velluto_a',.42,-8)):
        o=cushion('cuscino',(s,.14,s),m,2.6,int(a+200),res=.03,lm=0); move(o,(0,0,0),(14,t,0)); move(o,(0,0,0),(0,0,a-90)); move(o,(cx+rr*math.cos(rad(a)),cy+rr*math.sin(rad(a)),z))
    cuore(cx+1.24*math.cos(rad(4)),cy+1.24*math.sin(rad(4)),.62,.46,'velluto_r',94,incl=74,lm=0); tappeto_tondo(4.55,3.10,1.42,1,alto=.020)
    # tavolino di marmo e quello che resta della serata
    x,y=5.0,3.10; lathe('tavolino',[(0,.0),(.28,.0),(.29,.012),(.10,.05),(.055,.12),(.055,.30),(.10,.345),(.30,.352),(0,.352)],'oro',40,(x,y,.02),lm=0); lathe('tavolino',[(0,.372),(.56,.372),(.575,.382),(.575,.398),(.56,.408),(0,.408)],'marmo',56,(x,y,0),lm=70); z=.408
    secchiello(x+.14,y+.18,z); [calice(x+a,y+b,z,vino='lava' if 0 else None) for a,b in ((-.18,.22),(-.30,.05),(.30,-.16),(-.05,-.32))]; bottiglia(x-.10,y-.05,z,'vetro_m',.29,.040); model('lambis_shell',(x+.33,y+.05,z),(0,0,40),col=0); lathe('posacenere',[(0,.006),(.07,.0),(.085,.028),(.078,.032),(.065,.014),(0,.012)],'marmo',28,(x-.32,y-.22,z),lm=0,col=0)
    # camino a cappa sospesa, in rame
    x,y=2.02,3.15; lathe('camino',[(0,.0),(.58,.0),(.60,.02),(.60,.15),(.62,.17),(.62,.20),(.54,.20),(.50,.14),(0,.13)],'marmo',56,(x,y,0),lm=60); lathe('camino',[(.52,1.02),(.56,1.02),(.565,1.06),(.42,1.34),(.22,1.74),(.135,2.02),(.13,2.10),(.13,HT),(.12,HT),(.12,2.08),(.21,1.72),(.41,1.32),(.52,1.06)],'rame',56,(x,y,0),lm=0,tl=2); [tube('camino',[(x+.55*math.cos(a),y+.55*math.sin(a),1.03),(x+.12*math.cos(a),y+.12*math.sin(a),2.35)],.006,'oro',6,lm=0,col=0) for a in ()]
    mucchio(x,y,.44,.045,'cenere',5); bpy.context.collection.objects[-1].matrix_world.translation.z=.135
    for a,b,t in ((-10,.0,0),(35,.0,1),(80,.05,1)): c=cyl('ceppo',(-.24,0,0),.042-.004*t,.48,'bark' if 'bark' in MATS else 'legno_scala',seg=14,axis=0,lm=0); move(c,(0,0,0),(0,(-6,7,10)[t],a)); move(c,(x,y,.205+.055*t+b))
    for i in range(16): a=r.uniform(0,6.28); q=r.uniform(.04,.26); o=box('brace',(-.02,-.015,-.012),(.02,.015,.012),'braci',bevel=.005,seg=1,lm=0,col=0,lamp=1); move(o,(x+q*math.cos(a),y+q*math.sin(a),.185),(r.uniform(-30,30),r.uniform(-30,30),r.uniform(0,180)))
    for a,b,s in ((0,0,1.0),(.10,.06,.7),(-.11,.05,.75),(.02,-.10,.65)): fiamma(x+a,y+b,.25,s*1.25,1)
    lampada(x,y,.46,.09,[52,20,5.2]); urto_gir(x,y,0,.56,.56,-.05,.5); urto_gir(x,y,rad(45),.56,.56,-.05,.5)
    # mobile con lo stereo, contro il fianco della scala
    model('modern_wooden_cabinet',(8.25,6.21,0),(0,0,180),(.86,1,.86),tl=3); z=.585; o=[box('giradischi',(-.21,-.17,.0),(.21,.17,.085),'noce',bevel=.004,lm=0),cyl('giradischi',(-.04,0,.085),.150,.012,'alu',seg=48,lm=0,col=0),cyl('giradischi',(-.04,0,.097),.150,.002,'vinile',seg=48,bevel=.0004,lm=0,col=0),cyl('giradischi',(-.04,0,.0985),.050,.001,'etich',seg=32,bevel=0,lm=0,col=0),tube('giradischi',spline([(.16,.10,.12),(.155,.0,.122),(.10,-.09,.112)],5),.004,'chrome',8,lm=0,col=0),cyl('giradischi',(.16,.10,.085),.022,.036,'chrome',seg=20,lm=0,col=0)]; group(o,(7.72,6.22,z),(0,0,0)); model('Television_01',(8.95,6.24,z),(0,0,180),.92,col=0)
    for sx in (7.02,9.45 if 0 else 7.02): break
    o=[box('cassa',(-.16,-.14,0),(.16,.14,.62),'noce',bevel=.006,lm=40),box('cassa',(-.145,-.146,.015),(.145,-.139,.605),'smalto_n',bevel=.004,lm=0,col=0)]; group(o,(6.92,6.30,0)); bookrow((8.12,6.24,z),.30,0,6,.30,.20) if 0 else None
    for i in range(9): g=box('ellepi',(-.155,-.0018,0),(.155,.0018,.31),('velluto_o','etich','velluto_a','leopardo','carta_o','smalto_b')[i%6],bevel=0,lm=0,col=0); move(g,(0,0,0),(-9-i*.9,0,r.uniform(-3,3))); move(g,(8.30+.02*math.sin(i),6.02-.012*i if 0 else 6.10-.014*i,z if 0 else .585+.0))
    # specchi, piante, fenicottero di ottone
    P=parte('pachira_aquatica_01','pachira_aquatica_01_b',(3.05,.55,0),tris=9000) if 0 else None
    tappeto((6.4,8.0,.0+4.98,5.86),3) if 0 else None
def bar():
    x0,x1,y0,y1=9.58,10.14,1.62,4.62; box('bancone',(x0+.06,y0+.05,.0),(x1-.04,y1-.05,.10),'smalto_n',bevel=.002,lm=0); box('bancone',(x0+.05,y0+.04,.10),(x1,y1-.04,1.02),'noce',bevel=.004,lm=44,grain=2)
    n=5; w=(y1-y0-.10)/n
    for i in range(n): # imbottitura a losanghe con i bottoni
        a=y0+.05+w*i; bm=bmesh.new(); N,M_=22,26; V=[]
        for j in range(M_+1):
            row=[]
            for k in range(N+1): u,v=k/N,j/M_; p,q=u*2+v*3,u*2-v*3; d=min(abs(p-round(p)),abs(q-round(q))); e=min(u,1-u,v,1-v); b=.034*min(1,(d/.5)**.55)*min(1,(e/.06)**.6)+.008; row.append(bm.verts.new((x0+.052-b,a+u*w,.13+v*.86)))
            V.append(row)
        for j in range(M_):
            for k in range(N): bm.faces.new((V[j][k],V[j+1][k],V[j+1][k+1],V[j][k+1]))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); o=_finish_('imbottito',bm,'velluto_r',smooth=True,lm=0,col=0,tl=2); o.data.flip_normals() if sum(p.normal.x for p in o.data.polygons)>0 else None
        for j in range(4):
            for k in range(3): u,v=(k*.5,(j*2+(k%2))/6*1.0) if 0 else (.25+.5*k*.5 if k<3 else 0,(j+.5)/4); 
    box('bancone',(x0-.02,y0-.02,1.02),(x1+.04,y1+.02,1.062),'marmo',bevel=.008,seg=3,lm=60); tube('poggiapiedi',[(x0-.10,y0+.05,.17),(x0-.10,y1-.05,.17)],.018,'oro',14,lm=0,tl=2); [tube('poggiapiedi',[(x0-.10,y,.17),(x0+.05,y,.17)],.012,'oro',10,lm=0,col=0) for y in (y0+.3,(y0+y1)/2,y1-.3)]; box('led',(x0+.02,y0+.05,1.008),(x0+.03,y1-.05,1.018),'led_o',bevel=0,lm=0,col=0,lamp=1); [lampada(x0+.01,y,1.0,.02,[3.2,1.9,.8]) for y in (2.0,2.7,3.4,4.1)]
    for i,y in enumerate((1.98,2.72,3.46,4.20)): model('bar_chair_round_01',(9.14+(.05 if i==2 else 0),y,0),(0,0,30*i),(1,1,1.02),tris=5000,tl=2.5)
    z=1.062; secchiello(9.82,2.05,z); [calice(9.80+.05*math.sin(i*2),2.45+i*.13,z,vino=('raso' if i==1 else None)) for i in range(4)]; [bottiglia(9.98,3.10+i*.11,z,c,h,q) for i,(c,h,q) in enumerate((('vetro_m',.27,.040),('vetro_v',.30,.036),('smalto_n',.25,.045)))]; lathe('shaker',[(0,0),(.036,0),(.043,.12),(.036,.15),(.020,.185),(.020,.20),(0,.205)],'chrome',24,(9.84,3.55,z),lm=0,col=0); model('Television_01',(0,0,-20),col=0) if 0 else None; model('portable_cassette_player',(9.86,4.2,z+.06),(0,0,70),col=0)
    # retrobanco: mobile, specchio, mensole di vetro con le bottiglie, luci sotto
    X=X1; box('retrobanco',(X-.40,1.15,.08),(X-.006,5.05,.90),'noce',bevel=.004,lm=44,grain=2); box('retrobanco',(X-.38,1.17,0),(X-.02,5.03,.08),'smalto_n',bevel=0,lm=0); box('retrobanco',(X-.43,1.12,.90),(X-.004,5.08,.935),'marmo',bevel=.006,lm=60)
    for i in range(6): y=1.17+i*.645; box('retrobanco',(X-.412,y+.02,.12),(X-.40,y+.625,.87),'noce',bevel=.003,lm=0,col=0,grain=2); box('retrobanco',(X-.424,y+.56,.44),(X-.412,y+.575,.58),'oro',bevel=.002,lm=0,col=0)
    box('specchio',(X-.012,1.25,1.02),(X-.004,4.95,2.30),'specchio_m',bevel=0,lm=0,col=0); r=random.Random(9)
    for zz in (1.18,1.52,1.86,2.20):
        box('mensola',(X-.19,1.25,zz-.012),(X-.012,4.95,zz),'smalto_b',bevel=.002,seg=1,lm=0,col=0); box('led',(X-.185,1.28,zz-.018),(X-.178,4.92,zz-.012),'led_o',bevel=0,lm=0,col=0,lamp=1); [lampada(X-.16,y,zz-.04,.02,[1.5,.9,.38]) for y in (1.7,2.6,3.5,4.4)]
        y=1.34
        while y<4.86:
            if zz>2: break
            t=r.random(); q=r.uniform(.028,.044); h=r.uniform(.20,.30)
            if t<.72: bottiglia(X-.10+r.uniform(-.02,.02),y,zz,r.choice(('vetro_v','vetro_m','smalto_n','vetro_v','smalto_b','raso','rame')),h,q,r.choice(('oro','velluto_r','smalto_n','chrome')))
            else: calice(X-.10,y,zz,.17)
            y+=q*2+r.uniform(.012,.06)
    box('porta',(10.60,YS-.012,.004),(11.42,YS-.002,2.05),'noce',bevel=.002,lm=40,col=0,grain=2); mostra(1,YS,-1,10.60,11.42,2.05,'oro',.05,.014); cyl('porta',(11.34,YS-.05,1.0),.022,.04,'oro',axis=1,lm=0,col=0)
def camera():
    z=Z2; x,y=8.0,3.52; lathe('letto',[(0,.0),(1.02,.0),(1.04,.03),(1.04,.20),(1.10,.22),(1.12,.25),(1.12,.29),(0,.29)],'velluto_r',72,(x,y,z),lm=44,tl=1.4); lathe('letto',[(0,.52),(1.00,.515),(1.055,.49),(1.075,.44),(1.075,.34),(1.05,.30),(0,.29)],'raso',72,(x,y,z),lm=44,tl=1.4); urto_gir(x,y,0,1.06,.80,z-.05,z+.6); urto_gir(x,y,rad(60),1.06,.80,z-.05,z+.6); urto_gir(x,y,rad(-60),1.06,.80,z-.05,z+.6)
    # copriletto leopardato, buttato di traverso
    r=random.Random(6); bm=bmesh.new(); N,M_=64,22; ph=[r.uniform(0,6.28) for _ in range(9)]; V=[]
    for j in range(M_+1):
        row=[]; t=j/M_
        for i in range(N+1):
            u=i/N; a=rad(-158+176*u+7*math.sin(5*t+ph[0])); q=.22+1.27*t+.05*math.sin(5*u*3+ph[1]); on=min(q,1.085); g=max(0,q-1.085); w=.010*math.sin(17*u+6*t+ph[2])+.008*math.sin(31*u-9*t+ph[3])+.012*math.sin(9*t+ph[4]); f=.040*g/.4*(1+math.sin(34*u+ph[5]+2*math.sin(5*u)))
            rr=on+.018+(.02 if g>0 else 0)+f; zz=.556+w-.030*max(0,on-.98)/.105*(1 if g<=0 else 1)-min(g,.42)*.98; row.append(bm.verts.new((x+rr*math.cos(a),y+rr*math.sin(a),z+max(.02,zz))))
        V.append(row)
    for j in range(M_):
        for i in range(N): bm.faces.new((V[j][i],V[j+1][i],V[j+1][i+1],V[j][i+1]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); o=_finish_('copriletto',bm,'leopardo',smooth=True,lm=0,col=0,tl=1.5); o.data.flip_normals() if sum(p.normal.z for p in o.data.polygons)<0 else None
    q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.010; q.offset=-1
    # testiera a ventaglio, a canne di velluto
    n=15
    for i in range(n): a=(i-(n-1)/2)/((n-1)/2); w=.166; h=.62+.62*math.sqrt(max(0,1-(a*.93)**2)); px=x+a*1.17; box('testiera',(px-w/2+.002,4.84-.15-.03*(1-a*a),z+.02),(px+w/2-.002,4.835,z+.24+h),'velluto_r',bevel=.050,seg=5,lm=50,grain=2)
    urto(x-1.28,x+1.28,4.62,4.86,z-.05,z+1)
    for a,b,m,s,rt,in_ in ((-.42,.62,'raso',(.62,.16,.42),6,-32),(.40,.64,'raso',(.62,.16,.42),-8,-32),(-.05,.44,'velluto_o',(.40,.13,.40),12,-36)): o=cushion('guanciale',s,m,2.6,int(a*100+60),res=.032,lm=0); move(o,(0,0,0),(in_,0,rt)); move(o,(x+a,y+b,z+.52+s[2]*.44))
    cuore(x+.05,y+.10,z+.60,.44,'velluto_r',200,incl=8,lm=0)
    # comodini, lampada di lava, telefono
    for sx in (-1,1): lathe('comodino',[(0,0),(.20,0),(.21,.02),(.06,.06),(.045,.12),(.045,.42),(.10,.46),(.235,.465),(.24,.475),(.24,.49),(0,.49)],'oro' if 0 else 'smalto_b',36,(x+sx*1.62,4.48,z),lm=50)
    lx,ly,lz=x-1.62,4.50,z+.49; lathe('lava',[(0,0),(.062,0),(.040,.10),(.043,.105),(0,.105)],'oro',24,(lx,ly,lz),lm=0,col=0); lathe('lava',[(.034,.105),(.058,.20),(.050,.32),(.030,.40)],'glass',24,(lx,ly,lz),lm=0,col=0); lathe('lava',[(0,.40),(.032,.40),(.022,.46),(0,.47)],'oro',24,(lx,ly,lz),lm=0,col=0)
    for a,b,c,s in ((0,0,.145,.040),(.012,.004,.205,.026),(-.010,.0,.262,.031),(.006,-.004,.325,.018)): lathe('lava',[(0,-s*1.15),(s*.75,-s*.6),(s,0),(s*.7,s*.7),(0,s*1.1)],'lava',16,(lx+a,ly+b,lz+c),lm=0,col=0,lamp=1)
    lampada(lx,ly,lz+.24,.05,[5.2,1.3,.3]); gx=x+1.62; lathe('lampada',[(0,0),(.07,0),(.07,.012),(.012,.03),(.012,.20),(0,.20)],'oro',24,(gx,4.52,lz),lm=0,col=0); lathe('lampada',[(0,.19),(.06,.20),(.105,.25),(.12,.31),(.105,.37),(.06,.42),(0,.43)],'globo',28,(gx,4.52,lz),lm=0,col=0,lamp=1); lampada(gx,4.52,lz+.31,.12,[9.5,6.6,3.9]); [calice(gx+.10,4.36,lz,vino='raso'),calice(gx-.12,4.34,lz)]
    # specchio tondo sul soffitto, con le lampadine attorno
    lathe('specchio',[(0,0),(1.02,0),(1.02,.02),(0,.02)],'specchio_m',72,(x,y-.05,HT-.045),lm=0,col=0); lathe('specchio',[(1.02,-.012),(1.09,-.012),(1.10,.045),(1.02,.045)],'oro',72,(x,y-.05,HT-.045),lm=0,col=0)
    for i in range(18): a=6.2832*i/18; lathe('lampadina',[(0,-.026),(.018,-.018),(.024,0),(.0,.02)],'globo',12,(x+1.055*math.cos(a),y-.05+1.055*math.sin(a),HT-.062),lm=0,col=0,lamp=1)
    [lampada(x+1.0*math.cos(a),y-.05+1.0*math.sin(a),HT-.10,.05,[3.0,2.1,1.25]) for a in (0,1.05,2.1,3.14,4.19,5.24)]
    tappeto((6.62,9.42,.52,1.86),2,z=Z2,alto=.013)
    secchiello(6.62,2.28,z); calice(6.42,2.42,z); model('Ottoman_01',(10.55,3.35,z),(0,0,20),.92); model('ClassicNightstand_01',(12.18,2.0,z),(0,0,-90)); model('brass_vase_01',(12.18,2.05,z+.70),col=0)
    for a,b,s in ((U1[0]-.30,U1[0]+.42,1),(U1[1]-.42,U1[1]+.30,2),(U2[0]-.22,U2[0]+.30,3),(U2[1]-.30,U2[1]+.22,4)): curtain(a,b,.11,z+.02,HT-.16,'tenda_v',7,.045,s)
    for a,b in ((U1[0]-.36,U1[1]+.36),(U2[0]-.28,U2[1]+.28)): tube('bastone',[(a,.11,HT-.15),(b,.11,HT-.15)],.014,'oro',12,lm=0,col=0)
    # specchio da terra con i messaggi col rossetto
    quadro(0,X1,-1,3.35,z+.98,1.0,8,'manifesti',cornice='oro',sp=.05,bordo=.05); quadro(1,4.84,-1,6.32,z+1.55,.58,6,'manifesti'); quadro(1,4.84,-1,9.75,z+1.50,.66,7,'manifesti'); quadro(1,4.84,-1,10.72,z+1.50,.66,0,'manifesti'); quadro(1,0,1,4.55,z+1.35,.56,11,'manifesti',cornice='smalto_b')
def tenda_sotto():
    for a,b,s in ((S1[0]-.42,S1[0]+.34,5),(S1[1]-.34,S1[1]+.42,6)): curtain(a,b,.11,.012,HS-.10,'tenda_v',7,.045,s)
    tube('bastone',[(S1[0]-.48,.11,HS-.09),(S1[1]+.48,.11,HS-.09)],.014,'oro',12,lm=0,col=0)
def arte():
    # lungo la scala, sempre piu in alto
    for x,n,w in ((4.55,2,.80),(6.35,1,.80),(8.15,4,.80)): quadro(1,Y1,-1,x,zr(x)+1.18,w,n,'manifesti')
    quadro(0,0,1,7.62,1.40,1.05,3,'manifesti',cornice='oro',bordo=.035); quadro(0,0,1,6.10,1.35,.80,5,'manifesti'); quadro(1,0,1,1.05,1.30,.62,9,'manifesti',cornice='noce'); quadro(1,0,1,2.35,1.32,.80,10,'manifesti'); quadro(1,YS,-1,10.10,1.42,.62,5,'manifesti'); quadro(1,YS,-1,11.98,1.42,.62,6,'manifesti')
    quadro(1,4.96,1,8.6,Z2+1.42,.78,10,'manifesti'); quadro(1,4.96,1,7.2,Z2+1.42,.78,2,'manifesti'); quadro(1,4.96,1,10.2,Z2+1.42,.78,4,'manifesti')
    neon(0,X1,-1,['ciao','bella'],8.52,Z2+1.62,.235,'neon_r',(1.0,.14,.42),1.35)
    # palla a specchi nel vuoto della scala, con la sua catena
    x,y,zz,R_=PALLA; bm=bmesh.new(); n,m=30,17; L=[]
    for j in range(m+1): p=math.pi*j/m; L.append([bm.verts.new((R_*math.sin(p)*math.cos(6.2832*i/n),R_*math.sin(p)*math.sin(6.2832*i/n),R_*math.cos(p))) for i in range(n)])
    for a,b in zip(L,L[1:]):
        for i in range(n): bm.faces.new((a[i],b[i],b[(i+1)%n],a[(i+1)%n]))
    bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); o=_finish_('palla',bm,'specchio_m',lm=0,col=0,tl=9); move(o,(x,y,zz)); tube('palla',[(x,y,zz+R_),(x,y,HT)],.004,'chrome',6,lm=0,col=0); cyl('palla',(x,y,zz+R_-.004),.03,.03,'chrome',seg=20,lm=0,col=0)
    model('Chandelier_03',(11.0,6.75,HT),(0,0,20),.62,col=0); [lampada(11.0+.18*math.cos(a),6.75+.18*math.sin(a),HT-.42,.05,[4.2,2.9,1.6]) for a in (0,2.1,4.2)]; model('modern_ceiling_lamp_01',(6.4,5.72,HT-.95*.8-.0),(0,0,0),.8,col=0); lampada(6.4,5.72,HT-.70,.10,[7.5,5.2,3.0])
    model('modern_ceiling_lamp_01',(9.86,1.9,HS-.76),(0,0,0),.8,col=0) if 0 else None
    for y in (2.1,3.1,4.1): cyl('sospensione',(9.86,y,HS-.42),.075,.16,'rame',seg=28,r2=.03,lm=0,col=0) ; tube('sospensione',[(9.86,y,HS-.27),(9.86,y,HS)],.003,'smalto_n',6,lm=0,col=0); bulbo(9.86,y,HS-.425,.030,(1.0,.70,.42),13,mat='globo')
    lampada(6.0,3.1,HS-.06,.10,[6,4.3,2.6]); lathe('plafoniera',[(0,-.05),(.16,-.045),(.20,-.02),(.21,.0)],'globo',32,(6.0,3.1,HS),lm=0,col=0,lamp=1)
    model('bronze_shark_statue',(12.12,8.55,Z2),(0,0,-130),.9); model('GreenChair_01',(6.55,5.42 if 0 else 0.0,-9),col=0) if 0 else None; model('antique_ceramic_vase_01',(.42,.40,0),scale=1.5); parte('potted_plant_02','potted_plant_02',(3.25,.42,0),scale=.9,tris=16000) if 0 else None
    model('potted_plant_02',(12.12,6.12,0),(0,0,30),.9,tris=14000); model('potted_plant_02',(3.98,.42,Z2),(0,0,120),.85,tris=14000)
    model('mid_century_lounge_chair',(4.05,5.98 if 0 else 1.0,0) if 0 else (12.0,5.3,Z2) if 0 else (2.55,1.15,0),(0,0,-150),.95) if 0 else None
def segni():
    for i in range(9): box('riga',(5.72,.42+i*.112,.0003),(5.84,.474+i*.112,.0006),'riga' if i%2 else 'smalto_n',bevel=0,col=0,tape=1)
    for x,y,a in ((2.2,.95,175),(.62,4.6,90),(6.4,5.45,0),(11.36,3.4,-90)): freccia(x,y,a,'riga',.34,.035)
PALLA=(2.35,6.55,3.75,.24)
def passi(): return [('guscio',guscio),('scala',scala),('soggiorno',soggiorno),('bar',bar),('camera',camera),('tende',tenda_sotto),('arte',arte),('segni',segni)]
def dettaglio(m): z=np.minimum(np.abs(m[:,2]-.1),np.abs(m[:,2]-2.9)); return np.where(z<.45,.085,np.where(z<1.1,.16,.32))
def stanza(c): return (c[:,2]>HS).astype(int)
INFO=dict(quote=[0,2.8],cose=1,palla=[*PALLA[:3],1.0,SX,YS,2.7,4.9])
FOTO_COSE={}; RUVIDE={}
def cose():
    nuovi(vetro_v=C((.012,.050,.020),.06),oro=C((.86,.60,.24),.24,.9),etic=C((1,1,1),.38,modo=3),vernice_s=C((1,1,1),.12,modo=3),suola=C((.40,.012,.012),.45),interno=C((.55,.40,.26),.7),calice_v=C((.90,.95,.95),.04,modo=4),rosso_l=C((.52,.010,.030),.30),nero_l=C((.012,.012,.013),.18),fiche=C((1,1,1),.45,modo=3),fiche_b=C((.80,.78,.72),.45),sughero=T_((.42,.27,.14),'curly_teddy_natural',.2)); out={}
    def scarpa():
        st=[(0,.100,.018,.058),(.03,.0985,.042,.060),(.10,.096,.054,.054),(.20,.088,.055,.044),(.32,.066,.052,.036),(.44,.036,.056,.028),(.54,.016,.066,.023),(.62,.0075,.073,.021)]; ch=[(.66,.005,.076,.040),(.74,.0035,.077,.037),(.84,.003,.068,.030),(.92,.003,.050,.022),(.97,.003,.030,.014),(1.0,.0035,.006,.006)]; yy=lambda t:-.112+.232*t; o=[]
        def anello(t,zs,w,h,g=0,chiuso=False,k=14): L=[]; n=k*2 if chiuso else k; [L.append(((w/2-g)*math.copysign(abs(math.cos(b))**.7,math.cos(b)),yy(t),zs+g+(h-g)*(1+math.sin(b)))) if not chiuso else L.append(((w/2-g)*math.copysign(abs(math.cos(b))**.75,math.cos(b)),yy(t),zs+(h/2)*(1+math.copysign(abs(math.sin(b))**(.55 if math.sin(b)<0 else .95),math.sin(b))))) for b in ([math.pi+math.pi*i/k for i in range(k+1)] if not chiuso else [2*math.pi*i/n for i in range(n)])]; return L
        for g,fl in ((0,False),(.0022,True)): # tomaia aperta: fuori e dentro
            bm=bmesh.new(); R=[[bm.verts.new(p) for p in anello(*s,g)] for s in st]
            for A,B in zip(R,R[1:]):
                for i in range(len(A)-1): bm.faces.new((A[i],A[i+1],B[i+1],B[i]))
            bm.faces.new(R[0]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); q=_finish_('scarpa',bm,'interno' if fl else 'vernice_s',smooth=True); n0=sum((p.normal.x*p.center.x+p.normal.z*(p.center.z-.09)) for p in q.data.polygons); q.data.flip_normals() if (n0<0)!=fl else None; o.append(q)
        bm=bmesh.new(); R=[[bm.verts.new(p) for p in anello(*s,0,True)] for s in ch]
        for A,B in zip(R,R[1:]):
            for i in range(len(A)): bm.faces.new((A[i],A[(i+1)%len(A)],B[(i+1)%len(A)],B[i]))
        bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); o.append(_finish_('scarpa',bm,'vernice_s',smooth=True))
        o.append(tube('tacco',spline([(0,-.088,.092),(0,-.097,.070),(0,-.101,.040),(0,-.102,.0)],5),lambda t:.021*(1-t)**1.6+.0048,'vernice_s',12)); return o
    o=scarpa(); group(o,(0,0,-.078)); out['scarpa']=o
    h=.155; r=.044; out['bottiglia']=[lathe('b',[(0,-h+.012),(r*.75,-h),(r,-h+.008),(r,h*.02),(r*.88,h*.26),(r*.45,h*.56),(r*.35,h*.80),(0,h*.80)],'vetro_v',28),lathe('b',[(r*.40,h*.60),(r*.42,h*.80),(r*.46,h*.84),(r*.44,h*.99),(0,h)],'oro',22),lathe('b',[(r*1.006,-h*.70),(r*1.006,-h*.12)],'etic',28)]
    h=.105; out['calice']=[lathe('c',[(0,-h+.004),(.031,-h),(.032,-h+.003),(.006,-h+.009),(.0035,-h+.022),(.0035,-h*.12),(.011,-h*.04),(.024,h*.26),(.026,h*.62),(.022,h),(.0205,h),(.0245,h*.60),(.0225,h*.28),(.009,-.0),(0,-.002)],'calice_v',22)]
    out['rossetto']=[lathe('r',[(0,-.040),(.0095,-.040),(.0095,-.008),(.0085,-.006),(0,-.006)],'nero_l',20),lathe('r',[(.0080,-.008),(.0080,.010),(.0072,.011),(0,.011)],'oro',20),lathe('r',[(.0064,.010),(.0064,.030),(.0050,.037),(.0022,.040),(0,.040)],'rosso_l',18)]
    q=[cyl('f',(0,0,-.0105+i*.0035),.0195,.0033,'fiche',seg=26,bevel=.0004) for i in range(6)]+[box('f',(-.0040+.0,-.0198,-.0104+i*.0035),(.0040,.0198,-.0074+i*.0035),'fiche_b',bevel=0) for i in range(6)]+[box('f',(-.0198,-.0040,-.0104+i*.0035),(.0198,.0040,-.0074+i*.0035),'fiche_b',bevel=0) for i in range(6)]; out['fiches']=q
    out['tappo']=[lathe('t',[(0,-.017),(.0085,-.017),(.0095,-.002),(.0115,.002),(.0140,.008),(.0120,.015),(0,.017)],'sughero',16)]; return out
