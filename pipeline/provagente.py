"""guarda una persona gia fatta (build/gente/<nome>.blend) con Cycles: python provagente.py uscita.jpg nome [viste: tutta,terra,piedi,mani,dietro,testa] [campioni]"""
import sys; from radice import RADICE
import bpy, math, json, numpy as np, cv2; import provacorpo as pc, kit
out,nome=sys.argv[1],sys.argv[2]; viste=(sys.argv[3] if len(sys.argv)>3 else 'tutta,terra,piedi').split(','); spp=int(sys.argv[4]) if len(sys.argv)>4 else 24
bpy.ops.wm.open_mainfile(filepath=RADICE+f'build/gente/{nome}.blend'); J=json.load(open(RADICE+f'build/gente/{nome}.json')); A=J['alto']
kit.MATS['piano']=kit.T_((.36,.24,.14),'oak_veneer_01',.8,rough=.6); kit._tinte(); kit.quad('piano',[(-3,-3,0),(3,-3,0),(3,3,0),(-3,3,0)],'piano'); L=[]
V={'tutta':((.9,2.9,1.0),(0,0,A*.52),50,600,900),'terra':((.42,.95,.10),(0,.05,.34),30,800,900),'piedi':((.30,.62,.17),(0,.06,.07),42,900,900),'mani':((.35,.95,1.35),(0,.25,1.05),50,900,900),'dietro':((-.9,-2.6,.6),(0,0,A*.5),50,600,900),'testa':((.3,.85,A-.25),(0,.05,A-.13),60,900,900)}
for v in viste: a,b,f,w,h=V[v]; pc.scena(f'/tmp/f/_p_{nome}_{v}.png',a,b,w,h,f,spp); L.append(cv2.imread(f'/tmp/f/_p_{nome}_{v}.png'))
cv2.imwrite(out,np.hstack(L),[1,90])
