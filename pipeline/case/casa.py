"""l'appartamento: la prima casa"""
import numpy as np
DIM=(0,0,12,9); BANDE=[0]; LUCE='luce_day.bin'
SALTA=('floor','w_','ceil','facciata','balcone','battiscopa','spalletta','soglia','piastrelle','tenda','rampa','tappeto','guida','zerbino','tappeto2')
DENTRO=[(-99,12.345,-.345,99,-99,99)]
SOLE=dict(dir=(-.42,-.80,.42),col=(15,12.45,9.45),hdri='palermo_square_2k.hdr',k=2.5,tinta=(.97,1.0,1.06),max=8.0)
SCALE=dict(floor_parquet=(.92,.95,1.0),floor_tile=(1.35,1.45,1.5))
OPACHI=('soil','facade','wall_white','wall_sage','wall_blue','wall_ochre','tiles_wall','ceiling') # facce singole: contano anche da dietro
def passi():
    import arch,furn,pista
    return [('architettura',arch.build),('soggiorno',furn.soggiorno),('cucina',furn.cucina),('corridoio',furn.corridoio),('camera',furn.camera),('pista',pista.build)]
def dettaglio(m): z=m[:,2]; out=np.where(z<.5,.085,np.where(z<1.2,.15,.30)); return np.where((m[:,1]<-.4),.6,out)
def stanza(c): return np.where(c[:,1]<-.2,5,np.where((c[:,0]<4.54)&(c[:,1]<4.26),0,np.where((c[:,0]>=4.54)&(c[:,1]<5.26),1,np.where((c[:,0]>6.96)&(c[:,1]>=5.26),2,3)))) # i pezzi non passano da una stanza all'altra
def portali():
    import arch
    def win(ax,a,b,z0,z1): return ([a,-.36,z0],[b-a,0,0],[0,0,z1-z0]) if ax==1 else ([12.36,b,z0],[0,a-b,0],[0,0,z1-z0])
    return [(*win(1,*w),(0,1,0)) for w in (arch.FW1,arch.FW2,arch.KW)]+[(*win(0,*w),(-1,0,0)) for w in (arch.EW,arch.KIW)]+[([9.07,8.60,1.470],[1.11,0,0],[0,.03,0],(0,0,-1),(26,19,12))]
def luci(obj,P,objV):
    """(lotto, x, y, z, raggio, colore): lotto 0 sempre acceso, 1 si puo spegnere"""
    warm=np.array([1.0,.74,.46]); g=1.977; L=[(0,x,y,g,.20,warm*p) for x,y,p in ((8.72,6.55,5.2),(3.35,8.2,4.2),(.70,5.9,4.2))]+[(0,8.98,2.28,1.555,.036,warm*95),(0,4.72,7.68,1.13,.028,warm*110)]
    return L+[(0,*P[objV==i].mean(0),.012,warm*30) for i,o in enumerate(obj) if o['name']=='lucina']
def scatole():
    import arch_boxes; return arch_boxes.boxes()
URTI=dict(o=(-.12,-.18,0.),n=(816,616,50),s=.015)
