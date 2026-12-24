"""gomme e cerchi: asse x, esterno verso +x, centro nell'origine. Le gomme sono pezzi del garage, i cerchi vanno con la macchina"""
import math, bpy, bmesh
from mathutils import Vector, Matrix
import kit
from kit import cyl, lathe, tube, move, box
WR=.032; RI=.0205
def _dado(bm,M,sx,sy,hh,k=.16):
    v=[bm.verts.new(M@Vector((ix*sx/2*(1-k*q),iy*sy/2*(1-k*q),q*hh))) for q in(0,1) for ix,iy in((-1,-1),(1,-1),(1,1),(-1,1))]
    for q in((4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)): bm.faces.new([v[i] for i in q])
def gomma(tipo,w,r=WR):
    o=[]; h=w/2; ri=RI; d=dict(serie=0,lisce=.0010,tasselli=-.0022,chiodi=-.0004)[tipo]; q=r+d
    if tipo=='lisce': prof=[(ri,-h+.0010),(ri+.0022,-h-.0006),(q-.0052,-h-.0004),(q-.0018,-h+.0014),(q-.0004,-h+.0040),(q,-h*.4),(q,h*.4),(q-.0004,h-.0040),(q-.0018,h-.0014),(q-.0052,h+.0004),(ri+.0022,h+.0006),(ri,h-.0010)]
    else: prof=[(ri,-h+.0010),(ri+.0022,-h-.0002),(q-.0056,-h+.0004),(q-.0024,-h+.0032),(q-.0010,-h+.0075),(q-.0006,0),(q-.0010,h-.0075),(q-.0024,h-.0032),(q-.0056,h-.0004),(ri+.0022,h+.0002),(ri,h-.0010)]
    t=lathe('gomma',prof,'gomma',60); move(t,(0,0,0),(0,90,0)); o.append(t); bm=bmesh.new(); st=bmesh.new()
    def M(a,x,tw=0,lean=0,dr=0): return Matrix.Rotation(a,4,'X')@Matrix.Translation(Vector((x,0,q-.0014-abs(x)**2*4.2+dr)))@Matrix.Rotation(lean,4,'Y')@Matrix.Rotation(tw,4,'Z')
    if tipo=='serie':
        for i in range(24):
            a=2*math.pi*i/24; _dado(bm,M(a,0,.5 if i%2 else -.5),.0060,.0036,.0030)
            for s in(-1,1): _dado(bm,M(a+math.pi/24,s*h*.46,s*.35),.0050,.0040,.0030); _dado(bm,M(a+(0 if i%2 else .02),s*h*.86,0,s*.45),.0044,.0046,.0026)
    elif tipo=='tasselli': # palette alte e rade: scavano
        for i in range(14):
            a=2*math.pi*i/14; _dado(bm,M(a,0),.0098,.0040,.0058,.22)
            for s in(-1,1): _dado(bm,M(a+math.pi/14,s*h*.60,s*.55),.0086,.0044,.0058,.22); _dado(bm,M(a,s*h*.92,0,s*.55),.0050,.0062,.0052,.22)
    elif tipo=='chiodi': # tasselli lamellati fitti e punte d'acciaio
        for i in range(30):
            a=2*math.pi*i/30
            for j,x in enumerate((-.80,-.40,0,.40,.80)): 
                aa=a+(math.pi/30 if j%2 else 0); _dado(bm,M(aa-.022,x*h,.25 if j<2 else -.25 if j>2 else 0,x*.4),.0044,.0019,.0024,.06); _dado(bm,M(aa+.040,x*h,.25 if j<2 else -.25 if j>2 else 0,x*.4),.0044,.0019,.0024,.06)
        for i in range(20):
            for j,x in enumerate((-.62,.62,-.2,.2)):
                if (i+j)%2: continue
                T=M(2*math.pi*(i+.5*(j>1))/20+.05,x*h); v=[st.verts.new(T@Vector((.00085*math.cos(k*math.pi/3),.00085*math.sin(k*math.pi/3),z))) for z in(.0008,.0044) for k in range(6)]; tip=st.verts.new(T@Vector((0,0,.0056)))
                for k in range(6): st.faces.new((v[k],v[(k+1)%6],v[6+(k+1)%6],v[6+k])); st.faces.new((v[6+k],v[6+(k+1)%6],tip))
    if tipo!='lisce': o.append(kit._finish('tasselli',bm,'gomma'))
    else: bm.free(); o+=[lathe_x('riga',[(q-.0051,s*(h+.00075)),(q-.0062,s*(h+.0008))],'bianco') for s in(1,)]
    if tipo=='chiodi': o.append(kit._finish('punte',st,'acciaio'))
    else: st.free()
    return o
def lathe_x(n,prof,mat,seg=48): o=lathe(n,prof,mat,seg); return move(o,(0,0,0),(0,90,0))
def canale(h,mat): return lathe_x('cerchio',[(.0205,-h+.0008),(.0214,-h+.0002),(.0200,-h+.0016),(.0186,-h+.004),(.0182,h-.0062),(.0192,h-.0022),(.0214,h+.0004),(.0205,h-.0002),(.0186,h-.0030),(.0176,h-.0070),(.0170,h-.0110)],mat)
def cerchio(tipo,w):
    o=[]; h=w/2; x0=h-.0085; TAU=2*math.pi
    if tipo=='buggy':
        o.append(canale(h,'cerchio')); o.append(lathe_x('cerchio',[(0,x0+.0046),(.0052,x0+.0044),(.0066,x0+.0030),(.0072,x0-.001),(.0072,x0-.007),(0,x0-.007)],'cerchio',30))
        for i in range(5):
            for d in(-.20,.20):
                a=TAU*i/5+d; p0=Vector((x0+.0022,math.sin(a)*.0062,math.cos(a)*.0062)); b=TAU*i/5+d*1.25; p1=Vector((h-.0052,math.sin(b)*.0182,math.cos(b)*.0182)); o.append(tube('cerchio',[p0,(p0+p1)/2+Vector((.0012,0,0)),p1],lambda t:.0016+.0003*t,'cerchio',7))
        o+=[cyl('fondo',(x0-.0085,0,0),.0178,.0010,'nero',seg=30,axis=0,bevel=0),cyl('dado',(x0+.0042,0,0),.0036,.0028,'acc',seg=6,axis=0,bevel=.0004),cyl('dado',(x0+.0070,0,0),.0014,.0016,'acciaio',seg=8,axis=0,bevel=0)]
    elif tipo=='raggi': # a raggi, cromato, con il gallettone
        o.append(canale(h,'cromo')); o.append(lathe_x('mozzo',[(0,h+.0034),(.0030,h+.0032),(.0042,h+.0014),(.0044,h-.0040),(.0060,h-.0100),(.0062,h-.0140),(0,h-.0140)],'cromo',28))
        for i in range(28):
            a=TAU*i/28; s=1 if i%2 else -1; b=a+s*.42; o.append(tube('raggio',[(h-.0042 if s>0 else h-.0118,math.sin(a)*.0044,math.cos(a)*.0044),(h-.0062,math.sin(b)*.0188,math.cos(b)*.0188)],.00042,'cromo',5))
        o+=[box('gallo',(h+.0008,-.0072,-.0011),(h+.0030,.0072,.0011),'cromo',bevel=.0005,seg=1),cyl('fondo',(h-.0165,0,0),.0178,.0010,'nero',seg=30,axis=0,bevel=0)]
    elif tipo in('coppa','lamiera'): # lamiera stampata con feritoie e coppa cromata
        m='tinta' if tipo=='coppa' else 'bianco'; o.append(canale(h,m)); o.append(lathe_x('disco',[(0,h-.0058),(.0088,h-.0050),(.0120,h-.0066),(.0150,h-.0062),(.0180,h-.0044)],m,40))
        for i in range(10): a=TAU*i/10; q=cyl('feritoia',(h-.0068,0,.0143),.0021,.0016,'nero',seg=12,axis=0,bevel=0); q.matrix_world=Matrix.Rotation(a,4,'X'); o.append(q)
        o.append(lathe_x('coppa',[(0,h+.0010),(.0040,h+.0006),(.0070,h-.0012),(.0082,h-.0040),(.0084,h-.0052)],'cromo',32))
        if tipo=='lamiera':
            for i in range(5): a=TAU*i/5+.3; o.append(cyl('dado',(h-.0052,math.sin(a)*.0108,math.cos(a)*.0108),.0011,.0014,'acciaio',seg=6,axis=0,bevel=0))
        if tipo=='coppa': o.append(lathe_x('fascia',[(.0222,h+.0012),(.0262,h+.0010)],'bianco')) # gomma con la fascia bianca
    elif tipo=='turbina': # disco pieno con alette, per il prototipo
        o.append(canale(h,'nero')); o.append(lathe_x('disco',[(0,h+.0006),(.0060,h+.0004),(.0190,h-.0016),(.0206,h-.0026)],'nero',44))
        for i in range(9):
            a=TAU*i/9; q=box('aletta',(h-.0010,-.0012,.0075),(h+.0010,.0012,.0180),'alu',bevel=.0004,seg=1); q.matrix_world=Matrix.Rotation(a,4,'X')@Matrix.Translation((0,0,.0))@Matrix.Rotation(.5,4,'Z'); o.append(q)
        o+=[cyl('dado',(h+.0002,0,0),.0040,.0030,'acc',seg=6,axis=0,bevel=.0004),lathe_x('anello',[(.0196,h-.0006),(.0204,h-.0008)],'acc')]
    elif tipo=='rally': # sei razze larghe, bianche
        o.append(canale(h,'bianco')); o.append(lathe_x('mozzo',[(0,h-.0040),(.0060,h-.0040),(.0070,h-.0060),(.0070,h-.0130),(0,h-.0130)],'bianco',28))
        for i in range(6):
            a=TAU*i/6
            for s in(-1,1): q=box('razza',(h-.0075,-.0011+s*.0016,.0050),(h-.0048,.0011+s*.0016,.0186),'bianco',bevel=.0004,seg=1); q.matrix_world=Matrix.Rotation(a,4,'X')@Matrix.Rotation(s*-.06,4,'X'); o.append(q)
        o+=[cyl('fondo',(h-.0165,0,0),.0178,.0010,'nero',seg=30,axis=0,bevel=0),cyl('dado',(h-.0044,0,0),.0036,.0030,'acc',seg=6,axis=0,bevel=.0004)]
    elif tipo=='legno': # dodici razze tornite, nere, coppa d'argento e fascia bianca: il carro
        o.append(canale(h,'nero')); o.append(lathe_x('coppa',[(0,h+.0022),(.0030,h+.0018),(.0062,h-.0010),(.0070,h-.0044),(.0070,h-.0120),(0,h-.0120)],'argento',30))
        for i in range(12): a=TAU*i/12; o.append(tube('razza',[(h-.0070,math.sin(a)*.0060,math.cos(a)*.0060),(h-.0064,math.sin(a)*.0110,math.cos(a)*.0110),(h-.0062,math.sin(a)*.0188,math.cos(a)*.0188)],lambda t:.0017-.0006*abs(t-.4),'nero',7))
        o+=[cyl('fondo',(h-.0150,0,0),.0178,.0010,'nero',seg=30,axis=0,bevel=0),lathe_x('fascia',[(.0222,h+.0012),(.0258,h+.0010)],'bianco')]
    return o
