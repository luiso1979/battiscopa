"""registra il suono di una gara simulata in tempo reale e ne fa lo spettrogramma"""
import os; RADICE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import asyncio, base64, sys, subprocess, time
from playwright.async_api import async_playwright
from chrome import avvio
JS="""async()=>{ const S=app.snd; S.start(); const x=S.x; await x.resume(); const d=x.createMediaStreamDestination(); S.master.connect(d); const an=x.createAnalyser(); an.fftSize=2048; S.master.connect(an); const M=new MediaRecorder(d.stream,{mimeType:'audio/webm;codecs=opus',audioBitsPerSecond:128000}), C=[]; M.ondataavailable=e=>C.push(e.data); const done=new Promise(r=>M.onstop=r); app.o.solo=false; app.G.setup(0,3,1); app.begin(); const c=app.G.cars[0]; c.auto=true; c.skill=.74; M.start(); const t0=performance.now(); let last=t0, peak=0, log=[]; const b=new Float32Array(2048); const ev={}; const oe=S.event.bind(S); S.event=(e,G,cam)=>{ ev[e.t]=(ev[e.t]??0)+1; if(e.c===c||e.t==='beep'||e.t==='go') log.push(((performance.now()-t0)/1000).toFixed(1)+' '+e.t+(e.k?':'+e.k:'')); oe(e,G,cam); }; await new Promise(res=>{ const f=()=>{ const n=performance.now(); app.tick(Math.min(.05,(n-last)/1000)); last=n; an.getFloatTimeDomainData(b); for(const v of b) peak=Math.max(peak,Math.abs(v)); if(n-t0<24000) setTimeout(f,16); else res(); }; f(); }); M.stop(); await done; const u=new Uint8Array(await new Blob(C).arrayBuffer()); let q=''; for(let i=0;i<u.length;i+=32768) q+=String.fromCharCode(...u.subarray(i,i+32768)); return {q:btoa(q),peak,ev,log:log.slice(0,60).join(' | '),state:x.state,rate:x.sampleRate}; }"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(**avvio('--autoplay-policy=no-user-gesture-required')); pg=await b.new_page(); pg.on('pageerror',lambda e:print('! ',str(e)[:500])); pg.on('console',lambda m:print('·',m.text[:300]) if m.type=='error' and '404' not in m.text else None)
        await pg.goto('http://localhost:8125/index.html?prova=1'); await pg.wait_for_function('!!window.app'); print(await pg.evaluate('app.boot()')); r=await pg.evaluate(JS); open(RADICE+'work/gara.webm','wb').write(base64.b64decode(r.pop('q'))); print(r); await b.close()
srv=subprocess.Popen([sys.executable,'-m','http.server','8125','--directory',RADICE+'game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(.6)
try: asyncio.run(asyncio.wait_for(main(),150))
finally: srv.kill()
