"""gioca il gioco vero senza finestra. python play.py prefisso larghezza altezza passo passo ...
passi: casa:nome | act:nome[=valore] | giro:x,y,z,tx,ty,tz,campo:nome[:fotogrammi] | sim:secondi | foto:nome[:fotogrammi] | js:codice | dom:nome"""
import os; RADICE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import asyncio, base64, sys, subprocess, time, os
from playwright.async_api import async_playwright
from chrome import avvio
P,W,H=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); ST=sys.argv[4:]
HELP="""
window.sim=(s,dt=1/60)=>{ const n=Math.round(s/dt); for(let i=0;i<n;i++) app.tick(dt); const c=app.G.cars[0]; return `${app.mode}/${app.G.state} t=${app.G.time.toFixed(1)} s=${c.s.toFixed(1)} v=${c.speed.toFixed(1)} pos=${c.pos} giro=${c.lap}`; };
window.to=(s,lap=0)=>{ const G=app.G,c=G.cars[0]; let n=0; while((c.lap<lap||c.s<s||c.s>s+3)&&n++<9000) app.tick(1/60); return `${G.state} t=${G.time.toFixed(1)} s=${c.s.toFixed(1)} v=${c.speed.toFixed(1)} pos=${c.pos} giro=${c.lap} z=${c.p[2].toFixed(2)}`; };
window.foto=async(w,h,n)=>{ const {device,texture}=await import('/src/gpu.js'); const R=app.R; app.fit=()=>{ R.opt.scale=+(window.SC??1); R.layout(w,h,app.nv,app.o.dir); }; app.fit(); const T=texture(w,h,R.cf,1|16),v=T.createView(); const t0=performance.now(); for(let i=0;i<n;i++){ const c=app.tick(1/60); app.draw(c,1/60,v); await device.queue.onSubmittedWorkDone(); } const ms=(performance.now()-t0)/n;
 const bpr=Math.ceil(w*4/256)*256,B=device.createBuffer({size:bpr*h,usage:9}),e=device.createCommandEncoder(); e.copyTextureToBuffer({texture:T},{buffer:B,bytesPerRow:bpr},[w,h]); device.queue.submit([e.finish()]); await B.mapAsync(1); const a=new Uint8Array(B.getMappedRange()),o=new Uint8ClampedArray(w*h*4),s=R.cf==='bgra8unorm'; for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=y*bpr+x*4,j=(y*w+x)*4;o[j]=a[i+(s?2:0)];o[j+1]=a[i+1];o[j+2]=a[i+(s?0:2)];o[j+3]=255;} const cv=document.createElement('canvas'); cv.width=w; cv.height=h; cv.getContext('2d').putImageData(new ImageData(o,w,h),0,0); cv.id='foto'; cv.style='position:fixed;inset:0;width:100%;height:100%;z-index:-1'; document.getElementById('foto')?.remove(); document.getElementById('c').style.visibility='hidden'; document.body.prepend(cv); document.body.style.background='none'; T.destroy(); return ms.toFixed(0)+' ms'; };
"""
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(**avvio())
        cx=await b.new_context(viewport=dict(width=W,height=H),has_touch=bool(os.environ.get('TOUCH'))); pg=await cx.new_page(); seen=set()
        def log(m):
            t=m.text[:600]
            if t not in seen and len(seen)<8 and m.type!='warning' and 'favicon' not in t and '404' not in t: seen.add(t); print('·',m.type,t,flush=True)
        pg.on('console',log); pg.on('pageerror',lambda e:print('! ',(str(e)+' '+str(getattr(e,'stack','')))[:900],flush=True)); await pg.goto('http://localhost:8124/index.html?prova=1'); await pg.wait_for_function('!!window.app'); await pg.evaluate("window.__checkShaders=true"); t=time.time()
        ok=await pg.evaluate('app.boot()'); print('avvio',ok,f'{time.time()-t:.1f}s',flush=True); await pg.evaluate(HELP+';0')
        for s in ST:
            k,_,v=s.partition(':'); t=time.time()
            if k=='act': a,_,x=v.partition('='); r=await pg.evaluate("([a,x])=>{app.act(a,x||undefined);return app.mode}",[a,x])
            elif k=='casa': r=await pg.evaluate(f"app.apri('{v}').then(()=>app.M.nome+' '+(app.R.J.chunks.reduce((a,c)=>a+c.n,0)/3|0)+' triangoli')")
            elif k=='giro': # ripresa libera della casa, senza cruscotto
                a,n,*q=v.split(':'); a=[float(t) for t in a.split(',')]; r=await pg.evaluate(f"""(async()=>{{ const V=app.gio[0].C,t0=V.tour; app.mode='menu'; app.back='menu'; app.ui.viste(1); app.nv=1; V.tour=()=>({{...V.basis({a[:3]},{a[3:6]}),fov:{a[6]}*Math.PI/180,focus:{a[7] if len(a)>7 else 2.2},aperture:{a[8] if len(a)>8 else 1.2},shutter:0,fade:1,at:{a[3:6]}}}); document.body.dataset.s='foto'; document.querySelectorAll('.foglio').forEach(e=>e.hidden=true); app.R.cutAll(); const ms=await foto({W},{H},{q[0] if q else 6}); V.tour=t0; return ms; }})()"""); await pg.wait_for_timeout(60); await pg.screenshot(path=f'{P}{n}.jpg',type='jpeg',quality=90)
            elif k=='sim': r=await pg.evaluate(f'sim({v})')
            elif k=='to': r=await pg.evaluate(f'to({v})')
            elif k=='file': r=await pg.evaluate('(async()=>{'+open(v).read()+'})()')
            elif k=='js': r=await pg.evaluate(v)
            elif k=='foto':
                q=v.split(':'); r=await pg.evaluate(f"foto({W},{H},{q[1] if len(q)>1 else 6})"); await pg.wait_for_timeout(60); await pg.screenshot(path=f'{P}{q[0]}.jpg',type='jpeg',quality=90)
            elif k=='dom': await pg.screenshot(path=f'{P}{v}.jpg',type='jpeg',quality=88); r=''
            print(s[:60],'->',r,f'{time.time()-t:.1f}s',flush=True)
        await b.close()
srv=subprocess.Popen([sys.executable,'-m','http.server','8124','--directory',RADICE+'game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(.7)
try: asyncio.run(asyncio.wait_for(main(),float(os.environ.get('LIMIT','560'))))
except asyncio.TimeoutError: print('TEMPO SCADUTO')
finally: srv.kill()
