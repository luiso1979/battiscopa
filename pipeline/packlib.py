"""contenitore: [u32 lunghezza][JSON][blocchi], tutto in gzip. Numeri interi con differenze e byte separati, cosi si comprimono bene."""
import numpy as np, json, gzip, struct, base64
def zz(d): d=d.astype('i8'); return ((d<<1)^(d>>63)).astype('u8')
def planes(u,nb): return np.concatenate([((u>>(8*i))&255).astype('u1') for i in range(nb)])
class Pack:
    def __init__(s): s.h={}; s.b=[]; s.n=0
    def raw(s,name,a): a=np.ascontiguousarray(a); d=a.tobytes(); s.h[name]=dict(o=s.n,l=len(d),t=a.dtype.str[1:],s=list(a.shape)); s.b.append(d); s.n+=len(d)
    def ints(s,name,a,bits):
        """a: (n,k) interi; differenze lungo n modulo 2^bits"""
        a=a.astype('i8').reshape(len(a),-1); nb=bits//8; mod=1<<bits; d=np.diff(a,axis=0,prepend=np.zeros((1,a.shape[1]),'i8')); d=((d+mod//2)%mod)-mod//2; d=planes(zz(d).T.ravel()&(mod-1),nb).tobytes(); s.h[name]=dict(o=s.n,l=len(d),e='d',b=bits,s=[int(a.shape[0]),int(a.shape[1])]); s.b.append(d); s.n+=len(d)
    def img(s,name,a,bits):
        """immagine intera (h,w): differenza dal gradiente dei vicini"""
        a=a.astype('i8'); p=np.zeros_like(a); p[1:,1:]=a[1:,:-1]+a[:-1,1:]-a[:-1,:-1]; p[0,1:]=a[0,:-1]; p[1:,0]=a[:-1,0]; mod=1<<bits; d=((a-p+mod//2)%mod)-mod//2; d=planes(zz(d).ravel()&(mod-1),bits//8).tobytes(); s.h[name]=dict(o=s.n,l=len(d),e='g',b=bits,s=list(a.shape)); s.b.append(d); s.n+=len(d)
    def save(s,p,meta=None):
        """p.bin per le prove e p.bin.json per il gioco: base64 in una stringa JSON, cosi qualunque ospite lo serve come una pagina normale"""
        h=json.dumps(dict(b=s.h,meta=meta or {}),separators=(',',':')).encode(); h+=b' '*((-len(h)-4)%8); d=struct.pack('<I',len(h))+h+b''.join(s.b); z=gzip.compress(d,9,mtime=0); open(p+'.json','w').write(json.dumps(base64.b64encode(z).decode())); print(p.split('/')[-1],f'{len(d)/1e6:.1f} -> {len(z)/1e6:.2f} MB'); return len(z)
def rgb9e5(c):
    c=np.clip(np.nan_to_num(c),0,65408).astype('f8'); m=np.maximum(c.max(-1),1e-12); e=np.maximum(-16,np.floor(np.log2(m)))+1+15; e=np.maximum(e,0); d=2.0**(e-15-9); mm=np.floor(m/d+.5); e=np.where(mm==512,e+1,e); d=2.0**(e-15-9); q=np.clip(np.floor(c/d[...,None]+.5),0,511).astype('u4'); return q[...,0]|q[...,1]<<9|q[...,2]<<18|e.astype('u4')<<27
