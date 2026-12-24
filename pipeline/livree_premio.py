"""livree che si vincono nel campionato: stesse coordinate di liveries.py (alto, fianco destro, fianco sinistro). Marchi inventati. python livree_premio.py [numeri] -> game/assets/tex/livrea_6..15.jpg"""
from radice import RADICE
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import sys, math, random, numpy as np, cv2
W=2048; FT=RADICE+'assets_src/fonts/'; O=RADICE+'game/assets/tex/'
font=lambda n,s:ImageFont.truetype(FT+n+'.ttf',int(s))
X=lambda y:(y+.140)/.275*W; top=lambda y,x:(X(y),(1-(.52+(x+.060)/.120*.46))*W); side=lambda y,z,l:(X(y),(1-((.26 if l else .01)+(z-.012)/.100*.235))*W)
# metri di ogni punto della foto: U lungo la macchina, V di traverso (alto) o in altezza (fianchi)
px,py=np.meshgrid((np.arange(W)+.5)/W,1-(np.arange(W)+.5)/W); U=px*.275-.140; ALTO=py>.51; SX=(py>.255)&~ALTO; V=np.where(ALTO,(py-.52)/.46*.120-.060,(py-np.where(SX,.26,.01))/.235*.100+.012).astype('f4'); U=U.astype('f4')
R3=lambda c:np.array(c,'f4'); mix=lambda a,b,t:a*(1-t[...,None])+b*t[...,None]; full=lambda c:np.broadcast_to(R3(c),(W,W,3)).copy()
def rum(seme,k,oct=3):
    r=np.random.default_rng(seme); a=np.zeros((W,W),'f4'); p=.5
    for i in range(oct): n=max(2,W//(k>>i or 1)); a+=cv2.resize(r.random((n,n)).astype('f4'),(W,W),interpolation=cv2.INTER_CUBIC)*p; p*=.5
    return a/(1-.5**oct)
def scritta(im,s,f,c,xy,rot=0,flip=False,sx=1,sy=1,orlo=None):
    b=f.getbbox(s,stroke_width=6 if orlo else 0); w,h=b[2]-b[0]+20,b[3]-b[1]+20; t=Image.new('RGBA',(w,h)); ImageDraw.Draw(t).text((10-b[0],10-b[1]),s,font=f,fill=tuple(c)+(255,),stroke_width=6 if orlo else 0,stroke_fill=tuple(orlo or c)+(255,)); t=t.resize((max(1,int(w*sx)),max(1,int(h*sy))),Image.LANCZOS)
    if flip: t=t.transpose(Image.FLIP_LEFT_RIGHT)
    t=t.rotate(rot,expand=True,resample=Image.BICUBIC); im.paste(t,(int(xy[0]-t.width/2),int(xy[1]-t.height/2)),t)
# ---------------------------------------------------------------- i disegni
def tovaglia():
    q=lambda v:((np.floor(v/.0072)%2)>0).astype('f4'); t=(q(U+.003)+q(V+.0036))/2; tr=.5+.5*np.sin(U*2*math.pi/.0009)*np.sin(V*2*math.pi/.0009); a=mix(full((244,240,230)),R3((186,24,28)),t); a=a*(.94+.06*tr[...,None]); return a
def champagne():
    g=np.clip((V-.012)/.075,0,1); a=mix(full((214,160,62)),R3((248,236,206)),np.where(ALTO,.62,g)); im=Image.fromarray(a.clip(0,255).astype('u1')); d=ImageDraw.Draw(im,'RGBA'); r=random.Random(5)
    for _ in range(620):
        y=r.uniform(-.14,.135); l=r.random(); c=top(y,r.uniform(-.06,.06)) if l<.45 else side(y,.012+.095*r.random()**1.5,r.random()<.5); k=r.choice((5,7,9,12,16,23))*(1.2 if l<.45 else 1); d.ellipse([c[0]-k,c[1]-k,c[0]+k,c[1]+k],fill=(255,250,232,70),outline=(255,252,240,215),width=max(2,int(k/5))); d.ellipse([c[0]-k*.5,c[1]-k*.55,c[0]-k*.1,c[1]-k*.15],fill=(255,255,255,235))
    for l in(0,1): d.polygon([side(.13,.012,l),side(.13,.0235,l),side(-.14,.0300,l),side(-.14,.012,l)],fill=(34,26,20,255)); d.line([side(.13,.0250,l),side(-.14,.0315,l)],fill=(214,160,62,255),width=9)
    return np.asarray(im).astype('f4')
def girasole():
    im=Image.fromarray(mix(full((38,84,44)),R3((22,58,34)),rum(3,300)).astype('u1')); d=ImageDraw.Draw(im); r=random.Random(8)
    def fiore(c,k):
        for giro,(n,q,col) in enumerate(((19,1.0,(222,142,8)),(17,.86,(250,190,22)))):
            for i in range(n):
                a=2*math.pi*i/n+giro*.17+r.uniform(-.05,.05); L=k*q*r.uniform(.93,1.05); w=k*.17; ca,sa=math.cos(a),math.sin(a); P=[(.30*k,-w*.55),(.62*L,-w),(L,0),(.62*L,w),(.30*k,w*.55)]; d.polygon([(c[0]+x*ca-y*sa,c[1]+x*sa+y*ca) for x,y in P],fill=col,outline=(178,104,6))
        d.ellipse([c[0]-k*.42,c[1]-k*.42,c[0]+k*.42,c[1]+k*.42],fill=(66,36,16))
        for i in range(150): a=i*2.39996; q=k*.40*math.sqrt(i/150); e=max(2,k*.022); d.ellipse([c[0]+q*math.cos(a)-e,c[1]+q*math.sin(a)-e,c[0]+q*math.cos(a)+e,c[1]+q*math.sin(a)+e],fill=(128,78,28) if i%3 else (38,20,10))
    for c,k in ((top(.105,-.012),190),(top(.055,.040),150),(top(.050,-.050),150),(top(-.075,.046),170),(top(-.070,-.046),170),(top(.118,.045),130)): fiore(c,k)
    for l in(0,1): [fiore(side(y,z,l),k) for y,z,k in ((.098,.026,165),(-.062,.034,190),(-.118,.050,150),(.055,.020,95),(-.020,.016,90),(.128,.040,90))]
    return np.asarray(im).astype('f4')
def segnaletica():
    t=((U*1.0+np.where(ALTO,np.abs(V),V*.9))/.021)%1; a=np.where((t<.5)[...,None],R3((238,106,14)),R3((28,27,27))); g=rum(12,60,4); a=mix(a.astype('f4'),R3((150,146,138)),(g>.70).astype('f4')*.75); return a
def progetto():
    a=mix(full((22,66,132)),R3((34,84,156)),rum(9,420)); l=lambda v,p,s:(np.abs((v/p+.5)%1-.5)*p<s).astype('f4'); a=mix(a,R3((120,164,214)),np.maximum(l(U,.004,.00010),l(V,.004,.00010))*.45); a=mix(a,R3((170,200,234)),np.maximum(l(U,.020,.00018),l(V,.020,.00018))*.6); im=Image.fromarray(a.clip(0,255).astype('u1')); d=ImageDraw.Draw(im); B=(232,240,250); f=font('PermanentMarker-Regular',52) if False else font('BarlowCondensed-SemiBold',54)
    def quota(p,q,s,rot=0,fl=False): d.line([p,q],fill=B,width=4); [d.line([(c[0]-13,c[1]+13),(c[0]+13,c[1]-13)],fill=B,width=5) for c in(p,q)]; scritta(im,s,f,B,((p[0]+q[0])/2,(p[1]+q[1])/2-34),rot,fl)
    for x0,y0,x1,y1 in ((.066,-.052,.128,.052),(-.070,-.052,-.030,.052)): d.rectangle([*top(x0,y1),*top(x1,y0)],outline=B,width=9)
    d.line([top(.096,-.052),top(.096,.018)],fill=B,width=9); d.arc([*top(.066,.052),*top(.110,.008)],0,90,fill=B,width=4); quota(top(.128,.056),top(.066,.056),'6200'); quota(top(-.030,-.056),top(-.070,-.056),'4000')
    for l in(0,1): quota(side(-.128,.018,l),side(.120,.018,l),'1:10'if l else '26,8 cm',0,bool(l)); d.line([side(.086,.034,l),side(.086,.052,l)],fill=B,width=4); d.ellipse([side(.086,0,l)[0]-60,side(0,.040,l)[1]-60,side(.086,0,l)[0]+60,side(0,.040,l)[1]+60],outline=B,width=5)
    return np.asarray(im).astype('f4')
def fiocco():
    # maglia: ogni punto e una V di lana; il disegno e una griglia di quadretti
    p=.0024; i=np.floor(U/p).astype(int); j=np.floor(V/p).astype(int); F=["....#.#....","..#..#..#..","...#.#.#...","#...###...#",".#.##.##.#.","..###.###..",".#.##.##.#.","#...###...#","...#.#.#...","..#..#..#..","....#.#...."]; M=np.array([[c=='#' for c in r] for r in F]); per=16; ii=i%per; jj=(j+5)%per; b=np.zeros((W,W),bool); ok=(ii<11)&(jj<11); b[ok]=M[jj[ok],ii[ok]]; b|=(jj==12)&(ii%2==0); b|=(jj==14)&(ii%4<2); fu=(U/p)%1; fv=(V/p)%1; v=np.abs(((fv-np.abs(fu-.5)*1.1)*2)%1-.5)*2; bordo=np.clip(np.abs(fu-.5)*6,0,1); lana=.62+.38*np.sqrt(np.clip(v,0,1))*(.6+.4*bordo); a=np.where(b[...,None],R3((242,238,228)),R3((168,26,30))).astype('f4'); return a*lana[...,None]*(.90+.18*rum(4,30)[...,None])
def abete():
    a=full((20,70,42)); s=lambda v,c,w,p=.034:(np.abs(((v-c)/p+.5)%1-.5)*p<w).astype('f4')
    for v in (U,V): a=mix(a,R3((10,34,30)),s(v,0,.0052)*.62)
    for v in (U,V): a=mix(a,R3((176,28,30)),s(v,.0100,.0013)*.66); a=mix(a,R3((236,196,70)),s(v,.0170,.00045)*.85); a=mix(a,R3((236,232,220)),s(v,-.0100,.0004)*.7)
    tw=(.93+.07*np.sin((U+V)*2*math.pi/.0011)); return a*tw[...,None]
def zucca():
    c=np.abs(np.sin(U/.034*math.pi)) if True else 0; a=mix(full((176,66,6)),R3((244,128,18)),np.clip(c**.6,0,1)); a=a*(.90+.16*rum(6,90)[...,None]); im=Image.fromarray(a.clip(0,255).astype('u1')); d=ImageDraw.Draw(im); N=(18,12,8); G=(255,206,70)
    for l in(0,1):
        z=lambda P,c:d.polygon([side(y,k,l) for y,k in P],fill=c); dn=[(.126,.030),(.112,.0215),(.104,.0265),(.094,.0165),(.084,.0235),(.074,.0155),(.062,.0225),(.050,.0190),(.060,.0290),(.072,.0265),(.084,.0325),(.096,.0290),(.108,.0350),(.118,.0325)]; z(dn,N); z([(.104,.0400),(.088,.0400),(.095,.0510)],N)
    for s in(-1,1): d.polygon([top(.108,s*.012),top(.084,s*.016),top(.092,s*.036)],fill=N)
    d.polygon([top(-.060,-.030),top(-.060,.030),top(-.078,0)],fill=(40,96,34)); return np.asarray(im).astype('f4')
def ragnatela():
    im=Image.fromarray(mix(full((16,16,19)),R3((34,33,38)),rum(2,240)).astype('u1')); d=ImageDraw.Draw(im); C=(206,210,216)
    def tela(c,R,a0,a1,n=9,g=7):
        A=[a0+(a1-a0)*i/n for i in range(n+1)]; r=random.Random(int(c[0])); K=[R*r.uniform(.9,1.05) for _ in A]
        for a,k in zip(A,K): d.line([c,(c[0]+k*math.cos(a),c[1]+k*math.sin(a))],fill=C,width=5)
        for j in range(1,g+1):
            q=(j/g)**1.25*.96
            for (a,k),(b,m) in zip(zip(A,K),zip(A[1:],K[1:])): P=[]; [P.append((c[0]+((1-t)*k*math.cos(a)+t*m*math.cos(b))*q*(1-.13*math.sin(math.pi*t)),c[1]+((1-t)*k*math.sin(a)+t*m*math.sin(b))*q*(1-.13*math.sin(math.pi*t)))) for t in (0,.2,.4,.6,.8,1)]; d.line(P,fill=C,width=4,joint='curve')
    tela(top(.130,0),700,-math.pi*1.35,-math.pi*.65+0,11,8) if False else tela(top(.132,0),640,math.pi*.62,math.pi*1.38,11,8); tela(top(-.088,.058),520,-.1,math.pi*.52,8,7); tela(top(-.088,-.058),520,-math.pi*.52,.1,8,7)
    for l in(0,1): tela(side(-.135,.090,l),900,.02,math.pi*.36,8,8); tela(side(.128,.014,l),430,-math.pi*.98,-math.pi*.62,6,6)
    for l in(0,1):
        c=side(.020,.024,l); d.line([(c[0],side(0,.050,l)[1]),c],fill=C,width=3); d.ellipse([c[0]-26,c[1]-20,c[0]+26,c[1]+30],fill=(150,20,24)); d.ellipse([c[0]-14,c[1]-38,c[0]+14,c[1]-14],fill=(150,20,24)); [d.line([(c[0],c[1]-6),(c[0]+s*52,c[1]-34+22*k),(c[0]+s*66,c[1]-4+26*k)],fill=(170,30,32),width=5,joint='curve') for s in(-1,1) for k in range(4)]
    return np.asarray(im).astype('f4')
def mezzanotte():
    g=np.where(ALTO,.35,np.clip((V-.012)/.08,0,1)).astype('f4'); a=mix(full((74,34,116)),R3((12,18,52)),g); r=np.random.default_rng(7); im=Image.fromarray(a.clip(0,255).astype('u1')); d=ImageDraw.Draw(im)
    for _ in range(900): x,y=r.random()*W,r.random()*W; k=r.choice([1.5,2,2,3,4.5]); d.ellipse([x-k,y-k,x+k,y+k],fill=(236,232,206) if k<4 else (255,240,170))
    def luna(c,k): d.ellipse([c[0]-k,c[1]-k,c[0]+k,c[1]+k],fill=(246,232,176)); [d.ellipse([c[0]+x*k-q*k,c[1]+y*k-q*k,c[0]+x*k+q*k,c[1]+y*k+q*k],fill=(222,204,142)) for x,y,q in((-.35,-.2,.2),(.3,.3,.26),(.25,-.45,.13),(-.2,.5,.12))]
    def pip(c,k,s=1): P=[(-1,-.05),(-.72,-.42),(-.40,-.18),(-.16,-.20),(-.12,-.44),(-.04,-.28),(.04,-.28),(.12,-.44),(.16,-.20),(.40,-.18),(.72,-.42),(1,-.05),(.70,.02),(.52,.24),(.28,.10),(0,.42),(-.28,.10),(-.52,.24),(-.70,.02)]; d.polygon([(c[0]+x*k*s,c[1]+y*k) for x,y in P],fill=(8,8,14))
    luna(top(.100,.018),150); pip(top(.108,-.006),120); pip(top(.075,-.040),80); pip(top(-.072,.040),90)
    for l in(0,1): luna(side(-.066,.040,l),112); pip(side(-.052,.036,l),90); pip(side(.092,.040,l),105); pip(side(.118,.026,l),62); pip(side(-.020,.022,l),58)
    for l in(0,1): d.polygon([side(.13,.012,l)]+[side(.13-.0068*i,.0150+.0050*(abs(math.sin(i*2.7+1))+.8*(i%5==0)),l) for i in range(41)]+[side(-.14,.012,l)],fill=(8,8,14))
    return np.asarray(im).astype('f4')
# n: (disegno, nome, numero, alettone, scritta alettone, colore del nome sul fianco, carattere, dimensione)
L={6:(tovaglia,'TOVAGLIA','3',(186,24,28),(244,240,230),None,'Pacifico-Regular',84),7:(champagne,'Champagne','75',(34,26,20),(230,184,92),(236,196,110),'Pacifico-Regular',80),8:(girasole,'GIRASOLE','18',(250,190,22),(38,84,44),None,'BarlowCondensed-ExtraBoldItalic',84),9:(segnaletica,'SEGNALETICA','50',(28,27,27),(238,106,14),None,'BarlowCondensed-ExtraBoldItalic',84),10:(progetto,'PROGETTO','2',(232,240,250),(22,66,132),None,'BarlowCondensed-SemiBold',80),11:(fiocco,'FIOCCO','25',(242,238,228),(168,26,30),None,'BarlowCondensed-ExtraBoldItalic',84),12:(abete,'ABETE','24',(176,28,30),(240,236,220),None,'BarlowCondensed-ExtraBoldItalic',84),13:(zucca,'ZUCCA','31',(18,12,8),(250,150,30),None,'BowlbyOne-Regular',56),14:(ragnatela,'RAGNATELA','13',(150,20,24),(226,228,232),None,'BarlowCondensed-ExtraBoldItalic',84),15:(mezzanotte,'MEZZANOTTE','0',(246,232,176),(30,22,70),None,'BarlowCondensed-ExtraBoldItalic',84)}
def fai(n):
    f,nome,num,wc,wt,cn,fn,fs=L[n]; im=Image.fromarray(f().clip(0,255).astype('u1')); d=ImageDraw.Draw(im); w=(246,243,236); dark=(24,24,28); glass=(10,11,13)
    d.rectangle([*top(-.14,.0600),*top(-.0905,-.0600)],fill=wc); scritta(im,nome.upper(),font('BarlowCondensed-ExtraBoldItalic',150),wt,top(-.1125,0),-90,True,sx=min(1.35,5.6/len(nome)*1.6),sy=1.15)
    for l in(0,1): d.rectangle([*side(-.14,.112,l),*side(-.0880,.0775,l)],fill=wc); scritta(im,num,font('BarlowCondensed-ExtraBoldItalic',120),wt,side(-.1125,.0930,l),0,bool(l))
    def vetro(P,m=7): d.line([tuple(p) for p in P]+[tuple(P[0]),tuple(P[1])],fill=(30,30,32),width=m*2,joint='curve'); d.polygon([tuple(p) for p in P],fill=glass)
    vetro([top(.0525,-.0185),top(.0560,0),top(.0525,.0185),top(.0235,.0168),top(.0245,0),top(.0235,-.0168)]); vetro([top(-.0270,-.0150),top(-.0270,.0150),top(-.0445,.0145),top(-.0465,0),top(-.0445,-.0145)])
    for l in(0,1): vetro([side(.0440,.0555,l),side(.0215,.0755,l),side(.0045,.0800,l),side(.0045,.0590,l),side(.0100,.0570,l)]); vetro([side(.0005,.0590,l),side(.0005,.0800,l),side(-.0235,.0785,l),side(-.0385,.0660,l),side(-.0360,.0600,l)])
    def targa(c,rx,ry): d.ellipse([c[0]-rx,c[1]-ry,c[0]+rx,c[1]+ry],fill=w,outline=dark,width=5)
    c=top(-.0020,0); targa(c,92,150); scritta(im,num,font('BarlowCondensed-ExtraBoldItalic',190),dark,c,-90,True,sx=1.1 if len(num)<2 else .92)
    for l in(0,1):
        c=side(-.0140,.0385,l); d.rounded_rectangle([c[0]-118,c[1]-66,c[0]+118,c[1]+66],14,fill=w,outline=dark,width=5); scritta(im,num,font('BarlowCondensed-ExtraBoldItalic',150),dark,c,0,bool(l))
        scritta(im,nome,font(fn,fs),cn or w,side(.0430,.0318,l),0,bool(l),sx=min(1,8.5/len(nome)),orlo=None if cn else dark)
        for s,yy,zz,q in (('GOMMOSA',-.062,.0215,40),('ZEROSEI',.090,.0205,38)): scritta(im,s,font('BarlowCondensed-Bold',q),w,side(yy,zz,l),0,bool(l),orlo=dark)
    ln=(20,20,22)
    for y in(.0640,-.0520): d.line([top(y,-.06),top(y,.06)],fill=ln,width=4); [d.line([side(y,.012,l),side(y,.112 if y>0 else .075,l)],fill=ln,width=4) for l in(0,1)]
    for l in(0,1): d.line([side(.0030,.018,l),side(.0030,.058,l),side(-.0375,.059,l),side(-.0330,.018,l)],fill=ln,width=4)
    for y in(.0610,-.0490): [d.ellipse([a-6,b-6,a+6,b+6],fill=(150,150,152)) for a,b in(top(y,x) for x in(-.024,-.014,.014,.024))]
    a=np.asarray(im.resize((1024,1024),Image.LANCZOS),'f4'); r=np.random.default_rng(n); q=cv2.GaussianBlur(cv2.resize(r.random((128,128)).astype('f4'),(1024,1024),interpolation=cv2.INTER_CUBIC),(0,0),3); yy=np.linspace(1,0,1024)[:,None]; zz=np.where(yy<.25,(yy-.01)/.235,np.where(yy<.51,(yy-.26)/.235,1)); s=np.clip(1-(zz-.03)/.16,0,1)*np.clip(q*2.2-.5,0,1)*.45; a=a*(1-s[...,None])+R3((92,78,62))*s[...,None]; Image.fromarray(a.clip(0,255).astype('u1')).save(f'{O}livrea_{n}.jpg',quality=88); print(n,nome,flush=True)
for n in ([int(v) for v in sys.argv[1:]] or L): fai(n)
