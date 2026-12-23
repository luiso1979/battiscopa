"""foto del gioco senza finestra. python shot.py uscita larghezza fotogrammi "x,y,z,tx,ty,tz,fov[,apertura]" ..."""
import os; RADICE=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
import asyncio, base64, sys, subprocess, time, json, os
from playwright.async_api import async_playwright
OUT,W,N=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); CAMS=[list(map(float,a.split(','))) for a in sys.argv[4:]]; H=W*9//16; PRE=os.environ.get('PRE','')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--enable-unsafe-webgpu','--use-webgpu-adapter=swiftshader','--enable-features=Vulkan','--use-vulkan=swiftshader','--ignore-gpu-blocklist','--no-sandbox','--js-flags=--max-old-space-size=4096'])
        pg=await b.new_page(viewport=dict(width=400,height=300)); seen=set()
        def log(m):
            t=m.text[:420]
            if t not in seen and len(seen)<5 and m.type!='warning': seen.add(t); print('·',m.type,t,flush=True)
        pg.on('console',log); pg.on('pageerror',lambda e:print('! ',str(e)[:900],flush=True)); await pg.goto(os.environ.get('URL','http://localhost:8123/test/shot.html')); await pg.wait_for_function('window.ready===1'); t=time.time()
        n=await pg.evaluate('boot()'); print('caricato',n,f'{time.time()-t:.1f}s',flush=True)
        if PRE: print(await pg.evaluate(PRE))
        for i,c in enumerate(CAMS):
            t=time.time(); s=await pg.evaluate(f"shoot({W},{H},camera({c[:3]},{c[3:6]},{c[6] if len(c)>6 else 62},{{aperture:{c[7] if len(c)>7 else 0}}}),{N})"); open(OUT.replace('.jpg',f'_{i}.jpg'),'wb').write(base64.b64decode(s)); print('foto',i,f'{time.time()-t:.1f}s',flush=True)
        if os.environ.get('PEEK'):
            d=await pg.evaluate("import('./tex.js').then(m=>m.peek("+os.environ['PEEK']+"))"); open(OUT.replace('.jpg','_peek.png'),'wb').write(base64.b64decode(d))
        await b.close()
srv=subprocess.Popen([sys.executable,'-m','http.server','8123','--directory',RADICE+'game'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(.7)
try: asyncio.run(asyncio.wait_for(main(),float(os.environ.get('LIMIT','420'))))
finally: srv.kill()
