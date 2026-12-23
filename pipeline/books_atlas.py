"""atlante delle copertine: 5 x 6 caselle da 409 x 341 (2048 x 2048)"""
from radice import RADICE
from PIL import Image
S=RADICE+'assets_src/books/'; P=['book_hardcover_01_cover','book_softcover_01_cover','catalogue_hardcover_01_cover','magazine_01_cover']
pick=['0:06','0:07','0:08','0:23','0:24','0:34','0:36','0:37','0:48','0:54','0:62','0:65','0:66','0:68','0:79','0:80','0:85','0:87','1:04','1:09','1:11','1:12','1:31','1:38','1:67','1:70','2:03','2:44','3:18','3:19']
W=Image.new('RGB',(2048,2048),(120,110,100)); cw,ch=2048/5,2048/6
for n,p in enumerate(pick):
    a,b=p.split(':'); im=Image.open(f'{S}{P[int(a)]}{b}.jpg').convert('RGB'); x0,x1=round((n%5)*cw),round((n%5+1)*cw); y0,y1=round((n//5)*ch),round((n//5+1)*ch); W.paste(im.resize((x1-x0,y1-y0),Image.LANCZOS),(x0,y0))
W.save(RADICE+'build/books.jpg',quality=93); print(len(pick))
