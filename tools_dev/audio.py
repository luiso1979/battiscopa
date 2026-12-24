"""suona una gara senza finestra e senza aspettare: la fisica avanza a passi dentro un contesto audio fuori linea. python audio.py casa secondi [rumori] [musica] [forze diverse, in JSON] -> work/gara_<casa>.wav e i livelli"""
import os; RADICE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import asyncio, base64, sys, subprocess, time, re
from playwright.async_api import async_playwright
from chrome import avvio
CASA=sys.argv[1] if len(sys.argv)>1 else 'casa'; SEC=float(sys.argv[2]) if len(sys.argv)>2 else 30; VOL=float(sys.argv[3]) if len(sys.argv)>3 else .8; MUS=float(sys.argv[4]) if len(sys.argv)>4 else .7; PRIMA=sys.argv[5] if len(sys.argv)>5 else ''
JS="""async([casa,sec,vol,mus,prima])=>{ const S=app.snd; app.o.mappa=casa; await app.boot(); await S.prepara(); for(let i=0;i<200&&!(S.V1&&S.M?.id===casa);i++) await new Promise(r=>setTimeout(r,50)); for(const n of [S.M.musica??S.M.id,'vinci','perdi']) await S.brano(n);
 if(prima) Object.assign((await import('/src/sound.js')).FORZA,JSON.parse(prima)); const X=new OfflineAudioContext(2,48000*sec|0,48000); S.vol=vol; S.mus=mus; S.start(X); app.o.volume=vol; app.o.musica=mus; app.o.solo=false; app.o.due=false; app.o.laps=3; app.act('via'); app.G.cars[0].auto=true; app.G.cars[0].skill=.8; const V={}; const ev=S.event.bind(S); S.event=(e,G,c)=>{ V[e.t+(e.k?':'+e.k:'')]=(V[e.t+(e.k?':'+e.k:'')]??0)+1; ev(e,G,c); };
 const N=sec*60-2|0; for(let i=1;i<N;i++) X.suspend(i/60).then(()=>{ try{ app.tick(1/60); }catch(e){ if(!window.err) console.error(window.err=e.stack); } X.resume(); }); const b=await X.startRendering(), L=b.getChannelData(0), D=b.getChannelData(1), n=b.length, o=new Int16Array(n*2); for(let i=0;i<n;i++){ o[2*i]=Math.max(-1,Math.min(1,L[i]))*32767; o[2*i+1]=Math.max(-1,Math.min(1,D[i]))*32767; }
 const u=new Uint8Array(o.buffer); let s=''; for(let i=0;i<u.length;i+=32768) s+=String.fromCharCode(...u.subarray(i,i+32768)); return { q:btoa(s), V, stato:app.mode+'/'+app.G.state+' '+app.G.time.toFixed(1) }; }"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(**avvio('--autoplay-policy=no-user-gesture-required')); pg=await b.new_page(); pg.on('pageerror',lambda e:print('! ',str(e)[:500])); pg.on('console',lambda m:print('·',m.text[:400]) if m.type in('error','warning') and '404' not in m.text and 'powerPreference' not in m.text else None)
        await pg.goto('http://localhost:8125/index.html?prova=1'); await pg.wait_for_function('!!window.app'); r=await pg.evaluate(JS,[CASA,SEC,VOL,MUS,PRIMA]); os.makedirs(RADICE+'work',exist_ok=True); f=RADICE+f'work/gara_{CASA}.wav'; q=subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar','48000','-ac','2','-i','-',f],input=base64.b64decode(r.pop('q'))); print(r); e=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr; print(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1:],'LUFS; escursione',re.findall(r'LRA:\s+(-?[\d.]+) LU',e)[-1:],'; picco',re.findall(r'Peak:\s+(-?[\d.]+) dBFS',e)[-1:]); await b.close()
srv=subprocess.Popen([sys.executable,'-m','http.server','8125','--directory',RADICE+'game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(.6)
try: asyncio.run(asyncio.wait_for(main(),400))
finally: srv.kill()
