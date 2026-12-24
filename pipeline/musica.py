"""un brano per casa, piu menu, box, boss e finale: taglia, chiude il giro sulla battuta, pareggia il volume -> game/assets/musica/. python musica.py [nomi]
Tutto di Komiku e Loyalty Freak Music (la stessa persona), CC0 dichiarata sul suo sito, scaricato dai suoi album su archive.org in assets_src/musica (fetch.py musica)"""
from radice import RADICE
import numpy as np, subprocess, sys, os, json, re
SR=44100; A=RADICE+'assets_src/musica/'; O=RADICE+'game/assets/musica/'
KART,NATALE,HALLO,ROLLER,ROBOT='komiku-incredible-kart-game','loyalty-freak-music-holiday-season-songs','LoyaltyFreakMusic-WitchyBattySpookyHalloweenInSeptember','LoyaltyFreakMusic-ROLLERDISCODANCEDANCE','ROBOTDANCE'
H='Loyalty Freak Music - '
# nome: album, file, da dove comincia, inizio e fine del giro (secondi del brano originale; niente giro = si suona una volta sola)
BRANI=dict(
    menu=(KART,'Title screen !.mp3',59.06,59.06,155.06), box=(KART,'Choose your kart !.mp3',0,0,41.7391), boss=(KART,'Boss Fight Circuit.mp3',0,7.56,111.3436), vinci=(KART,'You Win !! Impressive !!.mp3',0), perdi=(KART,'You lose... Thanks for participating !!.mp3',0),
    casa=(KART,"Rock'n Roll Circuit.mp3",0,0,92.16), loft=(ROBOT,H+'ROBOT DANCE ! - 02 High Technologic Beat Explosion.flac',54.8571,54.8571,192.0), cantiere=(KART,'Punk Rock Circuit.mp3',0,8.4,88.4),
    villetta=(ROLLER,H+'ROLLER DISCO DANCE DANCE - 05 Grab A Partner.flac',0,59.0769,118.1538), casale=(KART,'Country Circuit.mp3',0,0,102.4), baita=(NATALE,H+'HOLIDAY SEASON SONGS !! - 02 Hyper Jingle Bells.mp3',0,0,104.2105), villa=(HALLO,H+'Witchy, Batty, Spooky, Halloween in September !! - 01 Monster Parade.flac',0,0,109.7143))
def leggi(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',A+f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').reshape(-1,2).astype('f8')
def lufs(x): e=subprocess.run(['ffmpeg','-hide_banner','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','ebur128','-f','null','-'],input=x.astype('f4').tobytes(),capture_output=True).stderr.decode(); return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1])
def limita(x,m=.94):
    """abbassa solo i picchi, con un ritardo di pochi millesimi"""
    p=np.abs(x).max(1); n=int(.004*SR); from_=np.lib.stride_tricks.sliding_window_view(np.pad(p,(n,n),mode='edge'),2*n+1).max(1); g=np.minimum(1,m/np.maximum(from_,1e-9)); g=np.convolve(np.pad(g,(n,n),mode='edge'),np.hanning(2*n+1)/np.hanning(2*n+1).sum(),'valid'); return x*g[:,None]
def fai(n):
    al,f,da,*g=BRANI[n]; x=leggi(f); a=int(da*SR); c=int(.012*SR); J={}
    if g:
        i,e=int(g[0]*SR),int(g[1]*SR); y=x[a:min(len(x),e+c)].copy(); y=np.concatenate([y,np.zeros((max(0,e+c-a-len(y)),2))]); t=np.linspace(0,1,c)[:,None]; k=e-a; q=i-a
        if i>=c: y[k-c:k]=y[k-c:k]*(1-t)+x[i-c:i]*t # negli ultimi millesimi entra gia l'attacco del giro dopo
        y=np.concatenate([y[:k],y[q:q+int(.2*SR)]]); J=dict(da=round(q/SR,5),a=round(k/SR,5))
        if a: y[:c]*=t
    else: y=x[a:].copy()
    y=limita(y*10**((-15-lufs(y))/20)); s=np.zeros((int(.2*SR),2)); s[int(.05*SR)]=.9; y=np.concatenate([s,y,np.zeros((int(.05*SR),2))]); os.makedirs(O,exist_ok=True)
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-c:a','libmp3lame','-b:a','128k','-write_xing','0',O+n+'.mp3'],input=y.astype('f4').tobytes(),check=True); print(f"{n:9s} {len(y)/SR:6.1f} s {os.path.getsize(O+n+'.mp3')//1024:5d} kB {J}"); return J
if __name__=='__main__':
    p=O+'brani.json'; T=json.load(open(p)) if os.path.exists(p) else {}
    for n in sys.argv[1:] or BRANI: T[n]=fai(n)
    json.dump(T,open(p,'w'),separators=(',',':'))
