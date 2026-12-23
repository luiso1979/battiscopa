"""il cielo fuori dalla finestra: palermo_square -> game/assets/tex/cielo.jpg, radice quadrata della luce (il gioco la rieleva al quadrato)"""
from radice import RADICE
import cv2, numpy as np
from PIL import Image
h=cv2.imread(RADICE+'assets_src/hdri/palermo_square_2k.hdr',cv2.IMREAD_UNCHANGED)[...,::-1]
Image.fromarray((np.sqrt(np.clip(h,0,1))*255).astype('u1')).save(RADICE+'game/assets/tex/cielo.jpg',quality=86); print('cielo',h.shape[1],h.shape[0])
