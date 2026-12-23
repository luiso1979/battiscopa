"""carrozzerie dipinte: vista dall'alto e dai due lati. Marchi inventati. -> game/assets/tex/livree_N.jpg"""
from radice import RADICE
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random, math, numpy as np
W=2048; F=RADICE+'assets_src/fonts/'; O=RADICE+'game/assets/tex/'
TEAM=[('SALOTTO','7',(196,22,20),(240,236,226),(24,24,28),'RacingSansOne-Regular'),('MOKA','12',(12,74,104),(236,226,200),(226,96,22),'BarlowCondensed-ExtraBoldItalic'),('BATTISCOPA','4',(244,180,8),(26,26,28),(240,238,230),'BarlowCondensed-ExtraBoldItalic'),('PANTOFOLA','23',(18,104,58),(238,234,220),(236,186,30),'Pacifico-Regular'),('TELECOMANDO','88',(232,84,12),(38,42,50),(236,234,228),'BarlowCondensed-ExtraBoldItalic'),('LATTE PIU','1',(236,238,238),(26,110,196),(212,34,40),'BowlbyOne-Regular')]
def font(n,s): return ImageFont.truetype(F+n+'.ttf',int(s))
X=lambda y:(y+.140)/.275*W
top=lambda y,x:(X(y),(1-(.52+(x+.060)/.120*.46))*W)
side=lambda y,z,l:(X(y),(1-((.26 if l else .01)+(z-.012)/.100*.235))*W)
def text(im,s,f,c,xy,rot=0,stroke=None,flip=False,sx=1,sy=1):
    b=f.getbbox(s,stroke_width=6 if stroke else 0); w,h=b[2]-b[0]+20,b[3]-b[1]+20; t=Image.new('RGBA',(w,h)); ImageDraw.Draw(t).text((10-b[0],10-b[1]),s,font=f,fill=c+(255,),stroke_width=6 if stroke else 0,stroke_fill=(stroke or c)+(255,)); t=t.resize((max(1,int(w*sx)),max(1,int(h*sy))),Image.LANCZOS)
    if flip: t=t.transpose(Image.FLIP_LEFT_RIGHT)
    t=t.rotate(rot,expand=True,resample=Image.BICUBIC); im.paste(t,(int(xy[0]-t.width/2),int(xy[1]-t.height/2)),t)
for n,(name,num,A,B_,C_,fn) in enumerate(TEAM):
    r=random.Random(n+3); im=Image.new('RGB',(W,W),A); d=ImageDraw.Draw(im); glass=(10,11,13)
    P=lambda pts,c: d.polygon([tuple(p) for p in pts],fill=c)
    # fasce: stesse quote y sulle tre viste, cosi combaciano sugli spigoli
    if n in (0,5): 
        for s in(-1,1): P([top(.13,s*.0025),top(.13,s*.0085),top(-.14,s*.0085),top(-.14,s*.0025)],B_)
        for l in(0,1): P([side(.13,.012,l),side(.13,.030,l),side(.01,.036,l),side(-.14,.052,l),side(-.14,.012,l)],B_); P([side(.13,.0305,l),side(.13,.0325,l),side(.01,.0385,l),side(-.14,.0545,l),side(-.14,.0525,l),side(.01,.0365,l)],C_)
    elif n==1:
        P([top(-.030,-.07),top(-.055,.07),top(-.14,.07),top(-.14,-.07)],B_); P([top(.060,-.07),top(.045,.07),top(.036,.07),top(.051,-.07)],C_)
        for l in(0,1): q=-.030 if l else -.055; k=.060 if l else .045; P([side(q,.012,l),side(q,.112,l),side(-.14,.112,l),side(-.14,.012,l)],B_); P([side(k,.012,l),side(k,.112,l),side(k-.009,.112,l),side(k-.009,.012,l)],C_)
    elif n==2:
        for i in range(-3,9):
            a=.120-i*.034; P([top(a,0),top(a-.024,.07),top(a-.041,.07),top(a-.017,0)],B_); P([top(a,0),top(a-.024,-.07),top(a-.041,-.07),top(a-.017,0)],B_)
        for l in(0,1): P([side(.13,.012,l),side(.13,.027,l),side(-.14,.040,l),side(-.14,.012,l)],B_)
    elif n==3:
        for s in(-1,1): P([top(.13,s*.0135),top(.13,s*.0185),top(-.14,s*.0185),top(-.14,s*.0135)],B_); P([top(.13,s*.0200),top(.13,s*.0215),top(-.14,s*.0215),top(-.14,s*.0200)],C_)
        for l in(0,1): d.rectangle([*side(-.14,.112,l),*side(.13,.046,l)],fill=A); P([side(.13,.036,l),side(.13,.0395,l),side(-.14,.0395,l),side(-.14,.036,l)],B_); P([side(.13,.0335,l),side(.13,.0348,l),side(-.14,.0348,l),side(-.14,.0335,l)],C_)
    elif n==4:
        P([top(.13,-.07),top(.13,.07),top(.070,.07),top(.088,0),top(.070,-.07)],B_); P([top(-.050,-.07),top(-.050,.07),top(-.14,.07),top(-.14,-.07)],B_)
        for l in(0,1): P([side(.13,.012,l),side(.13,.112,l),side(.070,.112,l),side(.050,.012,l)],B_); P([side(-.050,.112,l),side(-.030,.012,l),side(-.14,.012,l),side(-.14,.112,l)],B_)
    # alettone
    wc={0:B_,2:(250,196,24)}.get(n,C_); d.rectangle([*top(-.14,.0600),*top(-.0905,-.0600)],fill=wc); text(im,name,font('BarlowCondensed-ExtraBoldItalic',150),{0:A,1:(240,238,230),2:(26,26,28),4:(30,32,38)}.get(n,B_),top(-.1125,0),-90,flip=True,sx=min(1.35,5.6/len(name)*1.6),sy=1.15)
    for l in(0,1): d.rectangle([*side(-.14,.112,l),*side(-.0880,.0775,l)],fill=wc); text(im,num,font('BarlowCondensed-ExtraBoldItalic',120),(240,238,230) if sum(wc)<500 else (24,24,28),side(-.1125,.0930,l),0,flip=bool(l))
    # vetri verniciati con cornice
    def glasspoly(pts,m=7):
        d.line([tuple(p) for p in pts]+[tuple(pts[0]),tuple(pts[1])],fill=(30,30,32),width=m*2,joint='curve'); P(pts,glass)
    glasspoly([top(.0525,-.0185),top(.0560,0),top(.0525,.0185),top(.0235,.0168),top(.0245,0),top(.0235,-.0168)]); glasspoly([top(-.0270,-.0150),top(-.0270,.0150),top(-.0445,.0145),top(-.0465,0),top(-.0445,-.0145)])
    for l in(0,1):
        glasspoly([side(.0440,.0555,l),side(.0215,.0755,l),side(.0045,.0800,l),side(.0045,.0590,l),side(.0100,.0570,l)]); glasspoly([side(.0005,.0590,l),side(.0005,.0800,l),side(-.0235,.0785,l),side(-.0385,.0660,l),side(-.0360,.0600,l)])
    # numeri e nomi
    dark=(24,24,28); w=(244,242,236)
    def plate(c,rx,ry): d.ellipse([c[0]-rx,c[1]-ry,c[0]+rx,c[1]+ry],fill=w,outline=dark,width=5)
    nf=font('BarlowCondensed-ExtraBoldItalic',190); c=top(-.0020,0); plate(c,92,150); text(im,num,nf,dark,c,-90,flip=True,sy=1.0,sx=1.1 if len(num)<2 else .92); c=top(.0800,0); text(im,num,font('BarlowCondensed-ExtraBoldItalic',150),w if n not in(5,2) else dark,c,-90,flip=True,stroke=dark if n not in(5,2) else w)
    for l in(0,1):
        c=side(-.0140,.0385,l); d.rounded_rectangle([c[0]-118,c[1]-66,c[0]+118,c[1]+66],14,fill=w,outline=dark,width=5); text(im,num,font('BarlowCondensed-ExtraBoldItalic',150),dark,c,0,flip=bool(l))
        ink=w if (n in(1,3,4)) else dark; ink=dark if n in(5,) else (w if n in(2,) else ink); ink=dark if n==0 else ink; text(im,name,font(fn,78 if fn!='BowlbyOne-Regular' else 58),ink,side(.0430,.0318,l),0,flip=bool(l),sx=min(1,8.5/len(name)))
        for (s,yy,zz,q) in (('GOMMOSA',-.062,.0330,44),('PILA 9V',-.076,.0440,40),('ZEROSEI',.088,.0345,40)): text(im,s,font('BarlowCondensed-Bold',q),w if n in(3,4,2) else (dark if n in(0,5,1) else w),side(yy,zz,l),0,flip=bool(l))
    # linee dei pannelli, rivetti, bordo sporco
    ln=tuple(int(v*.42) for v in A)
    for y in(.0640,-.0520): d.line([top(y,-.06),top(y,.06)],fill=ln,width=4); [d.line([side(y,.012,l),side(y,.112 if y>0 else .075,l)],fill=ln,width=4) for l in(0,1)]
    for l in(0,1): d.line([side(.0030,.018,l),side(.0030,.058,l),side(-.0375,.059,l),side(-.0330,.018,l)],fill=ln,width=4)
    for y in(.0610,-.0490): [d.ellipse([a-6,b-6,a+6,b+6],fill=(150,150,152)) for a,b in(top(y,x) for x in(-.024,-.014,.014,.024))]
    a=np.asarray(im.resize((1024,1024),Image.LANCZOS),'f4'); rng=np.random.default_rng(n); q=cv=np.asarray(Image.fromarray((rng.random((128,128))*255).astype('u1')).resize((1024,1024),Image.BICUBIC).filter(ImageFilter.GaussianBlur(3)),'f4')/255
    yy=np.linspace(1,0,1024)[:,None]; zz=np.where(yy<.25,(yy-.01)/.235,np.where(yy<.51,(yy-.26)/.235,1)); dirt=np.clip(1-(zz-.03)/.16,0,1)*np.clip(q*2.2-.5,0,1)*.55; a=a*(1-dirt[...,None])+np.array([92,78,62])*dirt[...,None]; Image.fromarray(np.clip(a,0,255).astype('u1')).save(f'{O}livrea_{n}.jpg',quality=90)
    if n<6: im.resize((512,512)).save(RADICE+f'work/liv{n}.png')
