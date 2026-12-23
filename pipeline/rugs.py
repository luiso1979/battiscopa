"""disegni dei tappeti: 1 berbero, 2 zerbino, 3 guida, 4 tondo della camera -> tex/tappeto_N.jpg"""
from radice import RADICE
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, math
O=RADICE+'game/assets/tex/'; rng=np.random.default_rng(4)
def nz(h,w,s): return np.asarray(Image.fromarray((rng.random((max(2,h//s),max(2,w//s)))*255).astype('u1')).resize((w,h),Image.BICUBIC),'f4')/255
def save(a,n): Image.fromarray(np.clip(a,0,255).astype('u1')).save(f'{O}tappeto_{n}.jpg',quality=88)
S=1024; y,x=np.mgrid[0:S,0:S].astype('f4'); u=x/S*3.0; v=y/S*1.7      # metri
wob=.020*(nz(S,S,90)-.5)*2+.008*(nz(S,S,24)-.5)*2; per=.62; p=(u+wob)/per; q=(v+wob)/ (per*1.05); d1=np.abs(((p+q)%1)-.5); d2=np.abs(((p-q)%1)-.5); ln=np.minimum(.5-d1,.5-d2)*per*.72; k=np.clip((ln-.010)/.005,0,1); base=np.array([226,216,198])*(.93+.10*nz(S,S,6)[...,None]+.05*nz(S,S,160)[...,None]); dark=np.array([58,52,50])*(.9+.3*nz(S,S,5)[...,None]); save(dark*(1-k[...,None])+base*k[...,None],1)
im=Image.new('RGB',(S,S),(128,92,56)); d=ImageDraw.Draw(im); d.rectangle([40,40,S-40,S-40],outline=(52,38,28),width=26); t=Image.new('L',(1400,300)); ImageDraw.Draw(t).text((20,10),'permesso?',font=ImageFont.truetype(RADICE+'assets_src/fonts/Pacifico-Regular.ttf',200),fill=255); t=t.crop(t.getbbox()).resize((820,430)); t=t.rotate(-90,expand=True).resize((470,820)); im.paste((46,34,26),(S//2-235,S//2-410),t); save(np.asarray(im,'f4')*(.75+.5*nz(S,S,3)[...,None]),2)
a=np.zeros((S,S,3),'f4'); m=y/S*.58; X=x/S*2.6; cols=[(38,54,92),(168,58,42),(222,196,150),(196,142,58),(60,92,84)]; b=(np.abs(m-.29)/.29); idx=np.select([b>.93,b>.84,b>.80,b>.70,b>.66],[0,1,2,0,3],default=-1); z=np.abs(((X*4.2)%1)-.5)*2; field=np.where(b*.9<z*.62,1,np.where(b*.9<z*.62+.10,2,0)); i=np.where(idx>=0,idx,field)
for k,c in enumerate(cols): a[i==k]=c
save(a*(.82+.34*nz(S,S,4)[...,None]),3)
r=np.hypot(x/S-.5,y/S-.5)*2+.012*(nz(S,S,40)-.5); cols=[(236,226,206),(222,120,84),(236,226,206),(238,188,84),(236,226,206),(92,150,160),(236,226,206),(74,92,128)]; i=np.clip((r*8),0,7).astype(int); a=np.array(cols,'f4')[i]; save(a*(.86+.26*nz(S,S,4)[...,None]),4)
