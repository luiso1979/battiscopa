"""oggetti che si muovono: birilli, cubi, palle, frutta, pile, robot aspirapolvere. -> build/props.npz + strati foto"""
from radice import RADICE
import bpy, numpy as np, json, os
bpy.ops.wm.read_factory_settings(use_empty=True)
import kit
from kit import *
from geo import grab, tess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
B=RADICE+'build/'; O=RADICE+'game/assets/tex/'
PAL=['livrea','nylon','gomma','cerchio','alu','acciaio','acc','nero','vetro','led','ledr','molla','rame','batt','lucido','antenna','foto','legno','plastica','bianco','cartone','scuro','ledv','tinta']
for p in PAL: MATS[p]=C((.5,.5,.5),.5)
out={}
def add(n,objs,center=False): out[n]=objs
def ph(i,n,tris,scale=1,center=True):
    """modello scansionato, centrato nel baricentro del volume"""
    o=model(i,(0,0,0),tris=tris,scale=scale); 
    P=np.concatenate([[list(q.matrix_world@v.co) for v in q.data.vertices] for q in o]); c=(P.max(0)+P.min(0))/2; group(o,tuple(-c)); print(n,'raggio',(P.max(0)-P.min(0))/2); out[n]=o
ph('dirty_football','palla',4200,.82); ph('baseball_01','baseball',1500); ph('food_apple_01','mela',1500); ph('lemon','limone',1200); ph('food_lime_01','lime',1100); ph('rubber_duck_toy','papera',3000,.42)
h=.025; add('cubo',[box('c',(-h,-h,-h),(h,h,h),'legno',bevel=.003,seg=2)]); add('asta',[box('c',(-.0475,-.0125,-.025),(.0475,.0125,.025),'legno',bevel=.0025,seg=2)])
add('cono',[box('c',(-.026,-.026,-.030),(.026,.026,-.0265),'tinta',bevel=.0012,seg=2),lathe('c',[(.0205,-.0266),(.0190,-.0250),(.0052,.0290),(.0040,.0302),(.0028,.0300),(.0026,.0270)],'tinta',28),lathe('c',[(.01545,-.0115),(.01185,.0015)],'bianco',28)])
def sph(r,mat,n=20): return lathe('s',[(r*math.sin(math.pi*i/n),-r*math.cos(math.pi*i/n)) for i in range(n+1)],mat,n*2)
add('biglia',[sph(.0085,'vetro',12)]); add('gomma',[sph(.0165,'foto',16)])
# pila stilo: polo positivo in alto
add('pila',[lathe('p',[(0,-.0250),(.0062,-.0250),(.0070,-.0246),(.0071,-.0240)],'alu',28),lathe('p',[(.0071,-.0240),(.0072,-.0232),(.0072,.0228),(.0070,.0234)],'foto',28),lathe('p',[(.0070,.0234),(.0062,.0238),(.0030,.0238),(.0027,.0242),(.0026,.0256),(.0022,.0260),(0,.0260)],'alu',28)])
for o in out['pila'][1:2]:
    me=o.data; uv=me.uv_layers[0].data
    for p in me.polygons:
        a=[math.atan2(me.vertices[me.loops[l].vertex_index].co.y,me.vertices[me.loops[l].vertex_index].co.x)/(2*math.pi) for l in p.loop_indices]; w=max(a)-min(a)>.5
        for l,q in zip(p.loop_indices,a): uv[l].uv=((q+1 if w and q<0 else q)%1.0001 if not w else (q+1 if q<0 else q),(me.vertices[me.loops[l].vertex_index].co.z+.0240)/.0474)
for o in out['gomma']:
    me=o.data; uv=me.uv_layers[0].data
    for l in me.loops: c=me.vertices[l.vertex_index].co; uv[l.index].uv=(.5+c.x/.0165*.48,.5+c.z/.0165*.48)
# robot aspirapolvere
R_=.165; H_=.088; rb=[lathe('r',[(0,.012),(R_-.012,.012),(R_-.004,.016),(R_,.024),(R_,.066),(R_-.003,.074),(R_-.012,.080),(R_-.030,.0815),(0,.0820)],'bianco',72),lathe('r',[(R_+.0016,.026),(R_+.0030,.030),(R_+.0030,.058),(R_+.0016,.062)],'scuro',72),cyl('r',(0,-.055,.080),.036,.0085,'nero',seg=40),cyl('r',(0,-.055,.0884),.030,.0006,'alu',seg=36,bevel=0),lathe('r',[(.047,.0822),(.050,.0826),(.053,.0822)],'scuro',48),cyl('r',(0,.052,.0818),.011,.0016,'alu',seg=28),box('r',(-.030,R_-.004,.040),(.030,R_+.0036,.052),'nero',bevel=.002,seg=1),box('r',(-.014,.074,.0819),(.014,.0755,.0826),'ledv',bevel=0)]
rb+=[cyl('r',(s*.105,-.01,.0),.030,.016,'gomma',seg=24,axis=0) for s in(-1,1)]; [move(q,(-.008 if i else -.008,0,.030)) for i,q in enumerate(rb[-2:])]
for k in range(3): a=2*math.pi*k/3+.4; rb.append(box('r',(0,-.0015,.0045),(.055,.0015,.0062),'nylon',bevel=0)); move(rb[-1],(0,0,0),(0,0,math.degrees(a))); move(rb[-1],(.120,.095,0))
add('robot',rb)
# macchia di latte: piatta, bordo arrotondato
def puddle(n,rad,seed,h=.0016,seg=96,rings=9):
    r=random.Random(seed); ph_=[(r.uniform(0,6.28),r.uniform(.03,.13)/(1+k*.35)) for k in range(7)]; f=lambda t:rad*(1+sum(a*math.sin((k+2)*t+p) for k,(p,a) in enumerate(ph_))); bm=bmesh.new(); L=[[bm.verts.new((0,0,h))]]
    for j in range(1,rings+1):
        q=j/rings; e=1-(1-q)**1.7; z=h*(1-max(0,(e-.9)/.1)**2.2); L.append([bm.verts.new((f(6.2832*i/seg)*e*math.cos(6.2832*i/seg),f(6.2832*i/seg)*e*math.sin(6.2832*i/seg),z)) for i in range(seg)])
    for i in range(seg): bm.faces.new((L[0][0],L[1][i],L[1][(i+1)%seg]))
    for a,b in zip(L[1:],L[2:]):
        for i in range(seg): bm.faces.new((a[i],b[i],b[(i+1)%seg],a[(i+1)%seg]))
    return kit._finish(n,bm,'bianco',smooth=True)
add('latte',[puddle('l',.21,4)]); add('olio',[puddle('l',.085,9,.0011,56,7)])
P,N,U,M,F,K=[],[],[],[],[],[]; off=0; dg=bpy.context.evaluated_depsgraph_get(); dg.update(); names=list(out)
for ni,n in enumerate(names):
    for o in out[n]:
        for m,p,nn,u,f in grab(o,dg):
            P.append(p);N.append(nn);U.append(u);M.append(np.full(len(p),PAL.index('foto') if m.startswith('ph:') else PAL.index(m)));F.append(f+off);K.append(np.full(len(f),ni)); off+=len(p)
np.savez(B+'props.npz',P=np.concatenate(P).astype('f4'),N=np.concatenate(N),U=np.concatenate(U),M=np.concatenate(M).astype('u1'),F=np.concatenate(F).astype('i4'),K=np.concatenate(K).astype('i4')); json.dump(dict(nodes=names,pal=PAL),open(B+'props.json','w'))
# ---- foto: palla 6, baseball 7, mela 8, limone 9, lime 10, papera 11, pila 12, gomma 13
S=kit.SRC+'/models/'; L=[('dirty_football','palla'),('baseball_01','baseball'),('food_apple_01','mela'),('lemon','limone'),('food_lime_01','lime'),('rubber_duck_toy','papera')]
import glob
for i,n in L:
    d=glob.glob(f'{S}{i}/textures/*diff*')[0]; q=glob.glob(f'{S}{i}/textures/*nor_gl*')[0]; rr=(glob.glob(f'{S}{i}/textures/*rough*')+glob.glob(f'{S}{i}/textures/*arm*'))[0]; s=1024 if n=='palla' else 512
    Image.open(d).convert('RGB').resize((s,s),Image.LANCZOS).save(f'{O}ogg_{n}_a.jpg',quality=86); a=np.asarray(Image.open(q).convert('RGB').resize((512,512),Image.LANCZOS)).copy(); r=np.asarray(Image.open(rr).convert('RGB').resize((512,512),Image.LANCZOS))[...,1]; a[...,2]=(np.clip(r/255,.05,1)*.46*255).astype('u1'); Image.fromarray(a).save(f'{O}ogg_{n}_n.jpg',quality=86,subsampling=0)
im=Image.new('RGB',(512,512),(22,24,28)); d=ImageDraw.Draw(im); f=lambda s,n='BarlowCondensed-ExtraBoldItalic':ImageFont.truetype(kit.SRC+f'/fonts/{n}.ttf',s); d.rectangle([0,0,512,150],fill=(206,140,40)); d.rectangle([0,150,512,162],fill=(240,236,224))
for x in (20,276): t=Image.new('RGBA',(330,130)); ImageDraw.Draw(t).text((8,0),'ZEROSEI',font=f(104),fill=(244,240,230,255)); t=t.rotate(90,expand=True); im.paste(t,(x+30,178),t); d.text((x+178,300),'1,5V',font=f(46,'BarlowCondensed-Bold'),fill=(206,140,40)); d.text((x+178,350),'AA',font=f(60),fill=(244,240,230)); d.text((x+170,60),'+',font=f(80),fill=(22,24,28))
im.save(O+'ogg_pila_a.jpg',quality=90)
rng=np.random.default_rng(3); a=np.zeros((512,512,3)); y,x=np.mgrid[0:512,0:512]/512.; 
for k,c in enumerate([(230,40,60),(250,200,30),(40,120,220),(40,190,110),(250,250,245)]): 
    n=np.sin(x*(5+k*2)+4*np.sin(y*(4+k)+k))+np.cos(y*(6+k)+3*np.sin(x*5+k*2)); a[n>[-9,.35,.8,1.05,1.35][k]]=c
Image.fromarray(a.astype('u1')).filter(ImageFilter.GaussianBlur(1.2)).save(O+'ogg_gomma_a.jpg',quality=88); print('oggetti',{n:int((np.concatenate(K)==i).sum()) for i,n in enumerate(names)})
