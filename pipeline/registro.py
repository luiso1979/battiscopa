"""cio che la costruzione annota per i passi dopo: urti invisibili, superfici su cui si corre, finestre, lampade, fiamme. Finisce in build/<casa>/registro.json"""
import json
VOCI=('scatole','superfici','portali','luci','fiamme','sole','dentro','note')
REG={k:[] for k in VOCI}
def pulito(o):
    if isinstance(o,dict): return {k:pulito(v) for k,v in o.items()}
    if isinstance(o,(list,tuple)): return [pulito(v) for v in o]
    if hasattr(o,'__float__') and not isinstance(o,(int,bool)): return round(float(o),5)
    return o
def salva(p): json.dump(pulito(REG),open(p,'w'))
def leggi(p): return json.load(open(p))
def urto(x0,x1,y0,y1,z0=-.05,z1=.95): REG['scatole'].append(dict(b=[min(x0,x1),max(x0,x1),min(y0,y1),max(y0,y1),z0,z1]))
def urto_gir(cx,cy,a,hx,hy,z0=-.05,z1=.95): REG['scatole'].append(dict(g=[cx,cy,a,hx,hy,z0,z1]))
def sup(k,z=0,**q): REG['superfici'].append(dict(k=k,z=z,**q)) # campi come in game/src/world.js
def portale(o,a,b,verso): REG['portali'].append([o,a,b,verso])
def lampada(x,y,z,r,col,lotto=0): REG['luci'].append([lotto,x,y,z,r,list(col)])
def fiamma(x,y,z,s=1,k=0): REG['fiamme'].append([x,y,z,s,k]) # k 0 candela, 1 camino
def solatio(*b): REG['sole'].append(list(b)) # scatola x0,x1,y0,y1,z0,z1 da cui entra il sole
