"""casa in ristrutturazione: massetto, muri aperti a mazzate, teli di plastica, roba leggera che si sposta quando la urti"""
from stanze import *; from stanze import _finish_
from furn import tape, cushion, socket, radiator
DIM=(0,0,13,9.5); BANDE=[0]; X1,Y1,H=13,9.5,2.85
SOLE=dict(dir=(.50,-.74,.46),col=(15.5,13.4,11.0),hdri='kloofendal_43d_clear_puresky_2k.hdr',k=2.6,gira=0,tinta=(.97,1.0,1.06),max=8.0,vista=.55,cielo='cielo_cantiere.jpg',fuori=[-99,-.36,13.36,99],raggi=[-.02,-.02,13.02,9.5],mappa=[8192,2560])
SALTA=('floor','w_','ceil','tetto','battiscopa','spalletta','davanzale','tenda','telo','piastrella','croce','cartone_t','nastro','riga','freccia','spruzzo','rampa','polvere','corrugato','parquet')
OPACHI=('wall_vecchio','wall_mattoni','wall_grezzo','wall_nuovo','wall_picconato','ceiling','laterizio'); DENTRO=[(-.36,13.36,-.36,9.86,-1,4)]; QUOTE=[(-.1,13.1,-.1,9.6,-.05,.80)]
TEXTILE=dict(floor_massetto=2048,wall_vecchio=1024,wall_mattoni=1024,wall_grezzo=1024,wall_nuovo=512,wall_picconato=1024,gres=1024,cartone_g=1024,osb=1024,legno_grezzo=1024,sabbia=512,parquet_v=1024)
nuovi(floor_massetto=T_((.40,.375,.345),'dirty_concrete',2.4,rough=1.0,nor=1.0,special=5,specchio=0,segni=2),wall_vecchio=T_((.66,.645,.60),'white_rough_plaster',1.9),wall_mattoni=T_((.36,.175,.11),'red_brick_plaster_patch_02',1.7),wall_grezzo=T_((.42,.40,.37),'Concrete034' if 0 else 'acg:Concrete034',2.2,rough=1.0),wall_nuovo=T_((.62,.60,.57),'plastered_wall_04',2.4),wall_picconato=T_((.50,.48,.44),'hacked_concrete',1.5),laterizio=T_((.40,.185,.105),'brick_wall_001',1.3),
 gres=T_((.50,.485,.46),'acg:Concrete034',1.5,rough=.62,nor=.35),fuga=C((.22,.215,.205),.9),colla=T_((.46,.45,.43),'acg:Concrete034',.6,nor=2),cartone_g=T('acg:Cardboard004',1.1,special=5,specchio=0,segni=0),osb=T('oriented_strand_board',1.25),legno_grezzo=T_((.46,.33,.20),'rough_wood',.8,grain='v'),telo_glass=dict(tex=None,size=1,tint=(.80,.84,.87),rough=.24,nor=1,metal=0,grain='v',trans=.55),asse_c=T_((.44,.315,.19),'rough_wood',.62,grain='v',nor=.8),sabbia=T_((.50,.40,.265),'concrete_debris',.7,nor=1.4),parquet_v=T_((.24,.125,.065),'wood_floor',1.6),
 gesso=C((.72,.715,.70),.75),ruggine=C((.16,.075,.035),.75,.4),spruzzo=C((.62,.035,.02),.7),arancio=C((.80,.20,.02),.5),corrug_n=C((.02,.02,.022),.55),corrug_b=C((.03,.12,.42),.5),corrug_v=C((.05,.34,.10),.5),betoniera=C((.80,.24,.02),.42),gomma_n=C((.025,.025,.027),.7),nastro_r=C((.62,.03,.025),.35),nastro_w=C((.80,.79,.77),.35),alogena=C((1,1,1),.4,emit=(34,29,22)),neon=C((1,1,1),.4,emit=(16,14,11)),legno_nuovo=T_((.60,.44,.26),'raw_plank_wall',1.2,grain='u'))
SONDE=[[[0,0,0],[6,4.4,2.85],[2.6,1.7,.6]],[[6.12,0,0],[13,4.4,2.85],[9.3,1.7,.6]],[[8.2,4.52,0],[13,9.5,2.85],[10.8,7.2,.6]],[[3.6,4.52,0],[8.08,9.5,2.85],[6.2,5.6,.6]],[[0,4.52,0],[3.48,9.5,2.85],[1.6,7.2,.6]]]
TAPPETI={}; EMETTE={'light_glass':(30,26,20)}
FN=dict(a1=(.9,2.5,.85,2.35),a2=(3.6,5.2,.85,2.35),b1=(7.4,9.0,.85,2.35),b2=(10.2,11.8,.12,2.35),e1=(1.5,3.0,.9,2.35),c1=(5.9,7.5,.9,2.35),w1=(6.4,7.3,1.0,2.2))
def guscio():
    pavimento((0,X1,0,Y1),'floor_massetto','massetto',lm=88,xs=(3.54,6.06,8.14),ys=(4.46,)); soffitto((0,X1,0,Y1),H,'wall_grezzo',lm=20)
    involucro(0,0,X1,Y1,H,dict(s=[FN[k] for k in('a1','a2','b1','b2')],o=[FN['w1']],e=[FN['e1'],FN['c1']]))
    v1=varco(0,6.0,6.12,.82,2.30,1.55,3,'laterizio'); v3=varco(0,8.08,8.20,7.78,9.16,1.42,8,'laterizio'); v5=varco(1,4.40,4.52,.48,1.86,1.68,5,'wall_grezzo'); v6=varco(1,4.40,4.52,6.33,7.72,1.55,11,'wall_grezzo'); d2=(11.70,12.72,0,2.1); d4=(7.62,8.98,0,2.1)
    k=dict(batt=False,sp=.055,lm=56); ke=dict(batt=False,sp=.3,lm=56); f=FN
    # A sala
    muro('a_s',1,0,(0,6.0),H,'wall_vecchio',1,[f['a1'],f['a2']],**ke); muro('a_o',0,0,(0,4.4),H,'wall_mattoni',1,[],**ke); muro('a_e',0,6.0,(0,4.4),H,'wall_picconato',-1,v1,urti=False,batt=False,lm=56); muro('a_n',1,4.40,(0,6.0),H,'wall_grezzo',-1,v5,urti=False,batt=False,lm=56)
    # B cucina
    muro('b_s',1,0,(6.12,X1),H,'wall_nuovo',1,[f['b1'],f['b2']],**ke); muro('b_e',0,X1,(0,4.4),H,'wall_nuovo',-1,[f['e1']],**ke); muro('b_o',0,6.12,(0,4.4),H,'wall_mattoni',1,v1,urti=False,batt=False,lm=56); muro('b_n',1,4.40,(6.12,X1),H,'wall_grezzo',-1,v6+[d2],urti=False,batt=False,lm=56)
    # C camera
    muro('c_s',1,4.52,(8.20,X1),H,'wall_grezzo',1,[d2],urti=False,batt=False,lm=56); muro('c_e',0,X1,(4.52,Y1),H,'wall_vecchio',-1,[f['c1']],**ke); muro('c_n',1,Y1,(8.20,X1),H,'wall_picconato',-1,[],**ke); muro('c_o',0,8.20,(4.52,Y1),H,'wall_mattoni',1,v3,urti=False,batt=False,lm=56)
    # D passaggio
    muro('d_e',0,8.08,(4.52,Y1),H,'wall_grezzo',-1,v3,urti=False,batt=False,lm=56); muro('d_n',1,Y1,(3.60,8.08),H,'wall_mattoni',-1,[],**ke); muro('d_o',0,3.60,(4.52,Y1),H,'wall_nuovo',1,[d4],urti=False,batt=False,lm=56); muro('d_s',1,4.52,(3.60,8.08),H,'wall_grezzo',1,v6,urti=False,batt=False,lm=56)
    # E bagno
    muro('e_e',0,3.48,(4.52,Y1),H,'wall_nuovo',-1,[d4],urti=False,batt=False,lm=56); muro('e_n',1,Y1,(0,3.48),H,'wall_grezzo',-1,[],**ke); muro('e_o',0,0,(4.52,Y1),H,'wall_mattoni',1,[f['w1']],**ke); muro('e_s',1,4.52,(0,3.48),H,'wall_grezzo',1,v5,urti=False,batt=False,lm=56)
    for a,b in ((0,.82),(2.26,4.46)): urto(6.0,6.12,a,b)
    for a,b in ((4.46,7.80),(9.12,Y1)): urto(8.08,8.20,a,b)
    for a,b in ((0,.50),(1.82,6.37),(7.68,11.70),(12.72,X1)): urto(a,b,4.40,4.52)
    # il muro che regge la casa e di cemento armato: dai buchi spuntano i ferri
    for L in (v5,v6):
        for j,(a,b,w0,w1) in enumerate(L):
            for x,s in ((a,1),(b,-1)):
                if j%2: tube('ferro_arm',spline([(x-s*.02,4.46,w0+.06),(x+s*.05,4.455,w0+.065),(x+s*(.09+.03*(j%3)),4.45+.02*(j%3-1),w0+.05-.02*(j%4))],4),.0055,'ruggine',6,col=0)
        a,b,_,w1=L[-1]
        for i in range(1,5): x=a+(b-a)*i/5; tube('ferro_arm',spline([(x,4.46,w1+.02),(x+.004,4.462,w1-.07),(x+.02*(i%3-1),4.45+.015*(i%2),w1-.15-.03*(i%3))],4),.0055,'ruggine',6,col=0)
    for a,b in ((4.46,7.62),(8.98,Y1)): urto(3.48,3.60,a,b)
    # controtelai grezzi alle due porte
    for asse,c0,c1,(a,b,_,h) in ((1,4.40,4.52,d2),(0,3.48,3.60,d4)): stipite(asse,c0,c1,a,b,h,'legno_grezzo',t=.025,cornici=(0,0))
    for n,(a,b,c,d) in f.items():
        asse,p,v=dict(a1=(1,0,1),a2=(1,0,1),b1=(1,0,1),b2=(1,0,1),e1=(0,X1,-1),c1=(0,X1,-1),w1=(0,0,1))[n]
        if n in('b1','e1','c1'): finestra(asse,p,a,b,c,d,v,.35,'trim',mur='wall_grezzo',davanzale=None,traverse=0)
        else:
            spalletta(asse,p,p-v*.35,(a,b,c,d),'laterizio'); fascio(asse,p,a,b,c,d,v,.35); m=p-v*.2
            for q in ((a,a+.04,c,d),(b-.04,b,c,d),(a,b,d-.04,d)): lo,hi=sorted((m-.04,m+.04)); box('controtelaio',(lo,q[0],q[2]) if asse==0 else (q[0],lo,q[2]),(hi,q[1],q[3]) if asse==0 else (q[1],hi,q[3]),'legno_grezzo',bevel=.002,lm=0,col=0)
    telo([(1.95,-.10,2.40),(.82,-.10,2.40),(.82,-.08,.86),(2.05,-.08,.92)],seme=3); telo([(5.26,-.10,2.40),(4.35,-.10,2.40),(4.30,-.09,.80),(5.26,-.09,.80)],seme=4); telo([(12.0,.03,2.42),(11.3,.03,2.42),(11.36,.05,.10),(11.98,.06,.05)],seme=6)
    telo([(5.94,2.34,1.72),(5.94,.78,1.72),(5.93,.86,.92),(5.93,2.28,.55)],onda=.05,seme=9); telo([(8.27,7.70,1.62),(8.27,9.24,1.62),(8.28,9.20,.98),(8.28,7.76,.62)],onda=.05,seme=11)
def impianti():
    r=random.Random(5)
    def corr(p,mat): tube('corrugato',spline(p,7),.0115,mat,8,col=0,tl=2)
    corr([(.03,3.9,.02),(.03,3.88,.5),(.03,3.9,1.1),(.03,3.7,1.14),(.03,2.0,1.15)],'corrug_n'); corr([(.03,3.98,.02),(.03,3.96,.7),(.03,3.98,1.4),(.03,3.98,2.8)],'corrug_v'); corr([(.03,4.05,.02),(.03,4.06,1.3),(.03,4.04,2.8)],'corrug_b')
    corr([(8.23,5.2,.02),(8.23,5.22,.32),(8.23,5.5,.34),(8.23,7.2,.35)],'corrug_n'); corr([(4.6,9.47,.02),(4.62,9.47,1.2),(4.6,9.47,2.8)],'corrug_v'); corr([(4.68,9.47,.02),(4.69,9.47,1.1),(4.9,9.47,1.16),(6.6,9.47,1.15)],'corrug_n')
    for x,y,a in ((.0,2.0,90),(.0,3.9,90),(8.2,7.2,90),(6.6,Y1,180)): o=[box('scatola_e',(-.055,-.004,-.035),(.055,.012,.035),'arancio',bevel=.003,col=0),box('scatola_e',(-.047,.004,-.027),(.047,.0125,.027),'corrug_n',bevel=.002,col=0)]; group(o,(x,y,1.15 if (x,y)!=(8.2,7.2) else .35),(0,0,-a))
    # corrugati lungo il pavimento, coperti da due assi: il dosso del passaggio
    for i,m in enumerate(('corrug_n','corrug_b','corrug_n','corrug_v')): corr([(3.62,6.42+i*.028,.012),(5.2,6.44+i*.028,.012),(6.4,6.42+i*.028,.012),(8.06,6.45+i*.028,.012)],m)
    z=.115; passerella([(6.95,7.66,0),(6.95,7.02,z),(6.95,6.50,z),(6.95,5.92,0)],.60,3,'asse_c','compensato',.027,4)
    for y in (7.0,6.52): [box('laterizi',(x-.06,y-.03,0),(x+.06,y+.03,.087),'laterizio',bevel=.003) for x in (6.76,7.14)]
    model('caged_hanging_light',(5.6,5.6,H-.55),(0,0,20),col=0); g=cyl('neon',(-.44,0,H-1.215),.014,.88,'neon',seg=12,axis=0,lm=0,col=0); group([g],(5.6,5.6,0),(0,0,20)); [bulbo(5.6+math.cos(rad(20))*u,5.6+math.sin(rad(20))*u,H-1.26,.03,(1.0,.88,.70),17,forma=False) for u in (-.3,0,.3)]; tube('filo',spline([(5.6,5.6,H-.55),(5.62,5.6,H-.2),(5.6,5.6,H)],5),.005,'corrug_n',6,col=0)
    for x,y in ((2.9,2.3),(9.8,7.0),(1.7,7.0)): tube('filo',spline([(x,y,H),(x+.02,y,H-.18),(x,y+.02,H-.30)],5),.005,'corrug_n',6,col=0); lathe('portalampada',[(0,0),(.018,0),(.020,-.045),(.016,-.05),(0,-.05)],'corrug_n',14,(x,y+.02,H-.30),col=0); bulbo(x,y+.02,H-.385,.032,(1.0,.78,.52),22)
def faro(x,y,rot,p=130,alto=1.0):
    """faretto doppio su treppiede"""
    o=[]
    for n in ('bar','light_01','light_02','support_01','support_02','stand','cable'): o+=model('flood_lights',(0,0,0),only=['standing_double_a_'+n],tris=2500 if n in('stand','cable') else None,col=1 if n=='stand' else 0)
    group(o,(2.0,0,0)); o+=[box('alogena',(s-.078,-.088,1.522),(s+.078,-.080,1.598),'alogena',bevel=0,lm=0,col=0) for s in(-.2,.2)]; group(o,(x,y,.02),(0,0,rot),(1,1,alto)); a=rad(rot)
    for s in (-.2,.2): dx,dy=s,-.16; bulbo(x+dx*math.cos(a)-dy*math.sin(a),y+dx*math.sin(a)+dy*math.cos(a),1.56*alto,.045,(1.0,.86,.66),p,forma=False)
def materiali():
    faro(3.05,3.85,150,120); faro(12.55,9.0,-45,95); faro(7.7,5.05,205,60)
    # sala: pallet di cemento, cartongesso, betoniera, sabbia
    bancale(3.95,3.15,8); r=random.Random(2); [group(model('cement_bag',(0,0,0)),(3.95+dx+r.uniform(-.02,.02),3.15+dy+r.uniform(-.02,.02),.144+.150*l),(0,0,8+a+r.uniform(-4,4)),(.98,.98,.92)) for l in range(3) for dx,dy,a in (((-.30,-.02,0),(.20,-.02,0)) if l%2==0 else ((-.05,.18,90),(-.05,-.24,90)))]
    betoniera(5.15,3.55,-60); mucchio(.75,.62,.52,.30,'sabbia',4); model('rusted_spade_01',(.95,.62,.62),(8,-28,60),1,tris=3000,col=0) if 0 else None
    for i in range(7): o=box('cartongesso',(0,-.6,0),(.0125,.6,2.0),'gesso',bevel=.001,seg=1,lm=30); move(o,(5.80-.0135*i-.02,3.6,0),(0,-7,0)) if 0 else None
    lastre=[box('cartongesso',(-.0125*(i+1),-.6,0),(-.0125*i-.0008,.6,2.0),'gesso',bevel=.0008,seg=1,lm=30 if i==5 else 0) for i in range(6)]; group(lastre,(8.02,8.65,0),(0,6,0)) if 0 else group(lastre,(12.93,3.70,0),(0,6,0))
    # cucina: piastrelle posate a meta
    piastrelle(); trabattello(9.6,2.02); [box('scatola_gres',(12.05+.0*i,.18,.105*i),(12.67,.48,.105*(i+1)-.003),'cartone_c',bevel=.003,lm=50) for i in range(4)]; [box('scatola_gres',(11.35,.16,.105*i),(11.97,.46,.105*(i+1)-.003),'cartone_c',bevel=.003,lm=50) for i in range(2)]
    model('plastic_container',(10.15,3.95,0),(0,0,4)); model('metal_toolbox',(8.1,3.95,0),(0,0,190),tris=6000); model('wooden_ladder_02',(6.55,3.95,0),(0,0,80),tris=5000) if 0 else None; model('cardboard_box_01',(9.0,4.1,0),(0,0,12),.9,tris=6000); model('trowel_01',(8.0,3.05,.052),(0,0,30),col=0); model('Drill_01',(9.0,4.08,.312),(90,0,30),col=0)
    # camera: cartoni a terra, porte appoggiate, scale
    cartoni(); model('wooden_ladder',(9.2,5.35,0),(0,0,25),tris=6000); [group([q for q in anta('porta',.80,2.04,'trim',None)],(12.90-.055*i,5.35+.03*i,0),(0,0,90)) for i in range(2)]; model('plastic_crate_02',(12.6,8.25,0),(0,0,5)); model('multi_cleaner_5_litre',(12.65,8.65,0),(0,0,40),tris=3500); model('cardboard_box_01',(8.65,4.95,0),(0,0,-8),1.0,tris=6000); model('trashbag',(9.35,4.9,0),(0,0,60)); model('trashbag',(9.85,5.0,0),(0,0,160),.9)
    # passaggio: sacchi e bancale al centro
    bancale(5.62,6.95,92); [group(model('cement_bag',(0,0,0)),(5.62+dx,6.95+dy,.144+.15*l),(0,0,a+r.uniform(-5,5)),(.98,.98,.92)) for l,dx,dy,a in ((0,-.0,.32,90),(0,0,-.22,90),(1,.02,.30,86),(1,-.02,-.2,95),(2,0,.05,20))]; model('industrial_pastic_container',(7.68,9.05,0),(0,0,10)); model('hand_truck',(3.92,9.1,0),(0,0,-30),tris=6000); model('plastic_jerrycan',(7.65,8.0 if 0 else 4.95,0),(0,0,30),tris=4000) if 0 else None
    # bagno: vasca imballata, radiatori, tubi
    vasca(2.62,6.15); radiatori=radiator((3.36,7.35,0),0,.8,z0=.02); [move(o,(0,0,0)) for o in radiatori] if 0 else None; model('plastic_crate_01',(2.9,9.15,0),(0,0,80)); model('trashbag',(.42,9.05,0),(0,0,30)); model('sledgehammer_01',(3.25,5.0,.74),(0,8,20),col=0); model('wooden_bucket_01',(.35,8.3,0),tris=3000) if 0 else None
    mucchio(3.0,4.92,.36,.17,'sabbia',9); model('wooden_broom',(.10,8.55,0),(6,0,90),tris=2500,drop=True,col=0)
    for i,(x,y,a) in enumerate(((3.30,3.95,0),(3.42,3.98,0),(3.36,4.10,40))): pass
def betoniera(x,y,rot):
    o=[lathe('betoniera',[(0,-.34),(.14,-.34),(.30,-.22),(.36,-.02),(.36,.06),(.24,.33),(.215,.345),(.205,.33),(.33,.05),(.33,-.02),(.27,-.19),(0,-.29)],'betoniera',36,(0,0,0))]; group(o,(0,0,0),(0,38,0)); group(o,(0,0,.86)); o+=[lathe('betoniera',[(.368,-.03),(.385,-.02),(.385,.02),(.368,.03)],'corrug_n',44)]; group(o[1:],(0,0,0),(0,38,0)); group(o[1:],(0,0,.86))
    for s in (-1,1): o+=[tube('betoniera',[(-.32,s*.42,.02),(0,s*.44,.86),(.34,s*.42,.10)],.022,'betoniera',10,tl=2)]
    o+=[tube('betoniera',[(-.32,-.42,.03),(-.32,.42,.03)],.022,'betoniera',10,tl=2),tube('betoniera',[(0,-.46,.86),(0,.46,.86)],.020,'corrug_n',10,tl=2),box('betoniera',(-.02,.46,.62),(.26,.66,1.0),'corrug_n',bevel=.02,seg=3),lathe('betoniera',[(.10,-.012),(.115,-.012),(.115,.012),(.10,.012)],'corrug_n',28,(0,0,0),col=0)]; group(o[-1:],(.02,-.50,.86),(90,0,0)); [o.append(cyl('ruota_b',(.34,s*.42-.03,.13),.13,.06,'gomma_n',seg=28,axis=1)) for s in(-1,1)]; group(o,(x,y,0),(0,0,rot))
def piastrelle():
    """gres 60 x 60 posato con i distanziatori: la fila piu avanzata e ancora irregolare"""
    r=random.Random(8); s=.60; x0,y0=6.42,.16; posate=[]
    for i in range(11):
        for j in range(5):
            if j==4 and i not in(0,1,2,5): continue
            if j==3 and i in(7,): continue
            x,y=x0+i*(s+.003),y0+j*(s+.003)
            if x+s>12.98: continue
            d=r.uniform(-.0006,.0006); o=box('piastrella',(x,y,0),(x+s,y+s,.0105+d),'gres',bevel=.0012,seg=1,lm=95,col=0,grain=2); posate.append((x,y))
            if r.random()<.75 and j>=2: [box('croce',(x+s-.010,y+s+.0005,.006),(x+s+.013,y+s+.0025,.0165),'arancio',bevel=0,col=0),box('croce',(x+s+.0005,y+s-.010,.006),(x+s+.0025,y+s+.013,.0165),'arancio',bevel=0,col=0)]
    nx=len({p[0] for p in posate}); X=x0+nx*(s+.003); sup('piastrelle',.0105,x0=x0,x1=X,y0=y0,y1=y0+3*(s+.003),orlo=.012,alto=.0105)
    for j,L in ((3,[p for p in posate if abs(p[1]-(y0+3*.603))<.01]),(4,[p for p in posate if abs(p[1]-(y0+4*.603))<.01])): [sup('piastrelle',.0105,x0=x,x1=x+.603,y0=y,y1=y+.603,orlo=.012,alto=.0105) for x,y in L]
    for i in range(6): o=box('piastrella',(0,-.3,0),(.0105,.3,.6),'gres',bevel=.001,seg=1,lm=40 if i==5 else 0,col=1); move(o,(12.92-.014*i,2.72,.0),(0,-9,0))
def trabattello(x,y):
    """due cavalletti con le assi sopra: ci si passa sotto"""
    for xx in (x-1.15,x+1.15):
        for s in (-1,1): 
            for q in (-1,1): tube('cavalletto',[(xx+q*.19,y+s*.62,.0),(xx+q*.02,y+s*.55,.98)],.016,'betoniera',8,tl=2)
        tube('cavalletto',[(xx,y-.60,.98),(xx,y+.60,.98)],.018,'betoniera',8,tl=2); [tube('cavalletto',[(xx+q*.12,y-.60,.38),(xx+q*.12,y+.60,.38)],.010,'betoniera',6,tl=3) for q in()]
    for i in range(3): box('asse',(x-1.5,y-.42+i*.29,1.0),(x+1.5,y-.42+i*.29+.27,1.032),'legno_nuovo',bevel=.002,seg=1,lm=35,grain=0)
    model('spray_paint_bottles',(x-.5,y,1.032),col=0); model('wooden_bucket_02',(x+.4,y+.05,1.032),scale=.55,tris=2500,col=0)
MATS['cartone_c']=T('acg:Cardboard004',.6)
def cartoni():
    """fogli di cartone stesi a proteggere il parquet, fermati col nastro"""
    x0,x1,y0,y1=8.20,13.0,4.52,9.5; plane_grid('parquet',2,.0006,(x0,x1),(y0,y1),[],'parquet_v',lm=60,col=0); r=random.Random(4); L=[(8.25,4.6,2.05,1.25,0),(10.34,4.62,1.25,2.05,1),(11.63,4.60,1.30,2.05,1),(8.24,5.90,2.05,1.22,-1),(8.26,7.18,2.0,1.12,1),(10.30,6.72,1.28,2.0,-1),(11.62,6.70,1.32,2.05,0),(8.27,8.34,2.02,1.08,-1),(10.3,8.76,2.62,.68,1)]
    for i,(x,y,w,h,a) in enumerate(L): z=.0012+.0022*(i%2); o=box('cartone_t',(-w/2,-h/2,0),(w/2,h/2,.0035),'cartone_g',bevel=.0006,seg=1,lm=85,col=0,grain=0 if w>h else 1); move(o,(x+w/2,y+h/2,z),(0,0,a*.8))
    sup('cartone',.0055,x0=8.22,x1=12.98,y0=4.54,y1=9.48,orlo=.02,alto=.005)
    for a,b in (((8.4,5.87),(10.2,5.90)),((10.32,4.8),(10.31,6.6)),((11.61,4.7),(11.60,6.6)),((8.4,7.15),(10.2,7.16)),((8.4,8.32),(10.2,8.33)),((10.4,8.75),(12.9,8.77)),((11.60,6.8),(11.61,8.6))): striscia('nastro',[a,b],.05,'nastro_m',.0062)
MATS['nastro_m']=C((.60,.50,.33),.35)
def vasca(x,y):
    """vasca da bagno ancora nel suo polistirolo e nel telo"""
    box('vasca',(x-.36,y-.80,.0),(x+.36,y+.80,.07),'legno_grezzo',bevel=.003); bm=bmesh.new(); n=40; prof=[(1.0,.58),(1.0,.60),(.90,.60),(.84,.56),(.74,.20),(.60,.12)]; R=[]
    for s,z in prof: R.append([bm.verts.new((x+(.36*s)*math.copysign(abs(math.cos(6.2832*i/n))**.55,math.cos(6.2832*i/n)),y+(.80*s)*math.copysign(abs(math.sin(6.2832*i/n))**.45,math.sin(6.2832*i/n)),z)) for i in range(n)])
    for a,b in zip(R,R[1:]):
        for i in range(n): bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i]))
    bm.faces.new(R[-1]); lo=[bm.verts.new((x+.33*math.copysign(abs(math.cos(6.2832*i/n))**.55,math.cos(6.2832*i/n)),y+.76*math.copysign(abs(math.sin(6.2832*i/n))**.45,math.sin(6.2832*i/n)),.07)) for i in range(n)]
    for i in range(n): bm.faces.new((lo[i],lo[(i+1)%n],R[0][(i+1)%n],R[0][i]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); _finish_('vasca',bm,'ceramic',smooth=True,lm=60); 
    for yy in (y-.55,y+.1,y+.6): box('vasca',(x-.375,yy-.05,.05),(x+.375,yy+.05,.615),'gesso',bevel=.004,col=0) if 0 else tube('vasca',[(x-.366,yy,.08),(x-.366,yy,.606),(x+.366,yy,.606),(x+.366,yy,.08)],.006,'corrug_b',6,col=0)
def segni():
    # frecce a spruzzo e nastro bianco e rosso
    for x,y,a in FRECCE: freccia(x,y,a,'spruzzo',.42,.05)
    for y in (.95,2.05): striscia('spruzzo',[(4.15,y),(4.15,y+.10)],.045,'spruzzo',.0004)
    for i in range(9): box('riga',(4.22,1.0+i*.12,.0003),(4.34,1.06+i*.12,.0006),'nastro_w' if i%2 else 'spruzzo',bevel=0,col=0,tape=1)
    def barriera(a,b,h=.30):
        A,B=Vector((*a,0)),Vector((*b,0)); L=(B-A).length; n=int(L/.10)
        for p in (A,B): cyl('paletto',tuple(p),.011,h+.05,'arancio',seg=12); cyl('paletto',tuple(p),.05,.02,'corrug_n',seg=20)
        d=(B-A)/n
        for i in range(n): z=h-.10*math.sin(math.pi*(i+.5)/n)*.5; z2=h-.10*math.sin(math.pi*(i+1.5)/n)*.5; p=A+d*i; q=A+d*(i+1); quad('nastro',[(p.x,p.y,z),(q.x,q.y,z2),(q.x,q.y,z2+.05),(p.x,p.y,z+.05)],'nastro_w' if i%2 else 'nastro_r',lm=0,col=0); quad('nastro',[(p.x,p.y,z),(q.x,q.y,z2),(q.x,q.y,z2+.05),(p.x,p.y,z+.05)],'nastro_w' if i%2 else 'nastro_r',flip=True,lm=0,col=0)
    barriera((10.9,2.75),(11.45,3.5)); barriera((10.4,7.35),(11.25,6.75)); barriera((2.0,7.2),(1.75,5.6)); barriera((2.05,2.45),(2.75,2.2))
FRECCE=[(3.1,1.52,0),(10.7,1.55,18),(12.2,3.6,90),(11.9,7.1,115),(9.2,8.52,180),(6.8,5.55,-130),(4.42,6.6,90),(1.5,8.15,215),(1.12,5.2,-90),(1.2,2.9,-85)]
def passi(): return [('guscio',guscio),('impianti',impianti),('materiali',materiali),('segni',segni)]
def dettaglio(m): z=m[:,2]; return np.where(z<.5,.085,np.where(z<1.2,.16,.32))
INFO=dict(quote=[0,0],cose=1)
FOTO_COSE=dict(scatolone='ph:cardboard_box_01',polistirolo='tex:polystyrene'); RUVIDE={}
def cose():
    nuovi(plastica_n=C((.028,.028,.030),.42),etichetta=C((1,1,1),.38,modo=3),laterizio_f=C((.44,.185,.10),.85),pvc=C((.70,.16,.02),.30),spugna_g=C((.78,.52,.06),.95),espanso=T('polystyrene',.9)); h=.13; out={}
    out['secchio']=[lathe('s',[(0,-h),(.108,-h),(.112,-h+.006),(.146,h-.012),(.155,h-.010),(.156,h),(.148,h+.001),(.141,h-.012),(.108,-h+.012),(0,-h+.010)],'plastica_n',36),tube('s',[(.150*math.cos(a),.150*math.sin(a)*.45,h-.02-.13*math.sin(a) if 0 else h-.02+.0*a) for a in ()] or spline([(.152,0,h-.018),(.12,.07,h+.03),(0,.10,h+.045),(-.12,.07,h+.03),(-.152,0,h-.018)],6),.0032,'acciaio',8)]
    b=.085; out['barattolo']=[lathe('b',[(0,-b),(.074,-b),(.078,-b+.003),(.076,-b+.006)],'alu',32),lathe('b',[(.0755,-b+.006),(.0755,b-.012)],'etichetta',32),lathe('b',[(.0755,b-.012),(.0790,b-.008),(.0790,b-.002),(.0740,b),(.0660,b-.004),(0,b-.004)],'alu',32),tube('b',spline([(.079,0,b-.03),(.07,.045,b-.075),(.04,.078,b-.10),(0,.086,b-.105),(-.04,.078,b-.10),(-.07,.045,b-.075),(-.079,0,b-.03)],4),.0016,'acciaio',6)]
    out['scatolone']=scansito('cardboard_box_01',2600,.80); out['polistirolo']=[box('p',(-.25,-.175,-.02),(.25,.175,.02),'espanso',bevel=.002,seg=1)]
    bm=bmesh.new(); m=[box('m',(-.125,-.06,-.060),(.125,.06,.060),'laterizio_f',bevel=.002,seg=1)]
    for sx in (-1,1):
        for y in (-.036,0,.036):
            for z in (-.036,0,.036): m.append(box('m',(sx*.125-.0004*sx-(.0 if sx>0 else .0006),y-.0145,z-.0145),(sx*.125+.0006*sx,y+.0145,z+.0145),'plastica_n',bevel=0))
    out['mattone']=m; out['assicella']=[box('a',(-.30,-.045,-.011),(.30,.045,.011),'legno',bevel=.0015,seg=1)]; out['tubo']=[lathe('t',[(.050,-.25),(.050,.16),(.0545,.165),(.0545,.245),(.0565,.25),(.049,.25),(.0465,.16),(.0465,-.25),(.050,-.25)],'pvc',32)]; out['spugna']=[box('g',(-.055,-.04,-.02),(.055,.04,.02),'spugna_g',bevel=.006,seg=2)]; return out
