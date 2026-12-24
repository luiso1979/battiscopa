"""suoni veri: ritaglia registrazioni CC0 (assets_src/suoni) e ne fa una striscia per tutti e una per casa -> game/assets/suoni/<nome>.mp3 e .json
python suoni.py [comuni casa loft ...]   tempi in secondi dalla registrazione originale; provenienza in fonti_suoni.json, riportata in CREDITS.md da crediti.py"""
from radice import RADICE
import numpy as np, subprocess, sys, os, json, glob, functools
from scipy.signal import butter, sosfilt, sosfiltfilt
SR=44100; A=RADICE+'assets_src/suoni/'; O=RADICE+'game/assets/suoni/'; R=np.random.default_rng(7)
# ---------------------------------------------------------------- attrezzi
@functools.lru_cache(64)
def tutto(i): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',next(iter(glob.glob(f'{A}{i}.*'))),'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').astype('f8')
def leggi(i,a=0,b=None):
    x=tutto(i); x=x[max(0,int(a*SR)):int(b*SR) if b else None].copy(); assert len(x)>400 and np.abs(x).max()>1e-4,(i,a,b,'vuoto'); return x
filtro=lambda x,f,t='highpass',n=2:sosfilt(butter(n,np.minimum(f,SR*.49),t,fs=SR,output='sos'),x)
def forte(x,w=.03):
    """quanto si sente: energia piu alta in una finestra, con gli acuti che contano di piu e i bassi di meno"""
    y=filtro(x,120)+.8*filtro(x,1800,'highpass',1); n=max(1,int(w*SR)); e=np.convolve(y*y,np.ones(n)/n,'same'); return 10*np.log10(e.max()+1e-12)
medio=lambda x:10*np.log10(np.mean((filtro(x,120)+.8*filtro(x,1800,'highpass',1))**2)+1e-12)
def limita(x,m=.89): a=np.abs(x); k=np.where(a>m*.75,(m*.75+m*.25*np.tanh((a-m*.75)/(m*.25)))/np.maximum(a,1e-9),1); return x*k
def colpo(i,a,d,hp=45,db=-13,rate=1,coda=.35,netto=True):
    """un colpo solo: attacco netto, coda sfumata, tutti alla stessa forza"""
    x=leggi(i,a-.002,a+d+.09); x=filtro(x,hp); p=np.abs(x[:int(.16*SR)]).max()*.22; s=max(0,int(np.argmax(np.abs(x)>p))-int(.0025*SR)) if netto and d<.7 else 0; x=x[s:s+int(d*SR)]; n=len(x); k=int(n*coda); x[:44]*=np.linspace(0,1,min(44,n))[:len(x[:44])]; x[n-k:]*=np.cos(np.linspace(0,np.pi/2,k))**2
    if rate!=1: m=int(n/rate); x=np.interp(np.arange(m)*rate,np.arange(n),x)
    return limita(x*10**((db-forte(x))/20))
def piatto(x,w=.35,forza=.85):
    """toglie gli alti e bassi lenti, lascia quelli svelti"""
    n=int(w*SR); e=np.sqrt(np.convolve(np.pad(x*x,n,mode='reflect'),np.hanning(n)/np.hanning(n).sum(),'same')[n:-n]); return x*(np.median(e)/np.maximum(e,np.median(e)*.05))**forza
def giro(i,a,b,cr=.5,hp=40,db=-22,fl=0,lp=None,tono=False):
    """anello: la fine sfuma nell'inizio. tono: sceglie il punto in cui le due onde combaciano"""
    x=filtro(leggi(i,a,b),hp); x=filtro(x,lp,'lowpass') if lp else x; x=piatto(x,fl) if fl else x; c=int(cr*SR); n=len(x)-c
    if tono:
        s=x[:c]; best=(-9,0)
        for q in range(0,int(.03*SR)): z=x[n-q:n-q+c]; v=float(z@s/np.sqrt((z@z)*(s@s)+1e-12)); best=max(best,(v,q))
        n-=best[1]; w=np.linspace(0,1,c)
    else: w=None
    y=x[:n].copy(); z=x[n:n+c]; t=np.linspace(0,1,c); u,v=(w,1-w) if tono else (np.sin(t*np.pi/2),np.cos(t*np.pi/2)); y[:c]=y[:c]*u+z*v; return ('giro',limita(y*10**((db-medio(y))/20)))
def grana(pezzi,dur=2.6,g=.17,hp=60,db=-22,lp=None,sparsi=1.0):
    """tessitura continua da ritagli brevi: granelli presi a caso, su un anello che si richiude da solo"""
    P=[]; 
    for i,a,d in pezzi: x=filtro(leggi(i,a,a+d),hp); x=filtro(x,lp,'lowpass') if lp else x; x=piatto(x,.08,.7); P.append(x/np.sqrt(np.mean(x*x)+1e-12))
    N=int(dur*SR); n=int(g*SR); w=np.hanning(n); y=np.zeros(N); L=np.array([len(p)-n for p in P],'f8'); L=np.maximum(L,1); h=n//4
    for k in range(0,N,h):
        for _ in range(12): # salta i granelli quasi vuoti
            p=P[R.choice(len(P),p=L/L.sum())]; s=int(R.integers(0,max(1,len(p)-n))); q=p[s:s+n]
            if np.sqrt(np.mean(q*q))>.55: break
        j=(k+int(R.integers(-h//3,h//3)))%N; ix=(j+np.arange(len(q)))%N; y[ix]+=q*w[:len(q)]*(1 if R.random()<sparsi else .3)
    return ('giro',limita(y*10**((db-medio(y))/20)))
def stanza(i,d,lp=None):
    """risposta vera di un ambiente, resa stereo: a destra la stessa coda con le fasi un po' mescolate"""
    x=filtro(leggi(i,0,d),60); x=x*np.cos(np.linspace(0,np.pi/2,len(x)))**.5; X=np.fft.rfft(x,len(x)*2); f=np.arange(len(X)); fase=np.interp(f,np.arange(0,len(X)+60,60),R.uniform(-1.6,1.6,len(np.arange(0,len(X)+60,60)))); y=np.fft.irfft(X*np.exp(1j*fase))[:len(x)]; m=max(np.abs(x).max(),np.abs(y).max()); return [x/m*.8,y/m*.8]
# ---------------------------------------------------------------- cosa serve
def comuni(): return dict(
    # macchinina: ruote di una radiocomandata vera, fischio di un motorino a spazzole
    ruote=[giro(16031,.06,2.78,.35,hp=60,db=-20,fl=.4,tono=True)], motore=[giro(541908,.9,4.3,.4,hp=70,db=-20,tono=True)],
    r_legno=[grana([(570073,.35,2.9),(570065,.9,1.7),(420403,1.2,2.4)],3.2,.30,hp=50)], r_duro=[grana([(570027,1.0,2.4),(570025,1.1,1.6),(570031,.5,2.2)],3.2,.30,hp=50)], r_ghiaia=[giro(251662,4,8.2,.8,hp=70,fl=.5)], r_neve=[giro(612665,1,5.6,.9,hp=60,fl=.5)],
    s_gomma=[grana([(273381,7.14,.54),(273381,21.86,.30),(272105,13.64,.62),(272105,8.31,.48),(272537,21.18,.72),(272537,24.07,.33)],2.8,.16,hp=250)], s_stride=[grana([(567079,26.7,2.7),(567079,1.45,.6),(567079,18.2,.5)],2.6,.24,hp=300)], s_ghiaia=[grana([(267904,.08,1.05),(267904,6.70,1.1)],2.4,.2,hp=90)], s_stoffa=[grana([(464121,.12,9.5),(377859,1.55,3.4)],2.4,.18,hp=120)],
    # urti
    auto=[colpo(566117,0,.21),colpo(342536,.27,.24),colpo(342537,.18,.22),colpo(361659,.27,.17),colpo(342539,.28,.30)], atterra=[colpo(568428+k,0,.45,db=-14) for k in (0,1,3,5,6)],
    legno=[colpo(475193,12.03,.22),colpo(475193,18.03,.24),colpo(475194,2.02,.16),colpo(406273,0,.22),colpo(406275,0,.24),colpo(475272,14.03,.16)], legnetto=[colpo(215346,.10,.16),colpo(475273,32.37,.13),colpo(475273,34.26,.12),colpo(475273,44.26,.13)],
    plastica=[colpo(525099,0,.28),colpo(540369,0,.13),colpo(342536,.41,.18),colpo(233642,.01,.12)], secchio=[colpo(128618,4.54,.34),colpo(128618,14.42,.36),colpo(530130,19.52,.36)], cartone=[colpo(524842,11.37,.42),colpo(524842,14.02,.42),colpo(215476,.70,.3),colpo(215476,2.71,.26)],
    latta=[colpo(548247,.66,.30),colpo(548247,1.16,.26),colpo(200370,.50,.5),colpo(540198,0,.42)], bombola=[colpo(200376,.35,.12),colpo(200376,.85,.2),colpo(200371,.04,.2)], vetro=[colpo(485149,.04,.6),colpo(496083,4.0,.36),colpo(496083,1.51,.3),colpo(496083,3.0,.3)], cristallo=[colpo(549900,0,1.1,db=-16),colpo(485157,.04,.3,db=-16)],
    pietra=[colpo(476117,.01,.4),colpo(476117,2.0,.4),colpo(568424,0,.06),colpo(513001,9.99,.16)], tonfo=[colpo(209018,.04,.22,30),colpo(209012,.10,.2,30),colpo(209015,.04,.26,30)], zucca=[colpo(369881,9.40,.34,35),colpo(369881,1.95,.34,35)], tubo=[colpo(523287,.01,.34,40),colpo(523609,3.02,.34,40)],
    palla=[colpo(521825,13.09,.24,35),colpo(521825,1.95,.24,35),colpo(319785,0,.2,40)], tennis=[colpo(533410,4.57,.22),colpo(533410,2.56,.22)], gomma=[colpo(534111,.01,.32)], biglia=[colpo(628997,1.44,.14),colpo(628997,23.09,.14),colpo(628997,15.57,.16)], biglie=[colpo(503668,.45,1.15)],
    papera=[colpo(201285,1.77,.24),colpo(201285,.71,.2),colpo(201285,5.79,.2)], libro=[colpo(484897,.30,.24),colpo(484899,.52,.26),colpo(267482,0,.24)], paglia=[colpo(559082,2.17,.6,150),colpo(559082,10.19,.6,150)], scarpa=[colpo(411198,.20,.42),colpo(411198,6.12,.45)], neve=[colpo(378059,.05,.34),colpo(560961,.09,.3)],
    # cose da gara
    bip=[colpo(165991,0,.66,db=-15)], via=[colpo(165991,3.27,1.5,db=-14)], campana=[colpo(78969,.42,1.9,db=-15)], clic=[colpo(557505,.20,.05,db=-19),colpo(557506,1.17,.05,db=-19)], pila=[colpo(506532,1.15,.16),colpo(506531,6.81,.18),colpo(474584,12.40,.22)], pronto=[colpo(262770,.02,.4,db=-16)],
    sibilo=[colpo(473583,.05,.34,60,netto=False),colpo(495390,6.27,.42,80,netto=False)], spruzzo=[colpo(264483,13.46,.8,120),colpo(50623,12.03,.5,120)], radio=[colpo(561847,21.74,1.5,150),colpo(561847,2.73,1.5,150),colpo(561847,33.87,1.3,150)], disturbo=[giro(561848,1,5,.6,hp=120)], fuoco=[giro(558967,.3,9.3,1,hp=60)],
    e_salotto=stanza(585743,.6), e_scale=stanza(585738,.7), e_chiesa=stanza(585739,1.9), e_aperto=stanza(558823,.7))
CASE=dict(
    casa=lambda:dict(frigo=[giro(556369,.5,6.5,.8,hp=40)], citta=[giro(460439,6,23,2.5,hp=90,db=-24)], robot=[giro(495547,22.6,29.6,1,hp=90)], tocco=[colpo(530130,14.62,.26)]),
    loft=lambda:dict(ventola=[giro(465613,3,13,1.5,hp=40)], citta=[giro(465607,4,20,2.5,hp=90,db=-24)]),
    cantiere=lambda:dict(martello=[giro(209800,1.9,14.6,.9,hp=140,db=-24)], pneumatico=[colpo(337096,1.9,7.6,90,db=-18,coda=.12)], citta=[giro(465607,4,18,2.5,hp=90,db=-24)]),
    villetta=lambda:dict(grilli=[giro(482118,.2,18.6,1.5,hp=200,db=-24)]),
    casale=lambda:dict(campagna=[giro(521635,.5,24,3,hp=90,db=-24)], gallo=[colpo(593612,.28,2.2,300,db=-18,coda=.15)]),
    baita=lambda:dict(vento=[giro(577339,2,26,4,hp=60,db=-24)], trenino=[giro(44058,3,8.2,.6,hp=120)]),
    villa=lambda:dict(vento=[giro(181935,3,29,4,hp=80,db=-24)], grotta=[giro(553080,1,16.5,2.5,hp=50,db=-24)], tic=[colpo(393695,10.02,.16,150,db=-18),colpo(393695,23.75,.16,150,db=-18)], rintocco=[colpo(35687,24.57,5.5,60,db=-13,coda=.6)], civetta=[colpo(558214,.90,1.6,350,db=-18)],
        cigolio=[colpo(473577,.26,1.55,120,db=-15,coda=.12),colpo(104096,.05,2.3,120,db=-15)], legni=[colpo(506664,.13,.8,120,db=-17),colpo(506661,.12,1.2,120,db=-17)], strappo=[colpo(172622,.07,.26,150,netto=False),colpo(415202,2.08,.3,150)], topo=[colpo(154381,.58,.62,2500,db=-17,netto=False),colpo(397651,.28,.8,700,db=-17)], soffio=[colpo(406643,1.18,.34,120,netto=False),colpo(379469,.58,3.2,60,db=-15)]))
# ---------------------------------------------------------------- una striscia sola: colpetto di sincronia, poi un ritaglio dietro l'altro
def striscia(nome,V):
    out=[np.zeros(int(.1*SR))]; out[0][int(.05*SR)]=.9; t=len(out[0]); J={}
    for k,L in V.items():
        J[k]=[]
        for q in L:
            an=isinstance(q,tuple); x=q[1] if an else q; p=int(.07*SR)
            if an: x=np.concatenate([x[-p:],x,x[:p]])
            else: x=np.concatenate([x,np.zeros(int(.02*SR))])
            pre=np.zeros(int(.05*SR)); a=t+len(pre)+(p if an else 0); n=len(q[1]) if an else len(q); J[k].append([round((a-int(.05*SR))/SR,5),round(n/SR,5)]+([1] if an else [])); out+=[pre,x]; t+=len(pre)+len(x)
    y=np.concatenate(out+[np.zeros(int(.1*SR))]).astype('f4'); os.makedirs(O,exist_ok=True); br='112k' if nome=='comuni' else '96k'; r=subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-c:a','libmp3lame','-b:a',br,'-write_xing','0',O+nome+'.mp3'],input=y.tobytes(),capture_output=True); print(r.stderr.decode()[:300],end='')
    json.dump(J,open(O+nome+'.json','w'),separators=(',',':')); print(f"{nome:9s} {len(y)/SR:6.1f} s  {os.path.getsize(O+nome+'.mp3')//1024} kB  {sum(map(len,J.values()))} ritagli, {len(J)} voci")
if __name__=='__main__':
    for n in sys.argv[1:] or ['comuni',*CASE]: striscia(n,comuni() if n=='comuni' else CASE[n]())
