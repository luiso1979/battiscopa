"""villa stregata la notte di Halloween: ingresso, salone coi mobili sotto i lenzuoli, biblioteca, cucina, e giu in cantina. Solo candele: all'ultimo giro si spengono"""
from stanze import *; from stanze import _finish_
from furn import book, bookstack, cushion
DIM=(0,0,15,11.5); ZC=-1.90; BANDE=[ZC,-.95,0]; LMK=.80; SOLAIO=-.20; HK=2.95; SF=-.22 # sotto del solaio
AX0,AX1,BX0,BX1,CX0,CX1,KX0,SX1,Y0,Y1,N0,N1=.3,4.5,4.65,10.4,10.55,14.7,8.35,8.2,.3,6.1,6.25,11.2
LUNA=(-.32,-.88,.288); SOLE=dict(dir=LUNA,col=(.115,.142,.200),hdri='kloppenheim_02_puresky_2k.hdr',k=.055,foto=.9,gira=-.1545,tinta=(.90,.98,1.12),max=2.0,vista=2.2,sat=.9,cielo='cielo_villa.jpg',fuori=[-.1,-.1,15.1,11.6],raggi=[.3,.3,14.7,11.2],mappa=[8192,3584])
SALTA=('floor','w_','ceil','tetto','battiscopa','spalletta','davanzale','tappeto','tenda','ragnatela','lenzuolo','manifesto','cornice','riga','freccia','trave','candela','goccia','catena','rampa_s','naso')
OPACHI=('parati_v','parati_r','boiserie','intonaco','roccia','soffitto_i','laterizio','buio'); DENTRO=[(.2,14.8,.2,11.3,-2.2,3.0)]
QUOTE=[(-.05,15.05,-.05,11.55,-.05,.85),(.1,10.65,.1,11.45,-1.97,-.98),(2.2,8.6,6.6,11.45,-1.0,.0)]
TEXTILE=dict(floor_scacchi=1024,assi_v=1024,floor_lastre=1024,floor_cripta=2048,parati_v=1024,parati_r=1024,boiserie=1024,intonaco=1024,roccia=1024,ritratti=2048,lenzuolo=512,soffitto_i=512)
nuovi(floor_scacchi=T_((.150,.128,.100),'checkered_pavement_tiles',2.1,rough=.75,nor=1.0,special=5,specchio=0,segni=0),assi_v=T_((.120,.074,.040),'acg:Wood066',1.05,rough=.80,nor=1.2,special=5,specchio=0,segni=0,grain='u'),floor_lastre=T_((.215,.195,.165),'stone_tile_wall',1.9,rough=.85,nor=1.0,special=5,specchio=0,segni=0),floor_cripta=T_((.135,.118,.098),'monastery_stone_floor',1.75,rough=.62,nor=1.6,special=5,specchio=0,segni=0),pozza=C((.018,.017,.015),.05,special=5,specchio=1,segni=3),
 parati_v=T('parati_verde',2.2,nor=1.0),parati_r=T('parati_rosso',2.2,nor=1.0),boiserie=T_((.080,.036,.020),'dark_paneled_wood',2.0,rough=.85,nor=1.3),intonaco=T_((.36,.325,.265),'worn_plaster_wall',2.4,nor=1.1),roccia=T_((.150,.136,.118),'rock_wall_08',1.7,nor=1.7),soffitto_i=T_((.25,.228,.192),'worn_plaster_wall',3.6,nor=.7),books=dict(tex='books',size=1,tint=(.40,.315,.215),rough=1,nor=1,metal=0,grain='v'),pages=C((.42,.34,.22),.9),laterizio=T_((.20,.17,.14),'castle_wall_slates',2.0),buio=C((.010,.009,.008),.95),
 legno_n=T_((.062,.030,.016),'dark_wood',.8,rough=.75,grain='u'),legno_v=T_((.155,.105,.066),'old_planks_02',.9,nor=.9),trave_v=T_((.115,.076,.048),'rough_wood',.95,grain='v'),lenzuolo=T_((.60,.575,.52),'rough_linen',.45,rough=1,nor=1.0,velluto=.25),tenda_s=T_((.115,.022,.026),'velour_velvet',.5,trans=.12,velluto=.5),tela=C((.60,.60,.57),.55),ritratti=T('ritratti',1,rough=1),libri_v=T('books',1) if 0 else C((.1,.1,.1),.5),
 ottone_v=C((.42,.285,.105),.36,1),ferro_r=C((.055,.047,.040),.55),cera=C((.74,.67,.50),.38),cera_n=C((.030,.026,.026),.35),cera_r=C((.30,.020,.018),.35),zucca_v=C((.40,.125,.018),.42),picciolo=C((.16,.145,.06),.8),faccia=C((1,1,1),.6,emit=(-7.5,-2.7,-.48)),brace=C((1,1,1),.6,emit=(-2.6,-.62,-.10)),osso=C((.60,.54,.42),.5),cristallo=C((.55,.58,.60),.05),pergamena=C((.50,.40,.24),.8),marmo_n=C((.045,.042,.042),.18),carta_v=C((.52,.45,.32),.85),vetro_v=C((.016,.045,.020),.07),vetro_m=C((.045,.018,.008),.07),brodo=C((.045,.115,.022),.08),terra_n=C((.022,.020,.017),.95),gesso=C((.72,.70,.66),.8))
TAPPETI={1:[.0072,.0085,.0030,'tappeto_villa_corsia.jpg'],2:[.0082,.0095,.0030,'tappeto_villa_salone.jpg'],3:[.0072,.0090,.0030,'tappeto_villa_tondo.jpg',True]}; EMETTE={}; LAMPADA_MAX=7.5
SONDE=[[[AX0,Y0,0],[AX1,Y1,HK],[2.2,3.4,.9],[.1,.1,-.2],[4.57,6.17,4]],[[BX0,Y0,0],[BX1,Y1,HK],[7.6,3.3,.9],[4.57,.1,-.2],[10.47,6.17,4]],[[CX0,Y0,0],[CX1,Y1,HK],[13.4,2.2,.9],[10.47,.1,-.2],[15,6.17,4]],[[KX0,N0,0],[CX1,N1,HK],[13.2,8.2,.9],[8.27,6.17,-.2],[15,11.4,4]],[[AX0,N0,ZC],[SX1,N1,HK],[5.2,9.0,.2],[.1,6.17,-.6],[8.27,11.4,4]],[[AX0,Y0,ZC],[BX1,N1,SF],[5.6,4.4,-1.2],[-9,-9,-9],[19,19,-.2]]]
DP=(1.05,2.45,0,2.20); AB=(1.20,2.70,0,2.25); BC=(.95,2.40,0,2.25); CK=(12.70,14.00,0,2.25); LG=(10.86,12.14,0,2.02); KS=(9.72,11.02,0,2.15) # pianerottolo-ingresso, ingresso-salone, salone-biblioteca, biblioteca-cucina, libreria girevole, cucina-scala
W1=(5.55,6.85,.42,2.50); W2=(8.25,9.55,.42,2.50); W3=(12.0,13.3,.55,2.50); W4=(8.35,9.35,1.0,2.35); W5=(6.75,7.65,1.0,2.35); PM=(1.25,3.25,0,2.75)
# ---------------------------------------------------------------- le due rampe
R1=dict(y=10.38,l=1.24,P=[(8.12,0),(7.82,-.052),(7.46,-.175),(3.24,-1.735),(2.90,-1.858),(2.58,ZC)]); R2=dict(y=7.55,l=1.20,P=[(8.12,ZC),(7.80,-1.858),(7.46,-1.735),(3.34,-.165),(3.00,-.045),(2.70,0)])
def quota_r(R_,x):
    P=sorted(R_['P'])
    return float(np.interp(x,[p[0] for p in P],[p[1] for p in P]))
def rampe():
    for R_,mat,k,nome in ((R1,'legno_v','assito','rampa'),(R2,'floor_cripta','pietra','floor_r')):
        y,l=R_['y'],R_['l']; P=sorted(R_['P'])
        if nome=='rampa': passerella([(x,y,z) for x,z in P],l,6,mat,k,.028,4,sponde='trave_v',hs=.045)
        else:
            for (xa,za),(xb,zb) in zip(P,P[1:]): rampa('rampa_s',(xb,y,zb),(xa,y,za),l,mat,None,sp=.02,invito=.0,lm=80); sup(k,(za+zb)/2,cx=(xa+xb)/2,cy=y,a=0,hx=(xb-xa)/2+.012,hy=l/2,s=(zb-za)/(xb-xa))
            for i in range(26): x=2.95+i*.196; z=quota_r(R_,x); box('naso',(x,y-l/2+.02,z-.02),(x+.030,y+l/2-.02,z+.0045),mat,bevel=.003,seg=1,lm=0,col=0,tl=4) # cordoli antiscivolo
        # massa di pietra sotto la rampa, e urti a gradini che restano sotto il piano
        n=16; x0,x1=P[0][0],P[-1][0]
        for s in (-1,1):
            Y=y+s*(l/2+.045); T=[(x,Y,quota_r(R_,x)-.03) for x,_ in P]; B=[(x,Y,ZC-.02) for x,_ in P]; [quad('w_fianco',[B[i],B[i+1],T[i+1],T[i]],'roccia',flip=s>0,lm=26,col=0) for i in range(len(P)-1)]
        for i in range(n): a,b=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n; h=min(quota_r(R_,a),quota_r(R_,b))-.05; h>ZC+.02 and urto(a,b,y-l/2-.04,y+l/2+.04,ZC-.05,h)
        # bordo basso di pietra: tiene in pista
        for s in (-1,1):
            for (xa,za),(xb,zb) in zip(P,P[1:]):
                L=math.hypot(xb-xa,zb-za); o=box('cordolo',(-L/2-.01,-.045,-.06),(L/2+.01,.045,.085),'floor_cripta',bevel=.006,seg=1,lm=0,col=0,grain=0,tl=1.6); move(o,(0,0,0),(0,-math.degrees(math.atan2(zb-za,xb-xa)),0)); move(o,((xa+xb)/2,y+s*(l/2+.05),(za+zb)/2))
            for i in range(n*2): a,b=x0+(x1-x0)*i/n/2,x0+(x1-x0)*(i+1)/n/2; zc=(quota_r(R_,a)+quota_r(R_,b))/2; urto(a,b,y+s*(l/2+.05)-.045,y+s*(l/2+.05)+.045,zc-.10,zc+.085)
def guscio():
    # pavimenti
    pavimento((AX0,AX1,Y0,Y1),'floor_scacchi','piastrelle',lm=74); assi_sconnesse((BX0,BX1,Y0,Y1),'assi_v','assito',seme=5,lm=66); assi_sconnesse((CX0,CX1,Y0,Y1),'assi_v','legno',seme=8,scarto=.0010,alzate=.0,larg=.16,lm=66); pavimento((KX0,CX1,N0,N1),'floor_lastre','pietra',lm=66); pavimento((AX0,2.71,N0,8.42),'floor_lastre','pietra',lm=60,nome='floor_s'); pavimento((AX0,BX1,Y0,N1),'floor_cripta','pietra',z=ZC,lm=74)
    for q in ((AX1,BX0,AB[0]-.02,AB[1]+.02),(BX1,CX0,BC[0]-.02,BC[1]+.02),(CK[0]-.02,CK[1]+.02,Y1,N0),(LG[0]-.02,LG[1]+.02,Y1,N0),(DP[0]-.02,DP[1]+.02,Y1,N0),(8.09,KX0,KS[0]-.02,KS[1]+.02)): pavimento(q,'floor_lastre','pietra',lm=50,nome='floor_s')
    k=dict(lm=44,matb='legno_n',hb=.15,sp=.10)
    muro('a_s',1,Y0,(AX0,AX1),HK,'parati_v',1,[],**k); muro('a_o',0,AX0,(Y0,Y1),HK,'parati_v',1,[],**k); muro('a_e',0,AX1,(Y0,Y1),HK,'parati_v',-1,[AB],**k); muro('a_n',1,Y1,(AX0,AX1),HK,'parati_v',-1,[DP],**k)
    muro('b_s',1,Y0,(BX0,BX1),HK,'parati_r',1,[W1,W2],**k); muro('b_o',0,BX0,(Y0,Y1),HK,'parati_r',1,[AB],**k); muro('b_e',0,BX1,(Y0,Y1),HK,'parati_r',-1,[BC],**k); muro('b_n',1,Y1,(BX0,BX1),HK,'parati_r',-1,[],**k)
    muro('c_s',1,Y0,(CX0,CX1),HK,'boiserie',1,[W3],**k); muro('c_o',0,CX0,(Y0,Y1),HK,'boiserie',1,[BC],**k); muro('c_e',0,CX1,(Y0,Y1),HK,'boiserie',-1,[],**k); muro('c_n',1,Y1,(CX0,CX1),HK,'boiserie',-1,[CK,LG],**k)
    k=dict(lm=42,batt=False,sp=.10); muro('d_s',1,N0,(KX0,CX1),HK,'intonaco',1,[CK,LG],**k); muro('d_o',0,KX0,(N0,N1),HK,'intonaco',1,[KS],**k); muro('d_e',0,CX1,(N0,N1),HK,'intonaco',-1,[W5,W4],**k); muro('d_n',1,N1,(KX0,CX1),HK,'intonaco',-1,[],**k)
    # vano delle rampe: di sopra intonaco e roccia, di sotto si apre sulla cantina
    k=dict(lm=34,batt=False,sp=.10); muro('s_s',1,N0,(AX0,SX1),HK-SF,'intonaco',1,[DP],z0=SF,urti=False,**k); muro('s_e',0,SX1,(N0,N1),HK-SF,'intonaco',-1,[KS],z0=SF,urti=False,**k); muro('s_n',1,N1,(AX0,SX1),HK-ZC,'roccia',-1,[],z0=ZC,urti=False,**k); muro('s_o',0,AX0,(N0,N1),HK-ZC,'roccia',1,[],z0=ZC,urti=False,**k)
    # cantina
    muro('q_o',0,AX0,(Y0,N0),SF-ZC,'roccia',1,[],z0=ZC,urti=False,**k); muro('q_s',1,Y0,(AX0,BX1),SF-ZC,'roccia',1,[],z0=ZC,urti=False,**k); muro('q_e',0,BX1,(Y0,8.6),SF-ZC,'roccia',-1,[],z0=ZC,urti=False,**k); muro('q_n',1,8.6,(KX0,BX1),SF-ZC,'roccia',-1,[],z0=ZC,urti=False,**k); muro('q_k',0,KX0,(8.6,N1),SF-ZC,'roccia',-1,[],z0=ZC,urti=False,**k)
    for x0,x1,y0,y1 in ((.0,AX0,.0,11.5),(.0,BX1+.1,.0,Y0),(BX1,BX1+.2,.0,8.8),(KX0,BX1+.2,8.6,8.8),(KX0,KX0+.2,8.6,11.5),(.0,8.6,N1,11.45)): urto(x0,x1,y0,y1,ZC-.05,-.99)
    for x0,x1,y0,y1 in ((AX1,BX0,Y0,AB[0]),(AX1,BX0,AB[1],Y1),(BX1,CX0,Y0,BC[0]),(BX1,CX0,BC[1],Y1),(AX0,DP[0],Y1,N0),(DP[1],LG[0],Y1,N0),(LG[1],CK[0],Y1,N0),(CK[1],CX1,Y1,N0),(SX1,KX0,N0,KS[0]),(SX1,KX0,KS[1],N1),(.0,AX0,N0,N1),(AX0,SX1,N1,N1+.2)): urto(x0,x1,y0,y1,-.05,.95)
    # solai: sotto si vedono travi e tavole
    plane_grid('ceil',2,SF,(AX0,BX1),(Y0,N0),[],'legno_v',flip=True,lm=20,col=0); plane_grid('ceil',2,SF,(KX0,BX1),(N0,8.6),[],'legno_v',flip=True,lm=20,col=0); plane_grid('ceil',2,-.16,(AX0,2.71),(N0,8.42),[],'legno_v',flip=True,lm=20,col=0); [trave((AX0,y,SF-.07),(BX1,y,SF-.07),.13,.15,'trave_v',sm=0) for y in (.95,1.95,2.95,3.95,4.95,5.85)]; [trave((x,Y0,SF-.20),(x,N0,SF-.20),.17,.18,'trave_v',sm=0) for x in (3.3,7.35)]; [trave((x,N0,-.21),(x,8.40,-.21),.10,.10,'trave_v',sm=0) for x in (.8,1.6,2.4)]; quad('fascia',[(2.71,N0,-.16),(2.71,8.42,-.16),(2.71,8.42,0),(2.71,N0,0)],'trave_v',lm=0,col=0); quad('fascia',[(AX0,8.42,-.16),(2.71,8.42,-.16),(2.71,8.42,0),(AX0,8.42,0)],'trave_v',flip=True,lm=0,col=0)
    for r_ in ((AX0,AX1,Y0,Y1),(BX0,BX1,Y0,Y1),(CX0,CX1,Y0,Y1),(KX0,CX1,N0,N1),(AX0,SX1,N0,N1)): soffitto(r_,HK,'soffitto_i',lm=16)
    involucro(AX0,Y0,CX1,N1,HK,dict(s=[W1,W2,W3],e=[W5,W4]))
    # pilastri di pietra della cantina
    for x,y,b in ((3.3,6.17,.21),(7.35,6.17,.21),(3.3,2.75,.19),(7.35,2.45,.19),(8.28,8.7,.16)): box('pilastro',(x-b,y-b,ZC),(x+b,y+b,SF-.02 if y<6.3 else SF),'roccia',bevel=.02,lm=36,grain=2); box('pilastro',(x-b-.05,y-b-.05,ZC),(x+b+.05,y+b+.05,ZC+.14),'floor_cripta',bevel=.02,lm=36)
    # porte e finestre
    for asse,p,q_,a in ((0,AX1,BX0,AB),(0,BX1,CX0,BC),(1,Y1,N0,CK),(1,Y1,N0,DP),(0,SX1,KX0,KS),(1,Y1,N0,LG)): stipite(asse,p,q_,a[0],a[1],a[3],'legno_n',t=.045 if a is not LG else .012)
    for asse,p,v,q,mu in ((1,Y0,1,W1,'parati_r'),(1,Y0,1,W2,'parati_r'),(1,Y0,1,W3,'boiserie'),(0,CX1,-1,W4,'intonaco'),(0,CX1,-1,W5,'intonaco')):
        finestra(asse,p,*q,v,.33,'legno_n',mur=mu,davanzale='legno_n',traverse=3 if q[2]<.9 else 2); mostra(asse,p,v,q[0],q[1],q[3]-q[2],'legno_n',.10,.022,z0=q[2])
    r=random.Random(2)
    for q in (W1,W2): # tende pesanti, a brandelli
        t=Y0+.16; tube('tenda',[(q[0]-.30,t,q[3]+.16),(q[1]+.30,t,q[3]+.16)],.014,'ottone_v',10,lm=0,col=0); [telo([(a,t,q[3]+.14),(b,t,q[3]+.14),(b2,t,z),(a2,t,z2)],'tenda_s',.045,30,26,int(a*9),'tenda') for a,b,a2,b2,z,z2 in ((q[0]-.28,q[0]+.26,q[0]-.26,q[0]+.10,.12,.05),(q[1]-.20,q[1]+.28,q[1]-.04,q[1]+.27,.30,.10))]
def ingresso():
    tappeto((1.50,2.62,2.55,5.65),1,alto=.013); model('large_castle_door',(2.25,.33,0),(0,0,180),(.98,1,.93),tris=9000,tl=2.5); urto(PM[0],PM[1],.0,.47,-.05,.95)
    # scalone che sale nel buio
    x0,x1,y0=3.30,AX1,3.35; n=12; a,p=.172,.235; gradini(1,x0,x1,y0,1,n-1,a,p,0,'legno_n','legno',naso=.018,sp=.03,matalz='legno_v'); quad('w_fianco',[(x0,y0,0),(x0,y0+p*(n-1),0),(x0,y0+p*(n-1),a*(n-1)),(x0,y0,.0)],'boiserie',flip=True,lm=40,col=0) if 0 else None
    bm=bmesh.new(); V=[bm.verts.new(q) for q in [(x0,y0,0)]+[q for i in range(n-1) for q in ((x0,y0+p*i,a*(i+1)),(x0,y0+p*(i+1),a*(i+1)))]+[(x0,y0+p*(n-1),0)]]; f=bm.faces.new(V); f.normal_update(); f.normal.x>0 and f.normal_flip(); bmesh.ops.triangulate(bm,faces=bm.faces[:]); _finish_('w_fianco',bm,'boiserie',lm=40,col=0)
    for i in range(n-1): urto(x0-.02,x1,y0+p*i,y0+p*(i+1),-.05,min(.95,a*(i+1)-.01))
    box('montante',(x0-.045,y0-.02,0),(x0+.055,y0+.08,1.12),'legno_n',bevel=.008,lm=0); sfera('montante',(x0+.005,y0+.03,1.19),.062,'legno_n',18,12); trave((x0+.005,y0+.06,.98),(x0+.005,y0+p*(n-1),.98+a*(n-1.3)),.060,.045,'legno_n',lm=0,col=0); [lathe('colonnina',[(0,0),(.018,0),(.018,.06),(.010,.10),(.017,.26),(.011,.50),(.016,.70),(.016,.80),(0,.80)],'legno_n',10,(x0+.005,y0+p*(i+.5),a*(i+1)),lm=0,col=0,tl=3) for i in range(n-1) if i not in (4,7)]
    model('vintage_grandfather_clock_01',(.56,1.05,0),(0,0,90),1.04,tl=2); model('ClassicConsole_01',(.60,3.55,0),(0,0,90),.92,tl=2); candelabro(.56,3.25,.875,.36,3,.11,20); model('ornate_mirror_01',(.325,3.55,1.62),(0,0,90),1.35,col=0); model('marble_bust_01',(.56,3.95,.875),(0,0,75),.8,tris=6000,col=0)
    for u,w,n_,l in ((2.45,1.75,0,.44),(4.72,1.80,2,.46),(5.55,1.55,3,.36)): quadro(0,AX0,1,u,w,l,n_,'ritratti',4,2,'ottone_v',640/512,.035,.045,lm=60)
    quadro(0,AX1,-1,.78,1.75,.34,5,'ritratti',4,2,'ottone_v',640/512,.035,.04,lm=60); model('kite_shield',(3.72,.36,1.85),(0,0,180),.8,col=0); model('antique_estoc',(3.72,.345,1.75),(0,42,180),.72,col=0); model('antique_estoc',(3.72,.345,1.75),(0,-42,180),.72,col=0)
    zucca_intagliata(1.02,.78,0,.170,62,.82,3); zucca_intagliata(3.62,.88,0,.140,118,.90,4); zucca_intagliata(3.28,.62,0,.095,100,.75,5); zucca_intagliata(3.90,3.62,a*2 if 0 else .172*2,.115,-120,.85,6); candelabro(4.18,3.05,0,1.28,4,.20,30,terra=True); urto_gir(4.18,3.05,0,.13,.13)
    model('Chandelier_02',(2.2,3.3,1.96),(0,0,20),1.05,tris=12000,col=0,tl=2); tube('catena',[(2.2,3.3,2.82),(2.2,3.3,HK)],.008,'ferro_r',6,lm=0,col=0); [candela(2.2+.27*math.cos(q),3.3+.27*math.sin(q),2.34,.06,.010,1.2) for q in [6.2832*i/6+.35 for i in range(6)]]
    ragnatela([(AX0,Y1,2.9),(1.25,Y1-.02,2.9),(AX0+.02,Y1-.05,1.95),(AX0+.02,5.15,2.88)],seme=1); ragnatela([(x0+.02,y0+.05,1.0),(x0+.02,y0+.62,1.42),(x0+.02,y0+.62,.55),(x0+.02,y0+.05,.12)],seme=2); ragnatela([(4.45,.33,2.9),(4.45,1.02,2.9),(4.48,.34,2.2),(3.75,.33,2.9)],seme=3)
def salone():
    tappeto((6.75,9.35,3.35,5.05),2,alto=.014)
    # il lampadario caduto in mezzo alla sala
    x,y=8.05,2.72; g=model('Chandelier_01',(0,0,0),(0,0,0),1.12,tris=17000,tl=2); group(g,(0,0,.45)); group(g,(0,0,0),(28,14,35)); group(g,(x,y,.40)); tube('catena',spline([(x-.12,y+.10,.80),(x-.35,y+.28,.30),(x-.62,y+.20,.03),(x-.95,y+.42,.02),(x-1.15,y+.20,.02)],8),.009,'ferro_r',6,lm=0); r=random.Random(3); urto_gir(x,y,.4,.36,.36,-.05,.7)
    for i in range(46): q=.25+.75*r.random()**1.4; b=r.uniform(0,6.28); s=r.uniform(.006,.013); o=lathe('goccia',[(0,-s*1.8),(s,-s*.3),(s*.75,s*.6),(0,s)],'cristallo',6,lm=0,col=0,tl=9); move(o,(0,0,0),(90,0,r.uniform(0,360))); move(o,(x+q*math.cos(b),y+q*math.sin(b),s+.004))
    # mobili sotto i lenzuoli: divano, due poltrone, pianoforte, una figura in piedi
    q=[(6.55,8.55,.50,1.32,0,.46),(6.55,8.55,.42,.66,0,.92),(6.50,6.72,.45,1.34,0,.68),(8.38,8.60,.45,1.34,0,.68)]; lenzuolo('lenzuolo',q,(7.55,1.02),(3.55,2.55),1.04,0,seme=1); [urto(a,b,c,d,-.05,min(.95,f+.03)) for a,b,c,d,_,f in q]
    q=[(5.05,6.62,4.55,5.95,.62,.98),(5.05,6.62,4.35,4.60,.55,.74),(5.12,5.24,4.62,4.74,0,.62),(6.42,6.54,4.62,4.74,0,.62),(5.78,5.92,5.72,5.86,0,.62)]; lenzuolo('lenzuolo',q,(5.83,5.12),(3.45,3.40),1.10,0,seme=2,passo=.045); [urto(a,b,c,d,-.05,.62) for a,b,c,d,e,f in q[2:]]; urto(5.0,6.66,4.32,5.98,.60,.95); box('sgabello',(5.42,3.72,.44),(6.22,4.06,.50),'legno_n',bevel=.01,lm=0) if 0 else None
    q=[(9.55,10.22,5.18,5.92,0,.44),(9.55,10.22,5.72,5.95,0,1.02),(9.50,9.64,5.18,5.90,0,.62),(10.13,10.27,5.18,5.90,0,.62)]; lenzuolo('lenzuolo',q,(9.89,5.50),(2.45,2.40),1.12,0,seme=3); [urto(a,b,c,d,-.05,min(.95,f+.02)) for a,b,c,d,_,f in q]
    q=[(9.10,9.30,.62,.80,0,1.02),(8.98,9.42,.58,.84,.98,1.34),(9.13,9.27,.64,.78,1.30,1.46)]; lenzuolo('lenzuolo',q,(9.20,.71),(2.85,2.85),1.80,45,seme=4,frames=90,passo=.045,rigonfio=((9.20,.71,1.56,.125),)); urto_gir(9.20,.71,0,.26,.24)
    # camino spento, specchiera, candele
    x,Y=7.95,Y1; box('focolare',(x-.86,Y-.42,0),(x-.56,Y,1.06),'marmo_n',bevel=.012,lm=0); box('focolare',(x+.56,Y-.42,0),(x+.86,Y,1.06),'marmo_n',bevel=.012,lm=0); box('focolare',(x-.86,Y-.42,.92),(x+.86,Y,1.10),'marmo_n',bevel=.012,lm=0); box('focolare',(x-.98,Y-.50,1.10),(x+.98,Y,1.155),'marmo_n',bevel=.012,lm=0); box('focolare',(x-.56,Y-.03,0),(x+.56,Y-.005,.92),'buio',bevel=0,lm=0,col=0); box('focolare',(x-.90,Y-.72,0),(x+.90,Y-.42,.045),'marmo_n',bevel=.008,lm=0); urto(x-.88,x+.88,Y-.46,Y,-.05,.95); mucchio(x,Y-.22,.32,.05,'terra_n',5)
    candelabro(x-.72,Y-.25,1.155,.34,3,.11,10); candelabro(x+.72,Y-.25,1.155,.34,3,.11,50); model('mantel_clock_01',(x,Y-.22,1.155),(0,0,0),1.35,tris=9000,col=0); [candela(x+a,Y-.26,1.155,h,.017,1.0,'cera') for a,h in ((-.38,.13),(.36,.09))]; f=box('specchiera',(x-.62,Y-.045,1.36),(x+.62,Y-.005,2.52),'ottone_v',bevel=.012,lm=0); box('specchiera',(x-.55,Y-.052,1.43),(x+.55,Y-.046,2.45),'specchio_s',bevel=0,lm=0,col=0)
    zucca_intagliata(x-.30,Y-.60,.045,.115,-105,.82,7); zucca_intagliata(x+.24,Y-.62,.045,.085,-70,.95,8)
    for u,w,n_,l in ((3.55,1.75,4,.52),(5.20,1.65,1,.40)): quadro(0,BX0,1,u,w,l,n_,'ritratti',4,2,'ottone_v',640/512,.035,.05,lm=60)
    for u,w,n_,l in ((3.30,1.80,7,.50),(4.35,1.70,6,.42)): quadro(0,BX1,-1,u,w,l,n_,'ritratti',4,2,'ottone_v',640/512,.035,.05,lm=60)
    candelabro(4.98,3.32,0,1.34,4,.20,10,terra=True); urto_gir(4.98,3.32,0,.13,.13); candelabro(10.05,3.95,0,1.34,4,.20,40,terra=True); urto_gir(10.05,3.95,0,.13,.13); [candela(a,b,0,h,.018,1.1,m,s=1.2) for a,b,h,m in ((5.05,.62,.10,'cera'),(5.20,.55,.06,'cera_r'),(5.13,.75,.14,'cera'),(6.98,2.55,.09,'cera_n'),(7.08,2.68,.05,'cera'))]
    ragnatela([(5.6,Y0+.34,2.5),(6.2,Y0+.34,2.5),(6.18,Y0+.34,1.98),(5.62,Y0+.34,1.95)],seme=5); ragnatela([(BX1-.02,Y1-.9,2.92),(BX1-.03,Y1-.02,2.92),(BX1-.03,Y1-.03,2.0),(9.5,Y1-.02,2.92)],seme=6); ragnatela([(7.09,5.68,.90),(7.40,5.68,.92),(7.40,5.68,.50),(7.11,5.68,.45)],seme=7,sp=.0006); ragnatela([(BX0+.02,2.76,2.25),(BX0+.02,3.35,2.92),(5.4,2.80,2.92)],seme=8)
def scaffale(x,y,rot,seme,pieno=.62):
    """libreria tarlata con quello che resta dei libri"""
    model('wooden_bookshelf_worn',(x,y,0),(0,0,rot),1.0,tris=5200,tl=4); r=random.Random(seme); O=[]
    for z in (.135,.52,.905,1.29,1.67):
        u=-.58
        while u<.54:
            if r.random()>pieno: u+=r.uniform(.05,.28); continue
            n=r.randint(3,9); inc=0
            for _ in range(n):
                t=r.uniform(.016,.042); h=r.uniform(.19,.285); w=r.uniform(.13,.18)
                if u+t>.58: break
                g=book(w,h,t,r.randrange(28))
                for o in g: move(o,(0,0,0),(90,0,0)); move(o,(0,0,h/2),(0,0,0)); move(o,(0,0,0),(0,0,90)); move(o,(u,-.02,z))
                O+=g; u+=t+.0008
            u+=r.uniform(.0,.05)
    for o in O: o['lm']=0.0; o['tl']=6.0
    group(O,(x,y,0),(0,0,rot))
def biblioteca():
    scaffale(14.38,1.18,-90,1); scaffale(14.38,2.58,-90,2,.55); scaffale(14.38,3.98,-90,3,.66); scaffale(14.38,5.38,-90,4,.45); scaffale(10.86,3.42,90,5,.6); scaffale(10.86,4.84,90,6,.5); model('wooden_bookshelf_worn',(11.32,.62,0),(0,0,180),(.62,1,1),tris=5200,tl=4)
    tappeto_tondo(12.55,3.50,1.12,3,alto=.013); x,y=12.52,3.45; model('vintage_wooden_drawer_01',(x,y,0),(0,0,90),(.98,.92,.72),tl=2); z=.785; candelabro(x+.12,y-.52,z,.40,4,.13,15); bookstack((x-.10,y+.50,z),[(4,.17,.24,.045),(11,.16,.22,.035),(20,.15,.21,.05)],20,2); bookstack((x+.22,y+.30,z),[(8,.18,.26,.05)],-14,3); model('magnifying_glass_01',(x-.18,y-.05,z+.012),(90,0,30),.9,tris=3000,col=0); [box('foglio',(x+a-.07,y+b-.1,z+.001+i*.0006),(x+a+.07,y+b+.1,z+.0014+i*.0006),'carta_v',bevel=0,lm=0,col=0) for i,(a,b) in enumerate(((0,0),(.03,.02),(-.05,.05),(-.02,-.06)))]; teschio(x-.22,y+.22,z,.085,-60); candela(x-.22,y+.22,z+.128,.045,.012,1.0,'cera_r')
    model('WoodenChair_01',(x+.0,4.92,0),(0,0,-150),.86,tris=8000,tl=2.5);
    # mappamondo
    x,y=13.02,.98; [tube('mappamondo',[(x+.17*math.cos(q),y+.17*math.sin(q),0),(x+.12*math.cos(q),y+.12*math.sin(q),.52)],.013,'legno_n',8,lm=0) for q in (.5,2.6,4.7)]; tube('mappamondo',[(x+.235*math.cos(q),y+.235*math.sin(q),.54) for q in [6.2832*i/28 for i in range(28)]],.013,'legno_n',8,closed=True,lm=0,col=0); sfera('mappamondo',(x,y,.56),.20,'pergamena',30,20,lm=0); tube('mappamondo',[(x+.212*math.cos(q),y,.56+.212*math.sin(q)) for q in [6.2832*i/30 for i in range(30)]],.006,'ottone_v',6,closed=True,lm=0,col=0); urto_gir(x,y,0,.19,.19)
    # libri a terra, pile, scaletta
    r=random.Random(9); [bookstack((a,b,0),[(r.randrange(28),r.uniform(.14,.18),r.uniform(.20,.26),r.uniform(.025,.055)) for _ in range(n)],r.uniform(0,360),int(a*9+b)) for a,b,n in ((11.02,2.60,5),(11.10,5.72,6),(14.02,.62,4),(12.42,5.85,7),(14.18,5.98 if 0 else 4.72,2))]; model('wooden_ladder_02',(13.90,.66 if 0 else 5.55,0),(0,0,160),1.0) if 0 else None
    candelabro(14.02,1.95 if 0 else 1.88,1.70 if 0 else 0,1.30,4,.19,0,terra=True) if 0 else None; candelabro(12.42,.52,0,1.36,4,.19,25,terra=True); urto_gir(12.42,.52,0,.13,.13); candelabro(12.38,5.55,0,1.34,4,.19,10,terra=True) if 0 else None; [candela(a,b,0,h,.018,1.1,m,s=1.2) for a,b,h,m in ((14.10,4.72,.09,'cera'),(14.02,4.80,.05,'cera_r'),(10.78,2.98 if 0 else 2.70,.12,'cera'),(12.36,5.52,.10,'cera'),(12.46,5.46,.06,'cera_n'))]; zucca_intagliata(11.30,.92,0,.12,60,.86,11)
    ragnatela([(CX0+.02,4.2 if 0 else 5.55,2.9),(CX0+.02,Y1-.02,2.9),(CX0+.03,Y1-.03,2.1),(11.3,Y1-.02,2.9)],seme=11); ragnatela([(CX1-.5,Y0+.02,2.9),(CX1-.02,Y0+.03,2.9),(CX1-.03,Y0+.6,2.9),(CX1-.03,Y0+.03,2.12)],seme=12); ragnatela([(13.55,Y0+.34,1.6),(13.55 if 0 else 13.28,Y0+.34,2.48),(12.7,Y0+.34,2.48)],seme=13); ragnatela([(x-.10,3.02,.52),(x-.5 if 0 else 12.55,2.98 if 0 else 3.02,.60),(12.50,3.05,.08)],seme=14,giri=8) if 0 else None
def teschio(x,y,z,r,rot=0):
    """un teschio di gesso, fatto di forme semplici"""
    o=[sfera('teschio',(0,0,r*.98),r*.78,'osso',24,16,1.0),sfera('teschio',(r*.12,0,r*.60),r*.52,'osso',20,12,.92),box('teschio',(r*.18,-r*.30,r*.02),(r*.66,r*.30,r*.36),'osso',bevel=r*.10,seg=3,lm=0,col=0)]; [o.append(sfera('teschio',(r*.60,s*r*.28,r*.92),r*.205,'buio',12,9)) for s in (-1,1)]; o.append(sfera('teschio',(r*.66,0,r*.62),r*.10,'buio',10,7,1.4)); [o.append(box('teschio',(r*.655,i*r*.105-r*.007,r*.12),(r*.668,i*r*.105+r*.007,r*.30),'buio',bevel=0,lm=0,col=0)) for i in range(-2,3)]
    group(o,(0,0,0),(0,0,rot)); return group(o,(x,y,z))
def cucina():
    # tavolo lungo: ci si passa sotto
    x0,x1,y0,y1=10.85,12.95,9.02,10.02; z=.80; box('tavola',(x0,y0,z-.05),(x1,y1,z),'legno_v',bevel=.008,lm=60,grain=0); [box('tavola',(x-.05,y-.05,0),(x+.05,y+.05,z-.05),'legno_v',bevel=.008,lm=40,grain=2) for x in (x0+.10,x1-.10) for y in (y0+.09,y1-.09)]; [box('tavola',(x0+.12,y-.012,z-.16),(x1-.12,y+.012,z-.05),'legno_v',bevel=.003,seg=1,lm=0,grain=0) for y in (y0+.09,y1-.09)]
    zucca_intagliata(11.35,9.40,z,.155,-100,.80,21); zucca_intagliata(12.55,9.62,z,.120,-60,.92,22); model('brass_goblets',(12.05,9.75,z),(0,0,40),.8,col=0); candela(11.92,9.30,z,.12,.016); candela(12.02,9.40,z,.07,.016,mat='cera_n'); model('metal_jug',(11.80,9.72,z),(0,0,20),.8,col=0); [box('coltello',(11.62,9.18,z+.001),(11.92,9.21,z+.004),'ottone_v' if 0 else 'ferro_r',bevel=0,lm=0,col=0)]; r=random.Random(4); [sfera('seme',(11.45+r.uniform(-.2,.35),9.25+r.uniform(-.1,.12),z+.003),.0065,'osso',7,5,.4,tl=9) for _ in range(22)]
    # focolare grande con il pentolone
    x,Y=11.9,N1; box('focolare',(x-1.02,Y-.62,0),(x-.72,Y,1.42),'roccia',bevel=.02,lm=40,grain=2); box('focolare',(x+.72,Y-.62,0),(x+1.02,Y,1.42),'roccia',bevel=.02,lm=40,grain=2); trave((x-1.16,Y-.42,1.53),(x+1.16,Y-.42,1.53),.42,.24,'trave_v',lm=40); box('focolare',(x-.94,Y-.50,1.64),(x+.94,Y,HK),'intonaco',bevel=.02,lm=36); box('focolare',(x-.72,Y-.02,0),(x+.72,Y-.005,1.42),'buio',bevel=0,lm=0,col=0); urto(x-1.04,x+1.04,Y-.64,Y,-.05,.95)
    lathe('pentolone',[(0,.12),(.16,.13),(.245,.24),(.265,.36),(.235,.46),(.245,.50),(.262,.51),(.262,.525),(.238,.52),(.222,.465),(.0,.455)],'ferro_r',30,(x,Y-.36,0),lm=0); lathe('brodo',[(0,.445),(.226,.445)],'brodo',26,(x,Y-.36,0),lm=0,col=0); [tube('pentolone',[(x+.19*math.cos(q),Y-.36+.19*math.sin(q),.20),(x+.23*math.cos(q),Y-.36+.23*math.sin(q),.0)],.014,'ferro_r',8,lm=0) for q in (.5,2.6,4.7)]; [move(box('brace',(-.022,-.017,-.013),(.022,.017,.013),'brace',bevel=.005,seg=1,lm=0,col=0,lamp=1),(x+r.uniform(-.24,.24),Y-.36+r.uniform(-.14,.14),.016+r.uniform(0,.02)),(r.uniform(-30,30),0,r.uniform(0,180))) for _ in range(26)]; [lampada(x+a,Y-.60,.09,.055,[17,4.6,.85],1) for a in (-.22,.22)]; [fiamma(x+a,Y-.38+b,.02,s,1) for a,b,s in ((-.12,.02,.42),(.13,.0,.46),(.0,-.08,.38))]
    # credenza, stufa, mensole con rame e barattoli
    model('vintage_cabinet_01',(14.32,10.42 if 0 else 8.62,0),(0,0,-90),(.80,.92,.95),tris=26000,tl=3) if 0 else model('GothicCabinet_01',(9.62,6.72,0),(0,0,180),(.92,.72,.95),tl=2.5); model('barrel_stove',(14.18,10.62,0),(0,0,-60),1.0,tl=2); tube('tubo',[(14.18,10.62,.84),(14.18,10.62,HK)],.062,'ferro_r',16,lm=0); candela(14.18,10.62,.86,.11,.016)
    for zz in (1.45,1.82): box('mensola',(12.12 if 0 else 8.36,7.35,zz),(8.58,9.45,zz+.028),'legno_v',bevel=.004,lm=0,col=0)
    for zz in (1.478,1.848):
        v=7.45
        while v<9.35:
            q=r.random()
            if q<.62: h=r.uniform(.11,.20); lathe('vasetto',[(0,0),(.040,0),(.043,.01),(.043,h*.76),(.032,h*.88),(.032,h),(0,h)],r.choice(('vetro_v','vetro_m','pergamena','vetro_v','cera_n')),14,(8.47,v,zz),lm=0,col=0,tl=3); v+=r.uniform(.10,.15)
            elif q<.78: teschio(8.47,v+.03,zz,.070,r.uniform(-20,20)); v+=.19
            else: v+=.12
    model('brass_pot_01',(8.47,8.9 if 0 else 9.32,1.848),(0,0,30),.75,col=0); [model(('brass_pot_02','brass_pot_01')[i%2],(13.45+.34*i if 0 else 14.55,8.35+.34*i,1.25),(0,-90,0),.62,col=0) for i in range(3)]; model('painted_wooden_chair_02',(13.55,10.42,0),(0,0,-160),.86,tl=2); g=model('painted_wooden_chair_02',(0,0,0),(0,0,0),.86,tl=2); group(g,(0,0,0),(-92,0,40)); group(g,(9.35,8.55,.30)); urto_gir(9.35,8.75,rad(130),.42,.20,-.05,.45)
    zucca_intagliata(14.25,7.62 if 0 else 6.72,0,.165,170,.84,23); zucca_intagliata(14.30,7.10,0,.105,190,.95,24); zucca_intagliata(8.62,9.25 if 0 else 9.42,0,.12,-20,.88,25); [candela(a,b,0,h,.018,1.1,m,s=1.2) for a,b,h,m in ((12.42,6.45,.10,'cera'),(12.30,6.42,.06,'cera_n'),(8.62,11.0 if 0 else 9.20,.09,'cera'))]
    ragnatela([(CX1-.02,N1-.8,2.9),(CX1-.02,N1-.02,2.9),(CX1-.03,N1-.03,2.0),(13.8,N1-.02,2.9)],seme=21); ragnatela([(KX0+.02,N0+.03,2.9),(9.2,N0+.02,2.9),(KX0+.03,N0+.02,2.0),(KX0+.02,7.1,2.9)],seme=22); ragnatela([(x0+.16,y0+.10,z-.06),(x0+.62,y0+.10,z-.16),(x0+.16,y0+.10,.30)],seme=23,giri=8)
def scala():
    # parapetti di ferro sui pianerottoli e lungo i fianchi, fiaccole al muro
    ringhiera([(2.68,8.38,0),(.34,8.38,0)],.92,'ferro_r'); urto(.3,2.71,8.34,8.44,-.2,.95); box('parapetto',(2.66,8.16,0),(2.76,8.44,.95),'trave_v',bevel=.006,lm=0); box('parapetto',(2.62,N0,0),(2.72,6.88,.95),'trave_v',bevel=.006,lm=0) if 0 else None; urto(2.62,2.74,N0,6.90,-.2,.95); ringhiera([(2.68,N0+.02,0),(2.68,6.88,0)],.92,'ferro_r')
    for x,y,z,v in ((5.4,N1-.02,-.05,-1),(3.6,N1-.02,-.75,-1),(6.9,N1-.02,.62,-1),(4.4,N0+.02,.55,1),(6.6,N0+.02,-.02,1)): fiaccola(1,x,y,z,v)
    model('dead_quiver_trunk',(.62,10.75,ZC),(0,0,40),.7) if 0 else None; model('gothic_statue',(5.3,9.02,ZC),(0,0,90),.62,tris=16000,tl=2); [candela(5.3+a,9.02+b,ZC,h,.018,1.2,m,s=1.2) for a,b,h,m in ((.62,.10,.11,'cera'),(.70,-.04,.07,'cera_r'),(.60,-.18,.14,'cera'))]; model('wooden_barrels_01',(0,0,-9),col=0) if 0 else None; ragnatela([(2.74,8.20,.90),(3.6,8.2,.52 if 0 else .95),(3.4,8.2,.02)],seme=31,giri=9) if 0 else None; ragnatela([(AX0+.02,N1-.9,2.9),(AX0+.02,N1-.02,2.9),(AX0+.03,N1-.03,1.9),(1.3,N1-.02,2.9)],seme=32)
def fiaccola(asse,u,c,z,v):
    """portacandela di ferro a muro"""
    f=(lambda t,a,b:(t,a,b)) if asse==0 else (lambda t,a,b:(a,t,b)); tube('fiaccola',spline([f(c,u,z-.10),f(c+v*.10,u,z-.12),f(c+v*.17,u,z-.05),f(c+v*.17,u,z)],5),.008,'ferro_r',8,lm=0,col=0); p=f(c+v*.17,u,z); lathe('fiaccola',[(0,0),(.05,.0),(.055,.012),(.02,.010),(0,.010)],'ferro_r',18,p,lm=0,col=0); candela(p[0],p[1],p[2]+.010,.13,.018,1.7,s=1.35)
def cantina():
    # botti lungo il muro sud, su traversi
    for i,(x,s,a) in enumerate(((1.25,1.0,0),(2.35,.94,60),(4.35,1.0,120),(5.45,1.0,30),(6.45 if 0 else 8.45,.96,80))): model('wine_barrel_01',(x,.78,ZC),(0,0,a),s,tris=6500,tl=2.5)
    for x in (4.9,): g=model('wine_barrel_01',(0,0,0),(0,0,0),.92,tris=6500,tl=2.5); group(g,(0,0,-.40)); group(g,(0,0,0),(90,0,0)); group(g,(x,.80,ZC+1.16)) if 0 else group(g,(9.92,3.55,ZC+.37))
    # cassa del tesoro, bara, bottiglie
    model('treasure_chest',(9.90,1.12,ZC),(0,0,-90),.85,tris=14000,tl=2); bara(5.35,5.42,8); r=random.Random(6)
    for j in range(4):
        for i in range(9-j): x,z=6.0+i*.092+j*.046,ZC+.048+j*.079; b=lathe('bottiglia',[(0,.0),(.035,.0),(.038,.01),(.038,.17),(.030,.20),(.013,.24),(.013,.30),(0,.30)],r.choice(('vetro_v','vetro_v','vetro_m')),12,lm=0,col=0 if j else 1,tl=3); move(b,(0,0,0),(-90,0,0)); move(b,(x,.52+r.uniform(-.01,.01),z))
    urto(5.94,6.86,.42,.86,ZC-.05,ZC+.36); model('Lantern_01',(9.55,2.55,ZC),(0,0,20),1.3,tris=6000,col=0) if 0 else None; model('wooden_ladder_02',(.72,3.35,ZC),(0,0,90),.92,tris=3600,tl=3)
    # pozzanghere: riflettono le fiamme
    for x,y,a,b,s in ((4.55,3.92,.62,.40,1),(8.95,5.55,.42,.60,2),(1.35,8.55,.40,.55,3),(6.75,4.55,.30,.22,4)): bm=bmesh.new(); n=44; bm.faces.new([bm.verts.new((x+a*(1+.12*math.sin(3*q+s)+.07*math.sin(7*q+2*s))*math.cos(q),y+b*(1+.12*math.sin(2*q+.5*s)+.06*math.sin(5*q+s))*math.sin(q),ZC+.0012)) for q in [6.2832*i/n for i in range(n)]]); bm.normal_update(); _finish_('floor_p',bm,'pozza',lm=0,col=0,tl=4)
    # lumi: ai pilastri e per terra
    for asse,u,c,z,v in ((1,2.0,Y0+.02,-.86,1),(1,6.35,Y0+.02,-.80,1),(0,1.9,AX0+.02,-.85,1),(0,5.0,AX0+.02,-.85,1),(0,2.6,BX1-.02,-.85,-1),(0,6.9,BX1-.02,-.85,-1),(0,2.45,7.35+.20,-.90,1),(0,2.75,3.3-.20,-.90,-1)): fiaccola(asse,u,c,z,v)
    [candela(a,b,ZC,h,.019,1.2,m,s=1.25) for a,b,h,m in ((3.02,5.80,.12,'cera'),(3.10,5.68,.07,'cera_r'),(7.70,5.82,.10,'cera'),(7.62,5.70,.15,'cera'),(9.90,7.95,.10,'cera'),(.62,9.95,.12,'cera'),(.70,10.08,.07,'cera_n'))]; zucca_intagliata(9.95,8.18 if 0 else 8.22,ZC,.15,-130,.86,41); zucca_intagliata(.72,6.05,ZC,.13,20,.86,42); [teschio(a,b,ZC,.085,w) for a,b,w in ((.78,10.62,-50),(.98,10.72,-80),(10.05,6.05,190))]
    ragnatela([(3.3+.19,2.94,-.24),(4.3,2.94,-.24),(3.5,2.94,-1.05)],seme=41); ragnatela([(AX0+.02,Y0+.02,-.25),(1.2,Y0+.03,-.25),(AX0+.03,Y0+.03,-1.1),(AX0+.02,1.2,-.25)],seme=42); ragnatela([(7.35-.21,6.0 if 0 else 6.17,-.25),(6.2,6.17,-.25),(7.12,6.17,-1.15)],seme=43); ragnatela([(BX1-.02,7.7,-.25),(BX1-.02,8.58,-.25),(BX1-.03,8.57,-1.2),(9.5,8.58,-.25)],seme=44); [tube('catena',[(x,y,SF-.05),(x+.01,y,SF-.05-L)],.007,'ferro_r',5,lm=0,col=0) for x,y,L in ((6.4,3.95,.55),(6.55,3.97,.40),(2.4,1.95,.5))]
def bara(x,y,rot):
    """bara di assi con il coperchio di traverso"""
    P=[(-.95,-.17),(-.95,.17),(.45,.31),(.95,.20),(.95,-.20),(.45,-.31)]; o=[]
    def prisma(P,z0,z1,mat,n): bm=bmesh.new(); f=bm.faces.new([bm.verts.new((a,b,z0)) for a,b in P]); f.normal_update(); f.normal.z>0 and f.normal_flip(); g=bmesh.ops.extrude_face_region(bm,geom=[f]); [setattr(v.co,'z',z1) for v in g['geom'] if isinstance(v,bmesh.types.BMVert)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); return _finish_(n,bm,mat,lm=0,grain=0)
    o.append(prisma(P,0,.40,'legno_v','bara')); o.append(prisma([(a*.95,b*.90) for a,b in P],.401,.403,'buio','bara')); L=prisma([(a*1.03,b*1.05) for a,b in P],.0,.045,'legno_v','bara'); c=prisma([(-.55,-.02),(-.55,.02),(.62,.02),(.62,-.02)],.045,.052,'ottone_v','bara'); c2=prisma([(.18,-.15),(.18,.15),(.22,.15),(.22,-.15)],.045,.053,'ottone_v','bara'); K=[L,c,c2]; group(K,(0,0,0),(0,0,17)); group(K,(.06,.12,.405)); group(o+K,(x,y,ZC),(0,0,rot))
def segni():
    for i in range(9): striscia('riga',[(1.42+i*.15,4.62),(1.495+i*.15,4.62)],.10,'gesso' if i%2 else 'cera_n',.0004)
    [freccia(x,y,a,'gesso',.34,.030,z) for x,y,a,z in ((13.4,1.75,60,.0006),(9.15,10.35,180,.0004))]
    # alberi morti e nebbia fuori
    [model('dead_quiver_trunk',(x,y,-.3),(4,0,a),s,tris=2600,tl=9,col=0) for x,y,a,s in ((6.3,-4.2,20,2.0),(8.9,-6.5,130,2.6),(12.8,-3.6,220,1.8),(4.6,-8.5,60,2.9),(18.4,8.0,0,2.2))]; quad('w_prato',[(-20,-30,-.32),(40,-30,-.32),(40,-.05,-.32),(-20,-.05,-.32)],'terra_n',lm=0,col=0,tl=14); quad('w_prato',[(15.1,-.05,-.32),(40,-.05,-.32),(40,30,-.32),(15.1,30,-.32)],'terra_n',lm=0,col=0,tl=14)
nuovi(specchio_s=C((.62,.64,.62),.10,1))
def passi(): return [('guscio',guscio),('rampe',rampe),('ingresso',ingresso),('salone',salone),('biblioteca',biblioteca),('cucina',cucina),('scala',scala),('cantina',cantina),('segni',segni)]
def dettaglio(m): z=np.where(m[:,2]>-.9,m[:,2],m[:,2]-ZC); q=(m[:,1]<-.4)|(m[:,0]>15.3); return np.where(q,2.2,np.where(z<.5,.10,np.where(z<1.2,.17,.34)))
INFO=dict(quote=[ZC,0],cose=1,specchio=ZC+.0012,espo=[1.2,12],occhio=.6,aria=.05,notte=dict(faro=.30,altri=.15),vampa=.5,fango=[.10,.09,.08,.9])
FOTO_COSE=dict(libreria='img:../books_vecchi.jpg',libro_a='img:../books_vecchi.jpg',topo='ph:street_rat',ossa='mat:osso_t'); RUVIDE=dict(libreria=.6,libro_a=.6)
nuovi(osso_t=T_((.60,.54,.42),'worn_cracked_plaster',.3))
def cose():
    nuovi(zucca_m=C((.40,.125,.018),.42),picciolo_m=C((.16,.145,.06),.8),legno_m=C((.060,.031,.018),.5),pagine_m=C((.55,.46,.30),.85),ottone_m=C((.42,.285,.105),.36,1),cera_m=C((.74,.67,.50),.38),vetro_n=C((.014,.040,.018),.08,vernice=1),sughero=C((.45,.30,.16),.8),osso_m=C((.62,.56,.44),.45),tela_m=C((.62,.62,.60),.5)); out={}
    # la libreria che gira: due facce di libri, schiena a schiena
    r=random.Random(7); H,Lx,D=.98,.57,.165; o=[box('l',(-Lx,-D,-H),(Lx,D,-H+.09),'legno_m',bevel=.004,seg=1),box('l',(-Lx,-D,H-.06),(Lx,D,H),'legno_m',bevel=.004,seg=1),box('l',(-Lx,-.010,-H),(Lx,.010,H),'legno_m',bevel=0)]+[box('l',(s*Lx-(.028 if s>0 else 0),-D,-H),(s*Lx+(.028 if s<0 else 0),D,H),'legno_m',bevel=.004,seg=1) for s in (-1,1)]
    for z in (-.55,-.18,.20,.57): o.append(box('l',(-Lx,-D,z),(Lx,D,z+.022),'legno_m',bevel=0))
    for s in (-1,1):
        for z in (-H+.09,-.528,-.158,.222,.592):
            u=-Lx+.035
            while u<Lx-.05:
                if r.random()<.06: u+=r.uniform(.03,.12); continue
                t=r.uniform(.020,.044); h=r.uniform(.20,.315); w=.130
                if u+t>Lx-.03: break
                g=book(w,h,t,r.randrange(28))[:1]
                for q in g: move(q,(0,0,0),(90,0,0)); move(q,(0,0,h/2),(0,0,0)); move(q,(0,0,0),(0,0,90 if s<0 else -90)); move(q,(u+(0 if s<0 else t),s*(.085),z))
                o+=g; u+=t+.001
    out['libreria']=o; g=book(.165,.235,.045,9); [move(q,(0,0,-.0225)) for q in g]; out['libro_a']=g
    from case.casale import cose as _c
    def zucca(R_,sch,n=54,m=15):
        bm=bmesh.new(); L=[]
        for j in range(m+1): p=math.pi*j/m; L.append([bm.verts.new((R_*(.90+.10*abs(math.cos(a*5))**.6)*math.sin(p)*math.cos(a),R_*(.90+.10*abs(math.cos(a*5))**.6)*math.sin(p)*math.sin(a),R_*sch*math.cos(p)*(1-.16*math.exp(-(math.sin(p)/.28)**2)))) for a in [6.2832*i/n for i in range(n)]])
        for A,B in zip(L,L[1:]):
            for i in range(n): bm.faces.new((A[i],B[i],B[(i+1)%n],A[(i+1)%n]))
        bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); return [_finish_('zucca',bm,'zucca_m',smooth=True),tube('zucca',spline([(0,0,R_*sch*.80),(.004,0,R_*sch*1.0),(.018,.006,R_*sch*1.22)],5),lambda t:R_*.115*(1-.35*t),'picciolo_m',8)]
    out['zucca']=zucca(.095,.78); out['zucchetta']=zucca(.055,.82,40,12)
    out['bottiglia']=[lathe('b',[(0,-.150),(.035,-.150),(.0375,-.140),(.0375,.02),(.030,.05),(.0125,.09),(.0125,.135),(0,.135)],'vetro_n',18),cyl('b',(0,0,.128),.0115,.022,'sughero',seg=12)]
    out['ossa']=[tube('o',[(0,-.075,0),(0,.075,0)],lambda t:.0072+.004*abs(2*t-1)**2,'osso_t',10)]+[sfera('o',(s*.0085,y,0),.0115,'osso_t',10,7) for y in (-.078,.078) for s in (-1,1)]
    out['candelotto']=[lathe('c',[(0,.055),(.010,.053),(.0165,.055),(.0175,.02),(.0175,-.055),(0,-.055)],'cera_m',14),tube('c',[(0,0,.053),(.002,0,.064)],.0011,'nero',5)]
    out['topo']=scansito('street_rat',5200,1.55,rot=(0,0,0))
    # ragnatela tesa da parte a parte: si strappa quando ci passi
    g=ragnatela([(-.34,0,.30),(.34,0,.33),(.36,0,-.02),(-.36,0,-.04)],centro=(.02,0,.13),giri=10,mat='tela_m',seme=3,sp=.0008); out['tela']=[g]
    return out
