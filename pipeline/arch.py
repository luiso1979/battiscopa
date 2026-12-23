"""muri, pavimenti, porte, finestre, balcone"""
from kit import *
H=2.75; TW=.12; EXT=.35; DH=2.10
# stanze: x0,x1,y0,y1
ROOMS=dict(kid=(0,4.48,0,4.2),living=(4.6,12,0,5.2),kitchen=(7.02,12,5.32,8.9),hallN=(0,6.9,7.5,8.9),hallW=(0,1.4,4.32,7.5))
# porte interne: asse del muro, posizione (min,max) dello spessore, centro, larghezza
D1=dict(ax=0,a=4.48,b=4.60,c=1.35,w=.85); D2=dict(ax=1,a=5.2,b=5.32,c=10.55,w=.90); D3=dict(ax=0,a=6.9,b=7.02,c=8.1,w=.85); D4=dict(ax=1,a=4.2,b=4.32,c=.72,w=.80)
FW1=(5.3,7.1,.0,2.35); FW2=(8.5,10.3,.0,2.35); KW=(1.3,2.9,.90,2.35); EW=(1.7,3.1,.85,2.35); KIW=(6.35,7.55,1.12,2.25)   # sud, sud, sud camera, est soggiorno, est cucina
def door_span(d): return (d['c']-d['w']/2,d['c']+d['w']/2)
def floors():
    door=[D1,D2,D3,D4]; xs=set(); ys=set()
    for r in ROOMS.values(): xs|={r[0],r[1]}; ys|={r[2],r[3]}
    rects=[(n,)+r for n,r in ROOMS.items()]
    for i,d in enumerate(door):
        a,b=door_span(d); rects.append((f'd{i+1}',)+((d['a'],d['b'],a,b) if d['ax']==0 else (a,b,d['a'],d['b'])))
    rects.append(('fw1',FW1[0],FW1[1],-EXT,0)); rects.append(('fw2',FW2[0],FW2[1],-EXT,0))
    for r in rects: xs|={r[1],r[2]}; ys|={r[3],r[4]}
    xs=sorted(xs); ys=sorted(ys); holes=[]
    def which(x,y):
        for r in rects:
            if r[1]<x<r[2] and r[3]<y<r[4]: return r[0]
    for i in range(len(xs)-1):
        for j in range(len(ys)-1):
            if which((xs[i]+xs[i+1])/2,(ys[j]+ys[j+1])/2) is None: holes.append((xs[i],xs[i+1],ys[j],ys[j+1]))
    f=lambda x,y: 'floor_tile' if which(x,y) in('kitchen',) else 'floor_parquet'
    plane_grid('floor',2,0,(xs[0],xs[-1]),(ys[0],ys[-1]),holes,None,matfn=f,mats=['floor_parquet','floor_tile'],extra_u=xs,extra_v=ys,lm=110,col=0)
    hc=[h for h in holes]; ins=[r for r in rects if r[0] in ROOMS]
    for n,x0,x1,y0,y1 in ins: 
        if n=='hallN': continue
        if n=='hallW': plane_grid('ceilH',2,H,(0,6.9),(4.32,8.9),[(1.4,6.9,4.32,7.5)],'ceiling',flip=True,lm=22,col=0)
        else: plane_grid('ceil_'+n,2,H,(x0,x1),(y0,y1),[],'ceiling',flip=True,lm=22,col=0)
    # soglie di ottone
    for d in (D2,D3):
        a,b=door_span(d); m=(d['a']+d['b'])/2 if d['ax']==1 else d['b']
        if d['ax']==1: box('soglia',(a,d['b']-.02,0),(b,d['b']+.02,.003),'brass',bevel=.0015,lm=0,col=0)
        else: box('soglia',(d['b']-.02,a,0),(d['b']+.02,b,.003),'brass',bevel=.0015,lm=0,col=0)
def walls():
    """una faccia interna per ogni parete, con le aperture"""
    def dh(d): a,b=door_span(d); return (a,b,0,DH)
    W=[]
    def wall(n,axis,c,rng,holes,flip,mat,lm=60): plane_grid('w_'+n,axis,c,rng,(0,H),[(h[0],h[1],h[2],h[3]) for h in holes],mat,flip=flip,lm=lm,col=1); skirt(n,axis,c,rng,[h for h in holes if h[2]<=.01],flip)
    def skirt(n,axis,c,rng,op,flip):
        s=-1 if flip else 1; cuts=[rng[0]]
        for h in sorted(op): cuts+=[h[0]-.07,h[1]+.07]
        cuts.append(rng[1])
        for a,b in zip(cuts[::2],cuts[1::2]):
            if b-a<.03: continue
            lo,hi=sorted((c,c+s*.013))
            if axis==0: box('battiscopa',(lo,a,0),(hi,b,.082),'trim',bevel=.004,seg=3,lm=70,col=0,room=n)
            else: box('battiscopa',(a,lo,0),(b,hi,.082),'trim',bevel=.004,seg=3,lm=70,col=0,room=n)
    k=ROOMS['kid']; l=ROOMS['living']; c=ROOMS['kitchen']; n=ROOMS['hallN']; w=ROOMS['hallW']
    wall('k_s',1,k[2],(k[0],k[1]),[KW],False,'wall_blue'); wall('k_n',1,k[3],(k[0],k[1]),[dh(D4)],True,'wall_blue'); wall('k_w',0,k[0],(k[2],k[3]),[],False,'wall_white'); wall('k_e',0,k[1],(k[2],k[3]),[dh(D1)],True,'wall_white')
    wall('l_s',1,l[2],(l[0],l[1]),[FW1,FW2],False,'wall_white'); wall('l_n',1,l[3],(l[0],l[1]),[dh(D2)],True,'wall_sage'); wall('l_w',0,l[0],(l[2],l[3]),[dh(D1)],False,'wall_white'); wall('l_e',0,l[1],(l[2],l[3]),[EW],True,'wall_white')
    wall('c_s',1,c[2],(c[0],c[1]),[dh(D2)],False,'wall_white'); wall('c_n',1,c[3],(c[0],c[1]),[],True,'wall_white'); wall('c_w',0,c[0],(c[2],c[3]),[dh(D3)],False,'wall_ochre'); wall('c_e',0,c[1],(c[2],c[3]),[KIW],True,'wall_white')
    wall('n_n',1,n[3],(n[0],n[1]),[],True,'wall_white',45); wall('n_s',1,n[2],(1.4,n[1]),[(3.6,4.4,0,DH)],False,'wall_white',45); wall('n_e',0,n[1],(n[2],n[3]),[dh(D3)],True,'wall_white',45)
    wall('h_w',0,0,(4.32,8.9),[(7.75,8.65,0,DH)],False,'wall_white',45); wall('h_e',0,1.4,(4.32,7.5),[],True,'wall_white',45); wall('h_s',1,4.32,(0,1.4),[dh(D4)],False,'wall_white',45)
def doors():
    def casing(ax,face,s,a,b,mat='trim'):
        """mostra attorno alla porta su una faccia del muro; s = verso della stanza"""
        t=.016; w=.07; lo,hi=sorted((face,face+s*t))
        for u0,u1,z0,z1 in ((a-w,a,0,DH+w),(b,b+w,0,DH+w),(a,b,DH,DH+w)):
            if ax==0: box('mostra',(lo,u0,z0),(hi,u1,z1),mat,bevel=.003,lm=50,col=0)
            else: box('mostra',(u0,lo,z0),(u1,hi,z1),mat,bevel=.003,lm=50,col=0)
    def jamb(d,mat='trim'):
        a,b=door_span(d); t=.018; p,q=d['a']-.001,d['b']+.001
        for u0,u1,z0,z1 in ((a-.001,a+t,0,DH),(b-t,b+.001,0,DH),(a,b,DH-t,DH+.001)):
            if d['ax']==0: box('stipite',(p,u0,z0),(q,u1,z1),mat,bevel=0,lm=60,col=1)
            else: box('stipite',(u0,p,z0),(u1,q,z1),mat,bevel=0,lm=60,col=1)
        casing(d['ax'],d['a'],-1,a,b); casing(d['ax'],d['b'],1,a,b)
    for d in (D1,D2,D3,D4): jamb(d)
    def leaf(name,w,mat='door_wood',glass=False,handle='steel'):
        """anta con cardini in x=0, chiusa lungo +x, spessore verso -y"""
        o=[]; h=DH-.03; t=.04; fr=.11
        if glass:
            o+=[box(name,(0,-t,.004),(fr,0,h),mat,lm=45),box(name,(w-fr,-t,.004),(w,0,h),mat,lm=45),box(name,(fr,-t,.004),(w-fr,0,.30),mat,lm=45),box(name,(fr,-t,h-fr),(w-fr,0,h),mat,lm=45),box(name,(fr,-t,1.0),(w-fr,0,1.08),mat,lm=45)]
            o+=[box(name,(fr,-t/2-.002,.30),(w-fr,-t/2+.002,1.0),'glass',bevel=0),box(name,(fr,-t/2-.002,1.08),(w-fr,-t/2+.002,h-fr),'glass',bevel=0)]
        else:
            o.append(box(name,(0,-t,.004),(w,0,h),mat,lm=45))
            for z0,z1 in ((.14,.92),(1.06,h-.13)):
                for y0,y1 in ((-t-.006,-t),(0,.006)):
                    for a,b,c,e in ((fr,w-fr,z0,z0+.02),(fr,w-fr,z1-.02,z1),(fr,fr+.02,z0+.02,z1-.02),(w-fr-.02,w-fr,z0+.02,z1-.02)): o.append(box(name,(a,y0,c),(b,y1,e),mat,bevel=.002,seg=1,lm=60,col=0))
        for s in (-1,1):
            y=-t if s<0 else 0; o.append(cyl(name,(w-.055,y-(0 if s>0 else .008),1.0),.026,.008,handle,axis=1,col=0)); o.append(cyl(name,(w-.055,y+(0 if s>0 else -.05),1.0),.009,.05,handle,axis=1,col=0))
            yy=y+s*.045; o.append(tube(name,spline([(w-.055,yy,1.0),(w-.09,yy+s*.004,1.0),(w-.175,yy,1.0)],4),.0095,handle,10,col=0))
        return o
    a,b=door_span(D1); group(leaf('porta1',D1['w']-.04),(D1['a']-.02,b-.02,0),(0,0,90+100))          # in camera, verso nord
    a,b=door_span(D2); group(leaf('porta2',D2['w']-.04,glass=True),(b-.02,D2['a']-.02,0),(0,0,-84))      # in soggiorno, verso est
    a,b=door_span(D3); group(leaf('porta3',D3['w']-.04),(D3['a']-.02,b-.02,0),(0,0,180-4))
    a,b=door_span(D4); group(leaf('porta4',D4['w']-.04),(b-.02,D4['a']-.02,0),(0,0,-96+ -2))
    # bagno chiuso e porta di casa
    casing(1,7.5,1,3.6,4.4); [move(o,(0,0,0)) for o in group(leaf('bagno',.80),(3.6,7.5,0))]
    casing(0,0,1,7.75,8.65,'walnut'); P=leaf('ingresso',.90,mat='walnut',handle='brass'); group(P,(.004,7.75,0),(0,0,90)); quad('buio',[(-.001,7.6,0),(-.001,8.8,0),(-.001,8.8,2.3),(-.001,7.6,2.3)],'plastic_black',lm=0,col=0); quad('buio',[(3.4,7.499,0),(4.6,7.499,0),(4.6,7.499,2.3),(3.4,7.499,2.3)],'plastic_black',flip=True,lm=0,col=0); cyl('spioncino',(.045,8.2,1.5),.011,.006,'brass',axis=0,col=0)
def windows():
    def frame(name,ax,rng,z,inside,outside,mull=1,french=False):
        """telaio con ante di legno bianco e vetri; ax = asse normale al muro"""
        a,b=rng; z0,z1=z; mid=(inside+outside)/2; d=.035; fr=.055
        def bx(u0,u1,w0,w1,t0=-d,t1=d,mat='trim',bev=.003,lm=55,**k):
            k.setdefault('seg',1)
            p,q=sorted((mid+t0,mid+t1)); return box(name,(p,u0,w0),(q,u1,w1),mat,bevel=bev,lm=lm,**k) if ax==0 else box(name,(u0,p,w0),(u1,q,w1),mat,bevel=bev,lm=lm,**k)
        bx(a,a+fr,z0,z1); bx(b-fr,b,z0,z1); bx(a,b,z1-fr,z1)
        bx(a,b,z0,z0+(.03 if french else fr))
        n=mull+1; w=(b-a-2*fr)/n
        for i in range(n):
            p,q=a+fr+i*w,a+fr+(i+1)*w; s=.062; zz=z0+(.03 if french else fr)
            for u0,u1,w0,w1 in ((p,p+s,zz,z1-fr),(q-s,q,zz,z1-fr),(p+s,q-s,zz,zz+(.12 if french else s)),(p+s,q-s,z1-fr-s,z1-fr)): bx(u0,u1,w0,w1,-.022,.045)
            if french: bx(p+s,q-s,.86,.92,-.02,.043)
            bx(p+s,q-s,zz+.05,z1-fr-s+.01,-.003,.003,'glass',0,0,col=0)
        hz=1.02 if french else (z0+z1)/2; sg=1 if inside>outside else -1; c=(a+b)/2+ (.031 if mull%2 else 0); y=mid+sg*.045
        if ax==1: tube(name,spline([(c,y,hz),(c,y+sg*.04,hz),(c,y+sg*.045,hz-.02),(c,y+sg*.045,hz-.11)],4),.008,'brass',8,col=0)
        else: tube(name,spline([(y,c,hz),(y+sg*.04,c,hz),(y+sg*.045,c,hz-.02),(y+sg*.045,c,hz-.11)],4),.008,'brass',8,col=0)
        # spallette
        lo,hi=sorted((inside,outside)); lo-=.0; k=dict(lm=45,col=1)
        def rv(*p): quad('spalletta',p,'wall_white',**k)
        if ax==1:
            rv((a,lo,z0),(a,hi,z0),(a,hi,z1),(a,lo,z1)); quad('spalletta',[(b,lo,z0),(b,hi,z0),(b,hi,z1),(b,lo,z1)],'wall_white',flip=True,**k); quad('spalletta',[(a,lo,z1),(b,lo,z1),(b,hi,z1),(a,hi,z1)],'wall_white',flip=True,**k)
            if z0>.1: box('davanzale',(a-.04,min(inside,outside)+.0,z0-.03),(b+.04,max(inside,outside)+.03,z0),'counter',bevel=.004,lm=45)
        else:
            quad('spalletta',[(lo,a,z0),(hi,a,z0),(hi,a,z1),(lo,a,z1)],'wall_white',flip=True,**k); quad('spalletta',[(lo,b,z0),(hi,b,z0),(hi,b,z1),(lo,b,z1)],'wall_white',**k); quad('spalletta',[(lo,a,z1),(lo,b,z1),(hi,b,z1),(hi,a,z1)],'wall_white',**k)
            if z0>.1: box('davanzale',(inside-.03,a-.04,z0-.03),(outside,b+.04,z0),'counter',bevel=.004,lm=45)
    frame('fw1',1,FW1[:2],(.0,2.35),0,-EXT,1,True); frame('fw2',1,FW2[:2],(.0,2.35),0,-EXT,1,True); frame('kw',1,KW[:2],KW[2:],0,-EXT,1); frame('ew',0,EW[:2],EW[2:],12,12+EXT,1); frame('kiw',0,KIW[:2],KIW[2:],12,12+EXT,1)
def balcony():
    box('balcone',(4.9,-1.75,-.22),(11.3,-EXT,-.02),'floor_balcony',bevel=0,lm=18,grain=1); y=-1.68
    for z,r in ((.98,.021),(.10,.012)): tube('ringhiera',[(4.95,y,z),(11.25,y,z)],r,'black_metal',10,col=0)
    for i in range(int(6.3/.11)+1): tube('ringhiera',[(4.95+i*.11,y,.10),(4.95+i*.11,y,.98)],.0065,'black_metal',6,col=0)
    for x in (4.95,7.05,9.15,11.25): box('ringhiera',(x-.018,y-.018,-.02),(x+.018,y+.018,1.0),'black_metal',bevel=.002,col=0)
    # facciata esterna attorno alle finestre: serve ai rimbalzi della luce e alla vista dal balcone
    plane_grid('facciata',1,-EXT,(-.35,12.35),(-.3,3.1),[FW1,FW2,KW],'facade',flip=True,lm=8,col=0); plane_grid('facciata_e',0,12+EXT,(-.35,9.25),(-.3,3.1),[EW,KIW],'facade',lm=6,col=0)
def build(): floors(); walls(); doors(); windows(); balcony()
