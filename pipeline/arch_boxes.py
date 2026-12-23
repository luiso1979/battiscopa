"""scatole invisibili per gli urti: muri con le porte, tende raccolte, vetri"""
import numpy as np
H=.95
def boxes():
    L=[]; A=lambda x0,x1,y0,y1,z0=-.05,z1=H:L.append((x0,x1,y0,y1,z0,z1))
    b=.013 # battiscopa
    def wall(ax,a,c,r0,r1,holes):
        cuts=[r0]; 
        for h in sorted(holes): cuts+=[h[0],h[1]]
        cuts.append(r1)
        for u,v in zip(cuts[::2],cuts[1::2]): A(a-b,c+b,u,v) if ax==0 else A(u,v,a-b,c+b)
    wall(0,4.48,4.60,-.35,4.32,[(1.35-.415,1.35+.415)]); wall(1,4.2,4.32,-.35,4.6,[(.72-.39,.72+.39)]); wall(1,5.2,5.32,4.6,12.35,[(10.55-.44,10.55+.44)]); wall(1,7.38,7.50,1.4,7.02,[]); wall(0,1.4,1.52,4.32,7.5,[]); wall(0,6.9,7.02,5.32,9.25,[(8.1-.415,8.1+.415)])
    A(-.5,b,-.5,9.4); A(-.5,12.5,8.9-b,9.4); A(12-b,12.5,-.5,9.4); 
    for u,v in ((-.5,5.3),(7.1,8.5),(10.3,12.5)): A(u,v,-.6,b)
    A(5.2,7.2,-.6,-.13); A(8.4,10.4,-.6,-.13)
    for u,v in ((4.90,5.44),(6.98,7.50),(8.10,8.64),(10.18,10.70)): A(u,v,.03,.18)
    P=[];F=[]
    for i,(x0,x1,y0,y1,z0,z1) in enumerate(L):
        P+=[(x,y,z) for z in(z0,z1) for y in(y0,y1) for x in(x0,x1)]; F+=[[q+8*i for q in t] for t in((0,2,1),(1,2,3),(4,5,6),(5,7,6),(0,1,4),(1,5,4),(2,6,3),(3,6,7),(0,4,2),(2,4,6),(1,3,5),(3,7,5))]
    return np.array(P,'f4'),np.array(F,'i4')
