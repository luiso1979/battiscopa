"""assi di rovere e marmette di graniglia ritagliate dalle scansioni a 8k: atlanti per i pavimenti (colore, normale+ruvidita)"""
from radice import RADICE
import numpy as np, random
from PIL import Image
Image.MAX_IMAGE_PIXELS=None; S=RADICE+'assets_src/floor8k/'; O=RADICE+'game/assets/tex/'; r=random.Random(5)
def atlas(src,out,n,m,cw,ch,px,py,ppm,tone,q=86):
    """n x m pezzi; cw,ch = misura del pezzo in metri; px,py = pixel per pezzo"""
    A=Image.open(f'{S}{src}_Diffuse.jpg').convert('RGB'); No=Image.open(f'{S}{src}_nor_gl.jpg').convert('RGB'); Ro=Image.open(f'{S}{src}_Rough.jpg').convert('L'); W,H=A.size; a=Image.new('RGB',(n*px,m*py)); d=Image.new('RGB',(n*px,m*py)); w,h=cw*ppm,ch*ppm; used=[]
    for i in range(n*m):
        for _ in range(400):
            x,y=r.uniform(0,W-w),r.uniform(0,H-h)
            if all(abs(x-u)>w*.85 or abs(y-v)>h*.7 for u,v in used): break
        used.append((x,y)); b=(x,y,x+w,y+h); at=((i%n)*px,(i//n)*py); a.paste(A.resize((px,py),Image.LANCZOS,box=b),at); nn=np.asarray(No.resize((px,py),Image.LANCZOS,box=b)).copy(); nn[...,2]=np.clip(np.asarray(Ro.resize((px,py),Image.LANCZOS,box=b),'f4')*.46,0,117); d.paste(Image.fromarray(nn),at)
    a=np.asarray(a,'f4')/255; a=np.clip(a*np.array(tone[0])+tone[1],0,1); Image.fromarray((a*255).astype('u1')).save(O+out+'_a.jpg',quality=q,optimize=True); d.save(O+out+'_n.jpg',quality=q-2,subsampling=0,optimize=True); print(out,a.mean((0,1)))
atlas('oak_veneer_01','parquet',12,1,.09,.54,340,2048,8192/1.83,((.93,.925,.93),.0))
atlas('terrazzo_tiles','graniglia',4,2,.248,.248,1000,1000,8192/2.0,((1.02,1.13,1.16),.10),84)
