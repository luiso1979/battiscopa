"""piante in build/ -> game/assets/mappe/<casa>_pianta_<n>.jpg"""
from radice import RADICE
import cv2, os, glob, sys
for h in sys.argv[1:] or ['casa','loft','cantiere','villetta','casale','baita','villa']:
    for p in sorted(glob.glob(RADICE+('build/' if h=='casa' else f'build/{h}/')+'pianta_*.png')):
        a=cv2.imread(p); q=RADICE+f'game/assets/mappe/{h}_pianta_{p[-5]}.jpg'; cv2.imwrite(q,a,[cv2.IMWRITE_JPEG_QUALITY,82,cv2.IMWRITE_JPEG_PROGRESSIVE,1,cv2.IMWRITE_JPEG_OPTIMIZE,1]); print(q,a.shape,os.path.getsize(q)//1000,'kB')
