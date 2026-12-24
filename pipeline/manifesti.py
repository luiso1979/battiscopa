"""manifesti, specchi e bigliettini delle case, disegnati a mano: ogni foglio e una tessera di un'unica immagine. python manifesti.py <casa>
Marchi, locali e facce sono inventati."""
from radice import RADICE
import cairo, math, random, sys, os, numpy as np, subprocess
from PIL import Image, ImageFilter
W,H=512,724; P=math.pi
def font(c,f,s): c.select_font_face(f,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_NORMAL); c.set_font_size(s)
def testo(c,t,x,y,s,f='Bowlby One',col=(0,0,0),larg=None,rot=0,bordo=None,cb=(0,0,0)):
    c.save(); font(c,f,s); e=c.text_extents(t)
    if larg and e.width>larg: s*=larg/e.width; font(c,f,s); e=c.text_extents(t)
    c.translate(x,y); c.rotate(rot); c.move_to(-e.width/2-e.x_bearing,0)
    if bordo: c.text_path(t); c.set_source_rgb(*cb); c.set_line_width(bordo); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke(); c.move_to(-e.width/2-e.x_bearing,0)
    c.set_source_rgb(*col); c.show_text(t); c.restore()
def pieno(c,*col): c.set_source_rgb(*col); c.paint()
def raggi(c,x,y,n,a,b):
    pieno(c,*a); c.set_source_rgb(*b)
    for i in range(n): t=2*P*i/n; c.move_to(x,y); c.line_to(x+1200*math.cos(t),y+1200*math.sin(t)); c.line_to(x+1200*math.cos(t+P/n),y+1200*math.sin(t+P/n)); c.fill()
def curva(c,pts,chiudi=True):
    """Catmull-Rom chiusa"""
    n=len(pts); q=lambda i:pts[i%n] if chiudi else pts[max(0,min(n-1,i))]; c.move_to(*pts[0])
    for i in range(n if chiudi else n-1):
        a,b,d,e=q(i-1),q(i),q(i+1),q(i+2); c.curve_to(b[0]+(d[0]-a[0])/6,b[1]+(d[1]-a[1])/6,d[0]-(e[0]-b[0])/6,d[1]-(e[1]-b[1])/6,*d)
    if chiudi: c.close_path()
def labbra(c,x,y,s,col=(.80,.03,.07),denti=True):
    c.save(); c.translate(x,y); c.scale(s,s); su=[(-100,4),(-62,-26),(-26,-48),(0,-34),(26,-48),(62,-26),(100,4)]; giu=[(100,4),(66,38),(28,56),(0,59),(-28,56),(-66,38),(-100,4)]
    def forma(): curva(c,su,False); [c.line_to(*p) for p in ()]; n=len(giu); q=lambda i:giu[max(0,min(n-1,i))]; [c.curve_to(q(i)[0]+(q(i+1)[0]-q(i-1)[0])/6,q(i)[1]+(q(i+1)[1]-q(i-1)[1])/6,q(i+1)[0]-(q(i+2)[0]-q(i)[0])/6,q(i+1)[1]-(q(i+2)[1]-q(i)[1])/6,*q(i+1)) for i in range(n-1)]; c.close_path()
    forma(); g=cairo.LinearGradient(0,-50,0,60); g.add_color_stop_rgb(0,*[v*.75 for v in col]); g.add_color_stop_rgb(.45,*col); g.add_color_stop_rgb(.55,*col); g.add_color_stop_rgb(1,*[v*.6 for v in col]); c.set_source(g); c.fill()
    curva(c,[(-84,3),(-40,-10),(0,-4),(40,-10),(84,3),(44,20),(0,25),(-44,20)]); c.set_source_rgb(.16,.0,.02); c.fill()
    if denti: curva(c,[(-62,0),(-34,-8),(0,-3),(34,-8),(62,0),(34,8),(0,11),(-34,8)]); c.set_source_rgb(.97,.95,.90); c.fill()
    for a,b,d,w,o in ((-46,-28,26,7,.75),(20,-36,16,6,.6),(-14,42,40,9,.8),(34,34,18,6,.5)): c.save(); c.translate(a,b); c.rotate(-.25 if b<0 else -.05); c.scale(d,w); c.arc(0,0,1,0,2*P); c.restore(); c.set_source_rgba(1,1,1,o); c.fill()
    c.restore()
def tacco(c,x,y,s,col,rot=0,specchio=1):
    """decollete di profilo, punta a destra"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*specchio,s); c.move_to(-88,-92); c.curve_to(-96,-60,-94,-46,-88,-34); c.curve_to(-86,0,-84,50,-82,96); c.line_to(-74,96); c.curve_to(-72,40,-66,0,-52,-14); c.curve_to(-20,0,20,60,52,84); c.curve_to(76,98,116,96,128,92); c.curve_to(120,72,96,58,70,44); c.curve_to(30,16,0,-24,-30,-52); c.curve_to(-52,-66,-72,-76,-88,-92); c.close_path(); g=cairo.LinearGradient(-90,-90,60,90); g.add_color_stop_rgb(0,*[min(1,v*1.25+.06) for v in col]); g.add_color_stop_rgb(1,*[v*.72 for v in col]); c.set_source(g); c.fill()
    c.move_to(-60,-58); c.curve_to(-20,-36,10,6,58,46); c.set_source_rgba(1,1,1,.45); c.set_line_width(4); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke(); c.move_to(-52,-12); c.curve_to(-20,4,20,64,52,87); c.curve_to(76,100,112,98,126,94); c.set_source_rgb(.10,.02,.02); c.set_line_width(5); c.stroke(); c.restore()
def cornicetta(c,m,w,col): c.set_source_rgb(*col); c.set_line_width(w); c.rectangle(m,m,W-2*m,H-2*m); c.stroke()
def m_labbra(c,r):
    raggi(c,256,330,18,(.96,.52,.14),(.98,.62,.22)); 
    for i in range(26):
        for j in range(22): d=max(0,1-math.hypot(i*20-250,j*20-330)/330)
    labbra(c,256,330,2.15); testo(c,'SMACK!',256,150,120,col=(.99,.94,.82),larg=430,bordo=16,cb=(.55,.03,.10)); testo(c,'baci da collezione',256,560,54,'Pacifico',(.40,.02,.08)); testo(c,'STAGIONE 1974',256,640,30,col=(.40,.02,.08))
def m_tacco(c,r):
    pieno(c,.055,.045,.06); g=cairo.RadialGradient(262,400,20,262,400,330); g.add_color_stop_rgba(0,.95,.72,.30,1); g.add_color_stop_rgba(.75,.75,.40,.12,1); g.add_color_stop_rgba(.76,.05,.04,.05,0); c.set_source(g); c.arc(262,380,250,0,2*P); c.fill(); c.save(); c.translate(262,560); c.scale(1,.16); c.arc(0,0,190,0,2*P); c.restore(); c.set_source_rgba(.1,.03,.02,.5); c.fill(); tacco(c,236,392,1.72,(.86,.04,.10)); testo(c,'TACCO 12',256,112,96,col=(.97,.88,.68),larg=440); testo(c,'vietato alle pantofole',256,672,46,'Pacifico',(.97,.88,.68))
def m_night(c,r):
    pieno(c,.10,.035,.12); c.arc(256,330,205,0,2*P); g=cairo.LinearGradient(0,120,0,540); g.add_color_stop_rgb(0,.93,.10,.42); g.add_color_stop_rgb(1,.98,.52,.12); c.set_source(g); c.fill()
    # signora in abito lungo e cappello a tesa larga, di spalle alla luna
    c.set_source_rgb(.055,.02,.06); curva(c,[(236,212),(246,196),(262,192),(278,198),(286,214),(284,238),(276,252),(296,264),(312,284),(306,330),(290,372),(300,420),(322,500),(352,600),(346,640),(256,648),(190,640),(204,560),(226,470),(236,400),(232,366),(216,330),(212,290),(226,266),(246,254),(238,238)]); c.fill(); c.save(); c.translate(264,196); c.rotate(-.14); c.scale(78,15); c.arc(0,0,1,0,2*P); c.restore(); c.fill(); curva(c,[(232,196),(236,168),(258,156),(284,160),(296,184),(296,194)]); c.fill()
    c.set_line_width(13); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(304,288); c.curve_to(342,330,336,356,300,374); c.stroke(); c.move_to(218,290); c.curve_to(176,282,160,250,152,214); c.stroke(); c.set_line_width(4); c.move_to(152,212); c.line_to(120,176); c.stroke(); c.arc(118,172,5,0,2*P); c.set_source_rgb(1,.85,.4); c.fill()
    for i in range(26): a,b=r.uniform(20,490),r.uniform(20,120) if i%2 else r.uniform(500,640); c.arc(a,b,r.uniform(1,2.6),0,2*P); c.set_source_rgba(1,.9,.7,.8); c.fill()
    testo(c,'IL GATTO NERO',256,92,64,col=(1,.80,.34),larg=440); testo(c,'night club',256,700-8,60,'Pacifico',(1,.45,.62)); testo(c,'OGNI SERA FINO ALL’ALBA',256,596,24,col=(1,.88,.66),bordo=7,cb=(.10,.035,.12))
def m_rampollo(c,r):
    col=[(.98,.80,.36),(.96,.62,.22),(.90,.40,.16),(.72,.20,.16),(.44,.10,.18)]
    for i,k in enumerate(col[::-1]): c.set_source_rgb(*k); c.rectangle(0,i*H/5,W,H/5+1); c.fill()
    c.arc(256,330,196,0,2*P); c.set_source_rgb(.99,.90,.62); c.fill(); pelle=(.80,.52,.34)
    c.set_source_rgb(.93,.90,.84); curva(c,[(70,724),(96,600),(170,548),(256,530),(342,548),(416,600),(442,724),(256,760)]); c.fill(); c.set_source_rgb(*pelle); curva(c,[(200,520),(210,470),(302,470),(312,520),(300,600),(256,690),(212,600)]); c.fill(); c.set_source_rgb(.28,.14,.08)
    for i in range(46): a,b=r.uniform(232,280),r.uniform(566,650); c.arc(a,b,1.6,0,2*P); c.fill()
    c.set_source_rgb(.96,.74,.22); c.set_line_width(5); c.move_to(206,530); c.curve_to(226,622,286,622,306,530); c.stroke(); c.arc(256,610,17,0,2*P); c.fill(); c.set_source_rgb(.18,.09,.05); curva(c,[(150,330),(150,220),(196,150),(262,132),(330,152),(368,222),(364,330),(372,400),(340,430),(322,380),(192,380),(172,432),(140,400)]); c.fill(); c.set_source_rgb(*pelle); curva(c,[(186,300),(190,250),(256,232),(322,250),(326,300),(320,380),(296,436),(256,458),(216,436),(192,380)]); c.fill(); c.set_source_rgb(.18,.09,.05); curva(c,[(180,300),(196,222),(270,206),(330,240),(334,300),(300,262),(236,256)]); c.fill()
    for s in (-1,1): curva(c,[(256+s*12,306),(256+s*40,296),(256+s*72,302),(256+s*74,330),(256+s*52,352),(256+s*22,342)]); g=cairo.LinearGradient(0,296,0,352); g.add_color_stop_rgb(0,.20,.07,.04); g.add_color_stop_rgb(1,.80,.42,.16); c.set_source(g); c.fill_preserve(); c.set_source_rgb(.96,.78,.30); c.set_line_width(4); c.stroke()
    c.move_to(244,312); c.line_to(268,312); c.stroke(); c.set_source_rgb(.15,.07,.04); curva(c,[(206,402),(230,384),(256,390),(282,384),(306,402),(296,412),(256,402),(216,412)]); c.fill(); c.set_source_rgb(.62,.22,.18); c.set_line_width(5); c.move_to(238,424); c.curve_to(250,430,272,428,282,418); c.stroke(); testo(c,'IL RAMPOLLO',256,92,74,col=(.99,.93,.76),larg=450,bordo=12,cb=(.30,.06,.10)); testo(c,'nato stanco, vive per riposarsi',256,700,38,'Pacifico',(.99,.93,.76),larg=450,bordo=12,cb=(.30,.06,.10))
def m_auto(c,r):
    g=cairo.LinearGradient(0,0,0,H); [g.add_color_stop_rgb(a,*k) for a,k in ((0,(.10,.12,.30)),(.42,(.86,.30,.30)),(.62,(.99,.70,.30)),(.63,(.10,.20,.34)),(1,(.04,.08,.16)))]; c.set_source(g); c.paint(); c.arc(256,430,120,P,2*P); c.set_source_rgb(1,.88,.50); c.fill()
    for i in range(7): c.rectangle(256-120+i*9,440+i*11,240-i*18,4); c.set_source_rgba(1,.80,.45,.8-i*.1); c.fill()
    c.set_source_rgb(.05,.05,.07); c.move_to(0,560); c.line_to(W,560); c.line_to(W,H); c.line_to(0,H); c.fill(); c.set_source_rgb(.84,.05,.06); c.move_to(40,556); c.line_to(48,520); c.curve_to(120,500,170,498,206,494); c.curve_to(246,458,300,452,352,458); c.curve_to(392,470,420,486,452,492); c.curve_to(476,500,482,530,478,556); c.close_path(); c.fill(); c.set_source_rgb(.10,.14,.20); c.move_to(222,494); c.curve_to(254,468,300,462,344,466); c.curve_to(366,474,384,484,398,492); c.close_path(); c.fill(); c.set_source_rgba(1,1,1,.55); c.set_line_width(3); c.move_to(58,522); c.curve_to(160,504,300,506,470,512); c.stroke()
    for x in (124,398): c.arc(x,558,34,0,2*P); c.set_source_rgb(.03,.03,.035); c.fill(); c.arc(x,558,20,0,2*P); c.set_source_rgb(.80,.78,.72); c.fill(); [(c.move_to(x,558),c.line_to(x+18*math.cos(k*P/3),558+18*math.sin(k*P/3))) for k in range(6)]; c.set_source_rgb(.2,.2,.22); c.set_line_width(3); c.stroke()
    testo(c,'RIVIERA',256,136,110,col=(1,.93,.74),larg=440); testo(c,'coupé, capelli al vento',256,196,42,'Pacifico',(1,.80,.45)); testo(c,'SI PARTE QUANDO SI VUOLE',256,664,26,col=(1,.85,.6))
def m_cocktail(c,r):
    pieno(c,.05,.26,.24); c.set_source_rgb(.07,.32,.29)
    for i in range(9):
        for j in range(12): c.arc(i*64+(32 if j%2 else 0),j*62,22,0,2*P); c.fill()
    c.set_source_rgba(.92,.97,.93,.92); c.move_to(96,214); c.line_to(416,214); c.line_to(262,420); c.line_to(262,596); c.curve_to(290,604,330,610,340,622); c.line_to(172,622); c.curve_to(182,610,222,604,250,596); c.line_to(250,420); c.close_path(); c.fill(); g=cairo.LinearGradient(0,240,0,410); g.add_color_stop_rgb(0,.98,.44,.40); g.add_color_stop_rgb(1,.92,.10,.24); c.set_source(g); c.move_to(124,240); c.line_to(388,240); c.line_to(258,412); c.line_to(254,412); c.close_path(); c.fill(); c.set_source_rgb(.90,.78,.40); c.set_line_width(6); c.move_to(330,120); c.line_to(238,330); c.stroke()
    for t in (.5,.66): x,y=330-92*t,120+210*t; c.arc(x,y,19,0,2*P); c.set_source_rgb(.45,.56,.12); c.fill(); c.arc(x-5,y-5,6,0,2*P); c.set_source_rgb(.82,.10,.08); c.fill()
    labbra(c,176,232,.30,(.82,.05,.16),False); testo(c,'ANCORA UNO?',256,96,70,col=(.99,.92,.72),larg=440); testo(c,'il bar non chiude mai',256,690,46,'Pacifico',(.99,.72,.40))
def m_miao(c,r):
    pieno(c,.88,.60,.24)
    for _ in range(360):
        x,y,s=r.uniform(-10,W+10),r.uniform(-10,H+10),r.uniform(9,19)
        if 90<x<422 and 230<y<470 and r.random()<.85: continue
        a=r.uniform(0,6); c.set_source_rgb(.62,.34,.10); c.save(); c.translate(x,y); c.rotate(a); c.scale(1.2,1); c.arc(0,0,s*.6,0,2*P); c.restore(); c.fill(); c.set_source_rgb(.09,.05,.03); c.set_line_width(s*.42)
        for k in range(3): c.arc(x,y,s*.8,a+k*2.1,a+k*2.1+1.25); c.stroke()
    curva(c,[(60,372),(150,286),(262,262),(372,290),(462,330),(388,404),(272,442),(150,424)]); c.set_source_rgb(.05,.03,.03); c.fill(); curva(c,[(96,370),(170,308),(264,288),(352,308),(410,340),(352,388),(266,414),(168,404)]); g=cairo.RadialGradient(256,350,10,256,350,150); g.add_color_stop_rgb(0,.85,.95,.30); g.add_color_stop_rgb(1,.18,.55,.22); c.set_source(g); c.fill(); c.save(); c.translate(258,350); c.scale(17,60); c.arc(0,0,1,0,2*P); c.restore(); c.set_source_rgb(.02,.02,.02); c.fill(); c.arc(284,320,12,0,2*P); c.set_source_rgba(1,1,1,.9); c.fill(); c.set_source_rgb(.05,.03,.03); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(6): x=110+i*56; c.move_to(x,318-i*9 if i<3 else 280+i*4); c.line_to(x-22+i*12,250-(i<3)*i*8+(i>2)*(i-3)*6); c.stroke()
    testo(c,'MIAO',256,190,150,col=(.99,.95,.84),larg=400,bordo=18,cb=(.09,.05,.03)); testo(c,'graffia, ma con stile',256,640,54,'Pacifico',(.99,.95,.84),bordo=14,cb=(.09,.05,.03))
def m_varieta(c,r):
    # sipario che si alza su una fila di gambe: si vede solo dalle ginocchia in giu
    pieno(c,.98,.86,.58); c.set_source_rgb(.36,.17,.08); c.rectangle(0,560,W,H); c.fill(); c.set_source_rgb(.50,.26,.12); [c.rectangle(0,560+i*26,W,3) for i in range(7)]; c.fill()
    for i in range(6):
        x=52+i*82; s=1 if i%2 else -1; c.set_source_rgb(.93,.68,.52) if i%2 else c.set_source_rgb(.80,.52,.36); curva(c,[(x-19,300),(x+19,300),(x+21,380),(x+16,450),(x+9,520),(x+12,548),(x-10,548),(x-8,520),(x-17,450),(x-21,380)]); c.fill(); tacco(c,x+6*s,566,.36,(.86,.05,.10),0,s)
    for i in range(11): x=i*52-6; g=cairo.LinearGradient(x,0,x+52,0); g.add_color_stop_rgb(0,.34,.02,.04); g.add_color_stop_rgb(.5,.78,.06,.09); g.add_color_stop_rgb(1,.34,.02,.04); c.set_source(g); c.move_to(x,0); c.line_to(x+52,0); c.line_to(x+52,330+18*math.sin(i*1.3)); c.curve_to(x+36,360,x+16,360,x,330+18*math.sin(i*1.3-1.3)); c.fill()
    c.set_source_rgb(.95,.74,.24); [(c.arc(i*24+4,346+10*math.sin(i*.6),6,0,2*P),c.fill()) for i in range(23)]; testo(c,'VARIETÀ',256,150,110,col=(1,.90,.56),larg=430,bordo=14,cb=(.28,.02,.04)); testo(c,'la fila è lunga, il coraggio corto',256,216,34,'Pacifico',(1,.90,.62),larg=440); testo(c,'PRIMA FILA ESAURITA',256,684,34,col=(.99,.88,.60))
def m_specchio(c,r):
    g=cairo.LinearGradient(0,0,W,H); [g.add_color_stop_rgb(a,*k) for a,k in ((0,(.60,.62,.64)),(.35,(.80,.81,.82)),(.5,(.62,.64,.66)),(1,(.44,.45,.48)))]; c.set_source(g); c.paint(); testo(c,'Ciao',220,250,150,'Pacifico',(.76,.03,.12),rot=-.12); testo(c,'amore',280,390,140,'Pacifico',(.76,.03,.12),rot=-.12)
    for x,y,s,a in ((120,560,.50,.3),(330,560,.62,-.35),(410,130,.42,.5),(230,640,.36,-.1)): c.save(); c.translate(x,y); c.rotate(a); labbra(c,0,0,s,(.80,.05,.14),False); c.restore()
def m_biglietti(c,r):
    pieno(c,.62,.44,.26); [(c.set_source_rgba(.40,.26,.14,.35),c.arc(r.uniform(0,W),r.uniform(0,H),r.uniform(1,3),0,2*P),c.fill()) for _ in range(900)]
    N=['Samanta','Deborah','chiamami!','Moira ♥','Ivana','la rossa','Katia B.','Barbara?','quella del tennis','Milena','Wanda','la contessa']
    for i,n in enumerate(N): x,y=92+(i%3)*164,96+(i//3)*176; c.save(); c.translate(x+r.uniform(-8,8),y+r.uniform(-8,8)); c.rotate(r.uniform(-.22,.22)); c.rectangle(-66,-62,136,132); c.set_source_rgba(0,0,0,.25); c.fill(); c.rectangle(-70,-68,136,132); c.set_source_rgb(*[(.98,.90,.42),(.98,.66,.72),(.70,.88,.92),(.96,.94,.88)][i%4]); c.fill(); testo(c,n,-2,4,34,'Permanent Marker',(.12,.12,.30) if i%2 else (.70,.05,.15),larg=116); (labbra(c,20,40,.20,(.80,.05,.14),False) if i%3==1 else None); c.arc(-2,-58,6,0,2*P); c.set_source_rgb(.80,.06,.06); c.fill(); c.restore()
def m_dadi(c,r):
    raggi(c,256,362,24,(.16,.05,.18),(.22,.07,.24)); testo(c,'NOTTE',256,170,130,col=(.99,.80,.36),larg=430); testo(c,'brava',256,250,120,'Pacifico',(.98,.36,.50))
    for x,y,a,n in ((180,440,-.3,5),(334,500,.25,3)):
        c.save(); c.translate(x,y); c.rotate(a); c.rectangle(-72,-72,144,144); c.set_source_rgb(.96,.94,.90); c.fill(); c.set_source_rgb(.78,.05,.10); [(c.arc(u*40,v*40,14,0,2*P),c.fill()) for u,v in {3:((-1,-1),(0,0),(1,1)),5:((-1,-1),(1,-1),(0,0),(-1,1),(1,1))}[n]]; c.restore()
    testo(c,'chi perde offre da bere',256,664,44,'Pacifico',(.99,.80,.36))
def m_foto(c,r):
    pieno(c,.93,.91,.86); F=[(.92,.50,.30),(.30,.50,.62),(.80,.36,.46),(.50,.56,.32)]
    for i in range(4):
        x,y=132+(i%2)*250,170+(i//2)*344; c.save(); c.translate(x,y); c.rotate((-.09,.07,.05,-.08)[i]); c.rectangle(-104,-128,216,272); c.set_source_rgba(0,0,0,.28); c.fill(); c.rectangle(-108,-134,216,272); c.set_source_rgb(.98,.97,.94); c.fill(); c.rectangle(-94,-120,188,196); g=cairo.LinearGradient(0,-120,0,76); g.add_color_stop_rgb(0,*F[i]); g.add_color_stop_rgb(1,*[v*.35 for v in F[i]]); c.set_source(g); c.fill(); c.set_source_rgb(.10,.05,.06)
        for s,q in ((-1,1.0),(1,.92)): c.arc(s*28,-22,20*q,0,2*P); c.fill(); curva(c,[(s*28-34,74),(s*28-30,26),(s*28-10,4),(s*28+10,4),(s*28+30,26),(s*28+34,74)]); c.fill()
        c.arc(34 if i%2 else -20,-36,26,0,2*P); c.fill(); testo(c,('Rimini ’71','Cortina ’72','quella sera…','chi era?')[i],2,118,30,'Permanent Marker',(.15,.13,.25),larg=170); c.restore()
TESSERE=[m_labbra,m_tacco,m_night,m_rampollo,m_auto,m_cocktail,m_miao,m_varieta,m_specchio,m_biglietti,m_dadi,m_foto]
def atlante(nome,T,nc,nr,rug=105):
    A=Image.new('RGB',(W*nc,H*nr)); r=random.Random(5)
    for i,f in enumerate(T):
        s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); f(c,r); s.flush(); a=np.ndarray((H,W,4),'u1',s.get_data())[:,:,2::-1].copy(); g=np.random.default_rng(i).normal(0,3.2,(H,W,1)); a=np.clip(a*.96+6+g,0,255).astype('u1'); A.paste(Image.fromarray(a),((i%nc)*W,(i//nc)*H))
    D=RADICE+f'assets_src/tex/{nome}/'; os.makedirs(D,exist_ok=True); A.save(D+'diff.jpg',quality=93); Image.new('RGB',(64,64),(128,128,255)).save(D+'nor.jpg'); Image.new('L',(64,64),rug).save(D+'rough.jpg'); print(nome,A.size); return A
def leopardo(n=1024,seme=3,fondo=(.80,.55,.27)):
    """manto che si ripete senza giunte"""
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,n,n); c=cairo.Context(s); pieno(c,*fondo); r=random.Random(seme); P_=[]
    for _ in range(9000):
        x,y=r.uniform(0,n),r.uniform(0,n)
        if all(min(abs(x-a),n-abs(x-a))**2+min(abs(y-b),n-abs(y-b))**2>(q+17)**2 for a,b,q in P_): P_.append((x,y,r.uniform(22,36)))
    for x,y,q in P_:
        a=r.uniform(0,6); L=[(a+k*2.09+r.uniform(-.2,.2),r.uniform(.9,1.5)) for k in range(3 if r.random()<.7 else 2)]
        for dx in (-n,0,n):
            for dy in (-n,0,n):
                if not(-60<x+dx<n+60 and -60<y+dy<n+60): continue
                c.save(); c.translate(x+dx,y+dy); c.rotate(a); c.scale(1.15,.92); c.arc(0,0,q*.52,0,2*P); c.set_source_rgb(.56,.31,.11); c.fill(); c.set_source_rgb(.075,.045,.03); c.set_line_width(q*.40); c.set_line_cap(cairo.LINE_CAP_ROUND); [(c.arc(0,0,q*.72,t,t+d),c.stroke()) for t,d in L]; c.restore()
    s.flush(); a=np.ndarray((n,n,4),'u1',s.get_data())[:,:,2::-1].astype('f4').copy(); g=np.random.default_rng(seme); k=np.asarray(Image.fromarray((g.random((n,n))*255).astype('u1')).filter(ImageFilter.GaussianBlur(1.2)),'f4')/255-.5; return Image.fromarray(np.clip(a*(1+k[...,None]*.9),0,255).astype('u1'))
def stoffa(nome,im,rug=190): D=RADICE+f'assets_src/tex/{nome}/'; os.makedirs(D,exist_ok=True); im.save(D+'diff.jpg',quality=93); Image.new('RGB',(64,64),(128,128,255)).save(D+'nor.jpg'); Image.new('L',(64,64),rug).save(D+'rough.jpg'); print(nome,im.size)
if __name__=='__main__':
    stoffa('leopardo',leopardo())
    A=atlante('manifesti_villetta',TESSERE,4,3); A.resize((1024,1086)).save('/tmp/f/man.jpg',quality=88) if os.path.isdir('/tmp/f') else None
