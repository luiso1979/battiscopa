"""segnaletica di nastro adesivo: riga di partenza a scacchi, frecce, croci sotto le pile"""
from radice import RADICE
import json
from kit import *
import furn
P=json.load(open(RADICE+'build/pista.json')); r=random.Random(12)
def strip(a,b,w,m,z=.00035,jag=True):
    """striscia strappata a mano: estremi irregolari"""
    a,b=Vector((*a,0)),Vector((*b,0)); t=(b-a).normalized(); n=Vector((-t.y,t.x,0)); bm=bmesh.new(); k=5; A=[];B=[]
    for i in range(k+1):
        q=(i/k-.5)*w; A.append(bm.verts.new(a+n*q+t*(r.uniform(-.0014,.0014) if jag else 0)+Vector((0,0,z)))); B.append(bm.verts.new(b+n*q+t*(r.uniform(-.0014,.0014) if jag else 0)+Vector((0,0,z))))
    f=bm.faces.new(A[::-1]+B) if 0 else None
    for i in range(k):
        f=bm.faces.new((A[i],B[i],B[i+1],A[i+1])); f.normal_update()
        if f.normal.z<0: f.normal_flip()
    return furn._f('nastro',bm,m,lm=0,col=0,tape=1)
def zf(x,y): return .00035
def build():
    x,y,tx,ty=P['via']; s=.026; n=17
    for j in range(-n,n):
        for i in range(2): c=[Vector((x+(i-1)*s,y+j*s,.0004)),Vector((x+i*s,y+j*s,.0004)),Vector((x+i*s,y+(j+1)*s,.0004)),Vector((x+(i-1)*s,y+(j+1)*s,.0004))]; quad('via',c,'tape_black' if (i+j)%2 else 'tape_white',col=0,tape=1)
    for sx in (-1,1): strip((x+sx*(s+.012),y-n*s),(x+sx*(s+.012),y+n*s),.019,'tape_red')
    for k in range(3):      # piazzole della griglia
        for d in (-1,1):
            q=x-.10-k*.30; yy=y+d*.13; strip((q,yy-.085),(q,yy+.085),.012,'tape_white'); strip((q-.004,yy-.085),(q-.06,yy-.085),.012,'tape_white'); strip((q-.004,yy+.085),(q-.06,yy+.085),.012,'tape_white')
    for x,y,tx,ty,sg in P['frecce']:
        if 5.0<x<7.8 and abs(y-1.4)<.3: continue
        if 5.95<x<8.95 and .7<y<2.45 or (x-2.15)**2+(y-1.98)**2<.80 or (1.7<x<4.4 and 7.9<y<8.5): continue
        nx,ny=-ty,tx
        for k in range(2):
            c=(x+tx*(.085*k),y+ty*(.085*k)); m='tape_yellow'; e=.075
            strip((c[0]-tx*e*.8+nx*e,c[1]-ty*e*.8+ny*e),(c[0]+tx*.004,c[1]+ty*.004),.019,m); strip((c[0]-tx*e*.8-nx*e,c[1]-ty*e*.8-ny*e),(c[0]+tx*.004,c[1]+ty*.004),.019,m,.0006)
    for x,y,tx,ty in P['pile']:
        if (x-2.15)**2+(y-1.98)**2<.85 or 5.95<x<8.95 and .7<y<2.45 or (1.7<x<4.4 and 7.9<y<8.5): continue
        for a in (.7,2.3): c,s_=math.cos(a+r.uniform(-.1,.1)),math.sin(a); strip((x-c*.045,y-s_*.045),(x+c*.045,y+s_*.045),.017,'tape_blue',.00035 if a<1 else .0006)
