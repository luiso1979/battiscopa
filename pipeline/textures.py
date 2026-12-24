"""foto dei materiali -> game/assets/tex: colore, e normale+ruvidita in una sola immagine (blu: 0..0.46 non metallo, 0.54..1 metallo)"""
from radice import RADICE
from caso import scelto
import json, os, re, numpy as np, sys
from PIL import Image
C=scelto(); B=C.B; OUT=RADICE+'game/assets/tex/'; os.makedirs(OUT,exist_ok=True); J=json.load(open(B+'scene.json'))
BIG={'modern_coffee_table_01':1536,'modern_wooden_cabinet':1024,'mid_century':1024,'modern_arm_chair_01_legs':1024,'wooden_table_02':1024,'dining_chair_02':1024,'round_wooden':1024,'wooden_stool':1024,'potted_plant_02_pot':1024,'potted_plant_01_pot':768,'rubber_boots':768,'wooden_display':768,'small_wooden_table':1024,'wicker_basket':768,'vintage_suitcase':768,'chess':512,'leaves':512,'book_':512,'side_table':768,'hanging_picture':512,'fancy_picture':512}
MATRES=dict(ply=1024,oak=1024,oak_light=1024,sofa=1024,rug_base=512,cardboard=1024,curtain=512,counter=512,floor_balcony=1024,tiles_wall=512,wall_white=1024,pouf=1024,duvet=512,sheet=512,walnut=768,ash=512)
MATRES.update(C.TEXTILE); vecchia=C.ID=='casa'
index={}; done={}
def load(p,s,mode='RGB'): return Image.open(p).convert(mode).resize((s,s),Image.LANCZOS)
tot=0
for n,m in J['mats'].items():
    f=m.get('files')
    if m.get('special') in(1,2) or n=='books' or not f or not f.get('diff'): continue
    key=(f.get('diff'),f.get('nor'),f.get('rough'))
    if key in done: index[n]=done[key]; continue
    s=MATRES.get(n) or next((v for k,v in BIG.items() if k in n),512 if m['tex']=='ph' else 512); base=n.replace('ph:','').replace(':','_').replace('.','_'); base=next((base[k+1:] for k in range(len(base)//2,3,-1) if base[k]=='_' and base[k+1:].startswith(base[:k])),base)
    if not vecchia and m['tex']!='ph': base=m['tex'].replace('acg:','')+('' if s==512 else f'_{s}') # stessa foto, stesso file in tutte le case
    al=bool(f.get('alpha')) and 'glass' not in n.lower(); ta=next((p for e in('png','jpg') for p in [re.sub(r'(leaves_)?diff_(\dk)\.\w+$',lambda k:(k[1] or '')+'alpha_'+k[2]+'.'+e,f['diff'])] if p!=f['diff'] and os.path.exists(p)),None) if al and not vecchia else None
    a=load(f['diff'],s); 
    if al: q=Image.open(ta or f['alpha']); q=q.split()[-1] if q.mode in('RGBA','LA') else q.convert('L'); a.putalpha(q.resize((s,s),Image.LANCZOS))
    if al: a.save(OUT+base+'_a.webp',quality=86,method=6); an=base+'_a.webp'
    else: a.save(OUT+base+'_a.jpg',quality=85,optimize=True); an=base+'_a.jpg'
    nr=np.zeros((s,s,3),'u1'); nr[...,:2]=128
    if f.get('nor'): nr[...,:2]=np.asarray(load(f['nor'],s))[...,:2]
    ro=np.full((s,s),.6,'f4'); me=np.full((s,s),float(m.get('metalv',0) if m['tex']=='ph' else 0),'f4')
    if f.get('rough'):
        r=np.asarray(load(f['rough'],s),'f4')/255; arm=('arm' in f['rough'].lower()) ; ro=r[...,1] if (m['tex']=='ph') else r[...,0]
    if f.get('metal') and '_arm_' in f['metal']: me=np.asarray(load(f['metal'],s),'f4')[...,2]/255
    ro=np.clip(ro,.03,1); nr[...,2]=np.clip(np.where(me>.5,.54+.46*ro,.46*ro)*255+.5,0,255); Image.fromarray(nr).save(OUT+base+'_n.jpg',quality=87,subsampling=0,optimize=True)
    done[key]=index[n]=dict(a=an,n=base+'_n.jpg',s=s,al=bool(al)); tot+=os.path.getsize(OUT+an)+os.path.getsize(OUT+base+'_n.jpg')
Image.open(RADICE+'build/books.jpg').save(OUT+'books_a.jpg',quality=86); index['books']=dict(a='books_a.jpg',n=None,s=2048,al=False)
json.dump(index,open(B+'tex.json','w')); print(len(done),'materiali',f'{tot/1e6:.1f} MB'); print('trasparenze:',[k for k,v in index.items() if v['al']]); print('ruvidita da:',{(m['files'] or {}).get('rough','-').split('/')[-1] for n,m in list(J['mats'].items())[:0]})
