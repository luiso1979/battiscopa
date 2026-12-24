"""colori dei materiali delle macchinine (gli stessi nel gioco e in Cycles) e foto delle carrozzerie"""
from radice import RADICE
import bpy, os
# colore, ruvidita, metallo, vernice lucida sopra, modo (0 tinta unita, 1 foto, 2 colore della squadra, 3 tinta della copia, 5 luce)
PAL={'livrea':(1,1,1,.16,0,1,1),'nylon':(.018,.018,.020,.52,0,0,0),'gomma':(.016,.0155,.015,.78,0,0,0),'cerchio':(.72,.71,.68,.34,0,0,0),'alu':(.74,.74,.76,.30,1,0,0),'acciaio':(.55,.54,.53,.26,1,0,0),'acc':(1,1,1,.30,.65,0,2),'nero':(.010,.010,.011,.38,0,0,0),'led':(1,.96,.86,.3,0,0,5),'ledr':(1,.03,.015,.3,0,0,5),'molla':(.72,.70,.66,.25,1,0,0),'rame':(.70,.35,.18,.3,1,0,0),'batt':(.02,.09,.34,.42,0,0,0),'lucido':(.8,.8,.8,.1,0,0,0),'antenna':(.03,.03,.03,.4,0,0,0),'bianco':(.80,.79,.77,.22,0,0,0),'scuro':(.07,.07,.075,.5,0,0,0),
 'oro':(.92,.62,.20,.22,.88,1,0),'cromo':(.88,.88,.89,.07,1,0,0),'argento':(.80,.79,.76,.20,1,0,0),'crema':(.72,.62,.42,.30,0,1,0),'pelle':(.34,.030,.022,.42,0,0,0),'leopardo_p':(.62,.36,.13,.8,0,0,0),'giallo':(.86,.44,.02,.30,0,1,0),'asfalto':(.05,.05,.052,.85,0,0,0),'fieno':(.60,.44,.17,.92,0,0,0),'legno_c':(.40,.24,.11,.62,0,0,0),'rugg':(.24,.10,.045,.80,.2,0,0),'verdino':(.36,.60,.50,.26,0,1,0),'rosso_l':(.62,.025,.02,.20,0,1,0),'bianco_l':(.80,.80,.79,.16,0,1,0),'vetro_n':(.008,.009,.011,.05,0,1,0),'tenda_v':(.16,.02,.10,.85,0,0,0),'ottone':(.78,.55,.24,.24,1,0,0),'grafite':(.06,.062,.068,.34,.4,1,0),'celeste':(.22,.44,.62,.26,0,1,0),'gommapiu':(.03,.03,.03,.9,0,0,0),'spia':(1,1,1,.3,0,0,6),'lampa':(1,.52,.10,.3,0,0,5),'tinta':(.72,.62,.42,.30,0,1,0),'gesso_c':(.62,.61,.58,.85,0,0,0),'legno_s':(.24,.14,.065,.66,0,0,0),'bottiglia':(.012,.055,.022,.06,0,1,0),'ferro_n':(.030,.030,.033,.46,.5,0,0),'foto_c':(1,1,1,.9,0,0,1),'tinta_c':(1,1,1,.62,0,0,3)}
SQUADRA=(.62,.06,.05)
def cicli(nome=None):
    """veste i materiali di Cycles con questi colori"""
    for m in bpy.data.materials:
        d=PAL.get(m.name)
        if not d or not m.use_nodes: continue
        b=m.node_tree.nodes['Principled BSDF']; c=SQUADRA if d[6]==2 else d[:3]; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=d[3]; b.inputs['Metallic'].default_value=d[4]; b.inputs['Coat Weight'].default_value=.8 if d[5] else 0; b.inputs['Coat Roughness'].default_value=.05
        if d[6]==5: b.inputs['Emission Color'].default_value=(*d[:3],1); b.inputs['Emission Strength'].default_value=1.2
        if d[6]==1:
            p=RADICE+f'game/assets/tex/livrea_{nome}.jpg'
            if os.path.exists(p):
                nt=m.node_tree; im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(p,check_existing=True); uv=nt.nodes.new('ShaderNodeUVMap'); nt.links.new(uv.outputs[0],im.inputs[0]); nt.links.new(im.outputs[0],b.inputs['Base Color'])
# ---------------------------------------------------------------- foto delle carrozzerie: alto, fianco destro, fianco sinistro (stesse coordinate di carrozza.uv_viste)
def dipingi(quali=None):
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    import numpy as np, random, math
    W=2048; FT=RADICE+'assets_src/fonts/'; X=lambda y:(y+.160)/.320*W; top=lambda y,x:(X(y),(1-(.52+(x+.080)/.160*.46))*W); side=lambda y,z,l:(X(y),(1-((.26 if l else .01)+(z-.010)/.115*.235))*W); font=lambda n,s:ImageFont.truetype(FT+n+'.ttf',int(s)); NERO=(9,10,12)
    class T:
        def __init__(s,base): s.im=Image.new('RGB',(W,W),base); s.d=ImageDraw.Draw(s.im)
        def alto(s,P,c): s.d.polygon([top(*p) for p in P],fill=c)
        def lati(s,P,c): [s.d.polygon([side(*p,l) for p in P],fill=c) for l in(0,1)]
        def linee(s,P,c=(30,30,30),w=4): [s.d.line([side(*p,l) for p in P],fill=c,width=w,joint='curve') for l in(0,1)]
        def linea_a(s,P,c=(30,30,30),w=4): s.d.line([top(*p) for p in P],fill=c,width=w,joint='curve')
        def vetro(s,P,lato=True,c=NERO,orlo=(34,34,36),w=12):
            for l in ((0,1) if lato else (None,)): q=[side(*p,l) if lato else top(*p) for p in P]; s.d.line(q+q[:2],fill=orlo,width=w*2,joint='curve'); s.d.polygon(q,fill=c)
        def scritta(s,t,f,c,xy,rot=0,flip=False,sx=1,sy=1,orlo=None,so=6):
            b=f.getbbox(t,stroke_width=so if orlo else 0); w,h=b[2]-b[0]+20,b[3]-b[1]+20; q=Image.new('RGBA',(w,h)); ImageDraw.Draw(q).text((10-b[0],10-b[1]),t,font=f,fill=c+(255,),stroke_width=so if orlo else 0,stroke_fill=(orlo or c)+(255,)); q=q.resize((max(1,int(w*sx)),max(1,int(h*sy))),Image.LANCZOS)
            if flip: q=q.transpose(Image.FLIP_LEFT_RIGHT)
            q=q.rotate(rot,expand=True,resample=Image.BICUBIC); s.im.paste(q,(int(xy[0]-q.width/2),int(xy[1]-q.height/2)),q)
        def fianchi(s,t,f,c,y,z,**k): [s.scritta(t,f,c,side(y,z,l),flip=bool(l),**k) for l in(0,1)]
        def sporca(s,quota,c,forza,seme,macchie=0):
            """fango o polvere dal basso, a schizzi"""
            r=np.random.default_rng(seme); a=np.asarray(s.im).astype('f4'); import cv2; n=sum(cv2.resize(r.random((W//k,W//k)).astype('f4'),(W,W),interpolation=cv2.INTER_CUBIC)*p for k,p in((8,.22),(24,.28),(70,.5)))
            for l in(0,1):
                y0,y1=side(0,.125,l)[1],side(0,.010,l)[1]; Y=np.arange(W)[:,None]; z=.010+(y1-Y)/(y1-y0)*.115; m=np.clip((quota-z)/quota*1.6+(n-.5)*1.7,0,1)*((Y>y0-6)&(Y<y1+6))*forza; a=a*(1-m[...,None])+np.array(c,'f4')*m[...,None]
            s.im=Image.fromarray(a.clip(0,255).astype('u1')); s.d=ImageDraw.Draw(s.im)
        def macchie(s,punti,c1,c2,seme):
            """ruggine: chiazze sfrangiate"""
            import cv2; r=np.random.default_rng(seme); a=np.asarray(s.im).astype('f4'); n=sum(cv2.resize(r.random((W//k,W//k)).astype('f4'),(W,W),interpolation=cv2.INTER_CUBIC)*p for k,p in((5,.25),(16,.30),(44,.45))); yy,xx=np.mgrid[0:W,0:W]
            for (px,py,rr) in punti: m=np.clip((1-np.hypot(xx-px,yy-py)/rr)*1.1+(n-.5)*2.2-.25,0,1); q=np.array(c1,'f4')*(1-n[...,None])+np.array(c2,'f4')*n[...,None]; m=np.clip(m*2.2,0,1)[...,None]; a=a*(1-m)+q*m
            s.im=Image.fromarray(a.clip(0,255).astype('u1')); s.d=ImageDraw.Draw(s.im)
        def salva(s,n): s.im.resize((1024,1024),Image.LANCZOS).save(RADICE+f'game/assets/tex/livrea_{n}.jpg',quality=88,subsampling=0); print(n,os.path.getsize(RADICE+f'game/assets/tex/livrea_{n}.jpg')//1000,'kB')
    def treruote():
        me,cr,sc=(142,204,184),(243,232,206),(58,74,70); t=T(me); t.lati([(-.16,.0),(.16,.0),(.16,.052),(.02,.058),(-.16,.058)],cr); t.linee([(-.16,.0585),(.02,.0585),(.135,.0515)],(196,60,48),9); t.alto([(-.16,-.08),(-.016,-.08),(-.016,.08),(-.16,.08)],cr)
        for i in range(9): t.alto([(-.150+i*.0148,-.062),(-.1426+i*.0148,-.062),(-.1426+i*.0148,.062),(-.150+i*.0148,.062)],(236,222,190))
        t.vetro([(.0640,-.0370),(.0600,0),(.0640,.0370),(.0930,.0270),(.0980,0),(.0930,-.0270)],False); t.linea_a([(.060,0),(.099,0)],(40,40,42),10); t.vetro([(.0040,.0790),(.0480,.0780),(.0420,.0980),(.0330,.1060),(.0040,.1070)]); t.vetro([(.0560,.0770),(.0760,.0750),(.0640,.0930),(.0540,.0980)])
        t.linee([(.0000,.110),(-.0010,.030),(.0440,.030),(.0520,.050),(.0520,.076),(.0450,.103),(.034,.110),(.000,.110)],sc,5); t.fianchi('Nonna Ines',font('Pacifico-Regular',118),(188,44,38),-.0840,.0905,sx=1.25); t.fianchi('PASTA FRESCA',font('BarlowCondensed-Bold',46),sc,-.0840,.0705,sx=1.5); t.linee([(-.145,.0640),(-.024,.0640),(-.024,.1050),(-.145,.1050),(-.145,.0640)],(188,44,38),6)
        t.lati([(-.1605,.0),(-.1485,.0),(-.1485,.125),(-.1605,.125)],cr); t.salva('treruote')
    def prototipo():
        import cv2; r=np.random.default_rng(5); n=lambda k:cv2.resize(r.random((W//k,W//k)).astype('f4'),(W,W),interpolation=cv2.INTER_CUBIC)-.5; yy,xx=np.mgrid[0:W,0:W].astype('f4'); u=xx+n(180)*620+n(70)*150; v=yy+n(180)*620+n(70)*150; a=np.sin(u/34)*np.cos(v/60)+np.sin((u+v)/52)*.8; im=np.where((a>0)[...,None],np.array([238,238,236]),np.array([17,18,21])).astype('u1'); t=T((0,0,0)); t.im=Image.fromarray(cv2.GaussianBlur(im,(0,0),1.6)); t.d=ImageDraw.Draw(t.im)
        ve=(168,226,34); t.vetro([(.0560,-.0220),(.0600,0),(.0560,.0220),(.0100,.0250),(-.0060,.0200),(-.0060,-.0200),(.0100,-.0250)],False,orlo=ve,w=8); t.vetro([(.0400,.0590),(.0140,.0800),(-.0160,.0860),(-.0340,.0800),(-.0340,.0640)],orlo=ve,w=8)
        for x in(-.064,.064): t.alto([(.112,x-.013),(.112,x+.013),(.084,x+.013),(.084,x-.013)],(17,18,21)); t.scritta('0',font('BarlowCondensed-ExtraBoldItalic',190),ve,top(.098,x),-90,flip=True)
        t.fianchi('VX-0',font('RacingSansOne-Regular',120),ve,-.0900,.0480,orlo=(17,18,21),so=16); t.scritta('VX-0',font('RacingSansOne-Regular',120),ve,top(.095,0),-90,flip=True,orlo=(17,18,21),so=16); t.salva('prototipo')
    def mulo():
        ve,cr,sc=(112,136,98),(226,214,186),(46,54,42); t=T(ve); t.lati([(-.16,.0),(.16,.0),(.16,.0430),(-.16,.0430)],cr); t.linee([(-.16,.0435),(.16,.0435)],(150,48,36),7); t.alto([(-.030,-.08),(.036,-.08),(.036,.08),(-.030,.08)],cr); t.lati([(-.030,.1160),(.045,.1160),(.045,.125),(-.030,.125)],cr)
        t.vetro([(.0370,-.0540),(.0640,-.0600),(.0640,.0600),(.0370,.0540)],False); t.vetro([(.0400,.0800),(.0620,.0790),(.0620,.1120),(.0400,.1130)]); t.vetro([(-.0140,.0800),(.0280,.0800),(.0260,.1050),(.0180,.1125),(-.0140,.1125)]); t.vetro([(-.0300,.0850),(-.0215,.0850),(-.0215,.1090),(-.0300,.1090)])
        t.linee([(-.0190,.115),(-.0190,.026),(.0330,.026),(.0380,.040),(.0380,.075),(.030,.110)],sc,6); t.linee([(.0470,.0715),(.1360,.0690)],sc,5); t.linea_a([(.070,-.052),(.132,-.040),(.137,0),(.132,.040),(.070,.052)],sc,6); t.fianchi('ARMANDO',font('BarlowCondensed-Bold',62),cr,.0095,.0660,sx=1.5); t.fianchi('ORTO E FIENO',font('BarlowCondensed-Bold',34),cr,.0095,.0535,sx=1.5)
        r=random.Random(3); P=[(*side(y,z,l),q) for l in(0,1) for y,z,q in((-.120,.066,95),(-.050,.024,120),(.055,.026,110),(.124,.050,90),(-.144,.030,120),(.010,.024,80),(-.086,.074,90))]+[(*top(y,x),q) for y,x,q in((.118,-.050,90),(.080,.058,100),(.128,.020,60),(-.010,.050,60))]; t.macchie(P,(92,44,22),(150,84,44),4); t.sporca(.046,(104,82,56),.92,8); t.salva('mulo')
    def slalom():
        ro,bi,bl=(196,20,24),(240,240,238),(22,60,130); t=T(ro)
        for a,b in((-.026,-.012),(.012,.026)): t.alto([(-.16,a),(.16,a),(.16,b),(-.16,b)],bi)
        t.lati([(-.16,.0600),(.16,.0480),(.16,.0560),(-.16,.0700)],bi); t.lati([(-.16,.0540),(.16,.0440),(.16,.0465),(-.16,.0575)],bl); t.vetro([(.0260,-.0540),(.0240,0),(.0260,.0540),(.0760,.0600),(.0800,0),(.0760,-.0600)],False)
        t.vetro([(-.0220,.0820),(.0560,.0800),(.0380,.1010),(.0220,.1130),(-.0220,.1140)]); t.vetro([(-.1120,.0830),(-.0290,.0820),(-.0290,.1140),(-.1000,.1130),(-.1100,.1050)]); t.vetro([(-.1600,.0860),(-.1365,.0860),(-.1365,.1090),(-.1600,.1090)])
        t.linee([(-.0255,.1160),(-.0255,.026),(.0400,.026),(.0460,.044),(.0480,.0780)],(70,8,10),5); t.linea_a([(.084,-.054),(.130,-.044),(.134,0),(.130,.044),(.084,.054)],(70,8,10),5); f=font('BarlowCondensed-ExtraBoldItalic',190)
        for l in(0,1): c=side(.0080,.0560,l); t.d.ellipse([c[0]-128,c[1]-104,c[0]+128,c[1]+104],fill=bi,outline=(20,20,24),width=6); t.scritta('61',f,(20,20,24),c,flip=bool(l),sx=1.0)
        c=top(.1060,0); t.d.ellipse([c[0]-110,c[1]-150,c[0]+110,c[1]+150],fill=bi,outline=(20,20,24),width=6); t.scritta('61',f,(20,20,24),c,-90,flip=True); t.fianchi('GRETA',font('RacingSansOne-Regular',52),bi,-.0700,.0762,sx=1.5); t.sporca(.034,(232,238,246),.85,2); t.salva('slalom')
    def carro():
        import cv2; ar,vi=(196,192,182),(70,18,48); t=T((8,8,9)); C=[]
        for y0,y1 in((-.1360,-.0560),(-.0420,-.0060)):
            t.lati([(y0-.0030,.0815),(y1+.0030,.0815),(y1+.0030,.1215),(y0-.0030,.1215)],ar); t.lati([(y0,.0840),(y1,.0840),(y1,.1190),(y0,.1190)],(255,176,84))
            for l in(0,1):
                (xa,yb),(xb,ya)=side(y0,.0840,l),side(y1,.1190,l); xa,xb,ya,yb=map(int,(xa,xb,ya,yb)); a=np.asarray(t.im).copy(); w,h=xb-xa,yb-ya; Y,Xx=np.mgrid[0:h,0:w].astype('f4'); u=Xx/w; q=Y/h; apre=np.abs(u-.5)*2; tende=apre>(.06+.62*np.clip(q-.10,0,1)**.8*(1-.55*np.clip((q-.62)/.38,0,1))); pieghe=.55+.45*np.sin((u-.5)*w/7.5*(1+.5*(1-q))+np.sign(u-.5)*q*2.5); lu=np.array([255,170,78],'f4')*(1-.55*np.hypot(u-.5,q-.75)[...,None]); c=np.array(vi,'f4')*(.35+1.05*pieghe[...,None])+np.array([60,26,8])*np.clip(1-apre*1.6,0,1)[...,None]; balza=(q<.17+.030*np.abs(np.sin(u*math.pi*(7 if w>300 else 4)))); c2=np.array(vi,'f4')*(.45+.9*np.abs(np.sin(u*math.pi*(7 if w>300 else 4)*2.0))[...,None]); o=np.where(balza[...,None],c2,np.where(tende[...,None],c,lu)); a[ya:yb,xa:xb]=o.clip(0,255); t.im=Image.fromarray(a); t.d=ImageDraw.Draw(t.im)
        t.linee([(-.150,.0790),(.018,.0790)],ar,5); t.linee([(-.150,.0330),(-.118,.0330)],ar,4); t.linee([(-.0480,.0330),(.018,.0330),(.018,.0740),(-.0480,.0740),(-.0480,.0330)],ar,4); t.linee([(-.0520,.1230),(-.0520,.030)],(40,40,42),4); t.linee([(.0060,.1200),(.0060,.030)],(40,40,42),4); t.vetro([(.0200,-.0470),(.0330,-.0480),(.0330,.0480),(.0200,.0470)],False); t.vetro([(.0140,.0960),(.0300,.0820),(.0300,.1220),(.0160,.1240)],orlo=(90,88,84),w=5); t.salva('carro')
    for n,f in dict(treruote=treruote,prototipo=prototipo,mulo=mulo,slalom=slalom,carro=carro).items():
        if not quali or n in quali: f()
if __name__=='__main__':
    import sys; dipingi(sys.argv[1:])
