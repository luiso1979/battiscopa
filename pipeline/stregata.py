"""foto fatte apposta per la villa stregata: carte da parati macchiate e strappate, ritratti di antenati senza volto. -> assets_src/tex/<nome>. python stregata.py"""
from radice import RADICE
import numpy as np, cv2, cairo, math
from natale import scrivi, rumore, rilievo
S_=RADICE+'assets_src/tex/'; R=np.random.default_rng(13)
leggi=lambda n,s:cv2.resize(cv2.imread(f'{S_}{n}/diff.jpg'),(s,s),interpolation=cv2.INTER_AREA)[:,:,::-1].astype('f4')
def tondo(h,w,s,r=R):
    """rumore che si ripete senza cuciture"""
    a=r.random((max(2,h//s),max(2,w//s))).astype('f4'); a=np.pad(a,2,mode='wrap'); k=cv2.resize(a,(a.shape[1]*w//(a.shape[1]-4),a.shape[0]*h//(a.shape[0]-4)),interpolation=cv2.INTER_CUBIC); y,x=round(2*h/(a.shape[0]-4)),round(2*w/(a.shape[1]-4)); return cv2.resize(k[y:y+h,x:x+w],(w,h))
def parati(n,scuro,chiaro,seme):
    """damasco sbiadito con aloni di umido, giunte dei teli e strappi che scoprono l'intonaco"""
    S=2048; r=np.random.default_rng(seme); d=leggi('floral_jacquard',S//4).mean(2); d=(d-d.min())/(d.max()-d.min()); d=np.clip((d-.25)*2.2,0,1); d=np.tile(d,(4,4)); c=np.array(scuro,'f4')*(1-d[...,None])+np.array(chiaro,'f4')*d[...,None]
    al=.55*tondo(S,S,512,r)+.30*tondo(S,S,160,r)+.15*tondo(S,S,40,r); y,x=np.mgrid[0:S,0:S].astype('f4'); col=np.clip((tondo(S,S,64,r)*.6+tondo(S,S,18,r)*.4-.45)*3,0,1); cola=cv2.GaussianBlur(np.maximum.accumulate(np.where(r.random((S,S))>.99994,1.,0.),axis=0).astype('f4')*np.exp(-((y%700)/500)),(0,0),5); um=np.clip((al-.50)*3.4,0,1); bordo=np.exp(-((al-.52)/.012)**2); c=c*(1-.45*um[...,None])*(1-.38*bordo[...,None])*(1-.35*np.clip(cola*4,0,1)[...,None]); c=c+(np.array((104,92,66),'f4')*.5-c*.25)*(um*.30)[...,None]
    giunta=np.minimum(x%683,683-x%683); c*=(1-.55*np.exp(-(giunta/1.6)**2))[...,None]; st=.62*tondo(S,S,220,r)+.25*tondo(S,S,60,r)+.13*tondo(S,S,14,r)+.10*np.exp(-(giunta/60)**2); m=np.clip((st-.735)*60,0,1); orlo=np.clip((st-.712)*45,0,1)*(1-m); I=leggi('worn_plaster_wall',S); I=I/I.mean()*np.array((142,128,104),'f4'); c=c*(1-orlo[...,None])+np.array((176,158,122),'f4')*orlo[...,None]; c=c*(1-m[...,None])+I*.78*m[...,None]; c*=.90+.20*tondo(S,S,5,r)[...,None]; z=cv2.GaussianBlur((1-m)*2.2+d*.25,(0,0),1.2); scrivi(n,c,np.clip(.72+.16*um+.12*m-.10*d,0,1),rilievo(z.astype('f4'),1.1))
def ritratti():
    """otto quadri scuri: busti in posa, il viso e solo un'ombra"""
    W,H=512,640; A=np.zeros((2*H,4*W,3),'f4'); r=np.random.default_rng(4); P=[((38,30,22),(24,20,26),0,'jabot'),((30,36,30),(58,16,18),1,'collana'),((44,32,20),(18,22,20),2,'papillon'),((26,28,36),(36,30,24),0,'gorgiera'),((40,26,24),(16,18,28),1,'jabot'),((32,34,24),(44,34,20),3,'papillon'),((28,24,30),(20,34,30),1,'collana'),((36,30,26),(26,14,20),3,'gorgiera')]
    for i,(fondo,abito,capelli,collo) in enumerate(P):
        s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s); q=lambda k,f=1:[min(1,v/255*f) for v in k][::1]; g=cairo.RadialGradient(W*.42,H*.36,20,W*.5,H*.5,H*.75); g.add_color_stop_rgb(0,*q(fondo,2.6)); g.add_color_stop_rgb(1,*q(fondo,.5)); c.set_source(g); c.paint(); cx=W*(.5+.03*math.sin(i*2)); y0=H*.60
        c.move_to(-10,H+10); c.curve_to(W*.02,H*.80,W*.10,H*.70,cx-70,y0); c.line_to(cx+70,y0); c.curve_to(W*.90,H*.70,W*.98,H*.80,W+10,H+10); c.close_path(); g=cairo.LinearGradient(0,y0,W,H); g.add_color_stop_rgb(0,*q(abito,2.4)); g.add_color_stop_rgb(1,*q(abito,.7)); c.set_source(g); c.fill()
        c.set_source_rgb(*q((86,66,48),.9)); c.rectangle(cx-30,y0-60,60,74); c.fill() # collo
        c.save(); c.translate(cx,H*.385); c.scale(1,1.30)
        if capelli in(1,3): c.set_source_rgb(*q((30,22,16))); c.arc(0,-6,96 if capelli==1 else 86,0,6.3); c.fill()
        g=cairo.RadialGradient(-18,-10,5,0,0,74); g.add_color_stop_rgb(0,*q((112,86,62))); g.add_color_stop_rgb(1,*q((58,42,30))); c.set_source(g); c.arc(0,0,68,0,6.3); c.fill(); c.set_source_rgb(*q((34,26,18) if capelli!=3 else (120,112,100))); c.arc(0,-20,74,3.05,6.38); c.curve_to(50,-46,-30,-60,-74,-14); c.fill(); c.restore()
        if capelli==2: c.set_source_rgb(*q((14,13,14))); c.rectangle(cx-108,H*.262,216,14); c.fill(); c.rectangle(cx-66,H*.12,132,H*.145); c.fill()
        c.set_source_rgb(*q((196,186,162)))
        if collo=='gorgiera': [ (c.arc(cx+88*math.cos(a),y0+4+20*math.sin(a),15,0,6.3),c.fill()) for a in np.linspace(0,6.28,26)]
        elif collo=='jabot': c.move_to(cx-34,y0-8); c.line_to(cx+34,y0-8); c.curve_to(cx+30,y0+70,cx+10,y0+110,cx,y0+140); c.curve_to(cx-10,y0+110,cx-30,y0+70,cx-34,y0-8); c.fill()
        elif collo=='papillon': [(c.move_to(cx,y0+6),c.line_to(cx+k*44,y0-14),c.line_to(cx+k*44,y0+28),c.close_path(),c.fill()) for k in (-1,1)]
        else: [(c.arc(cx+62*math.cos(a),y0-6+44*math.sin(a),5.5,0,6.3),c.fill()) for a in np.linspace(.1,3.04,15)]
        a=np.ndarray((H,W,4),np.uint8,s.get_data())[:,:,:3].astype('f4').copy() # i colori sono gia dati in ordine b,g,r da cairo
        a=a[:,:,::-1].copy(); y,x=np.mgrid[0:H,0:W].astype('f4'); w=np.exp(-(((x-cx)/50)**2+((y-H*.395)/66)**2)**2)[...,None]; o=cv2.GaussianBlur(a,(0,0),16); a=a*(1-w)+(o*.16+np.array(fondo)*.10)*w # il volto e una macchia
        dx,dy=(rumore(H,W,26,r)-.5)*12+(rumore(H,W,7,r)-.5)*5,(rumore(H,W,26,r)-.5)*12+(rumore(H,W,7,r)-.5)*5; a=cv2.remap(a.astype('f4'),x+dx.astype('f4'),y+dy.astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); a=cv2.bilateralFilter(a.astype('f4'),7,30,5); k=leggi('worn_cracked_plaster',H)[:H,:W].mean(2); k=k/k.mean(); a=a*(.72+.28*np.clip(k,0,1.5))[...,None]*(.85+.3*rumore(H,W,90,r))[...,None]*np.array((1.06,.98,.80)); A[(i//4)*H:(i//4+1)*H,(i%4)*W:(i%4+1)*W]=a
    scrivi('ritratti',A,.38,rilievo(A.mean(2).astype('f4')/40,.5))
def libri():
    """le stesse copertine dell'appartamento, con cent'anni di polvere"""
    a=cv2.imread(RADICE+'build/books.jpg')[:,:,::-1].astype('f4')/255; g=a.mean(2,keepdims=True); a=(g+(a-g)*.55)*np.array((.52,.41,.28)); a=np.power(np.clip(a,0,1),1.05); cv2.imwrite(RADICE+'build/books_vecchi.jpg',(a[:,:,::-1]*255).astype('u1'),[cv2.IMWRITE_JPEG_QUALITY,92]); print('libri')
if __name__=='__main__': libri(); parati('parati_verde',(30,44,38),(56,74,60),3); parati('parati_rosso',(58,20,24),(92,40,38),8); ritratti()
