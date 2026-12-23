"""come si avvia Chrome per le prove. CHROME=percorso per sceglierlo a mano; SCHEDA=1 usa la scheda grafica vera invece del disegno fatto dal processore"""
import os, shutil, sys
MAC='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
def avvio(*altri):
    vera=os.environ.get('SCHEDA') or sys.platform=='darwin'; finta=['--use-webgpu-adapter=swiftshader','--enable-features=Vulkan','--use-vulkan=swiftshader','--no-sandbox']
    return dict(executable_path=os.environ.get('CHROME') or shutil.which('google-chrome') or shutil.which('chromium') or (MAC if os.path.exists(MAC) else None),args=['--enable-unsafe-webgpu','--ignore-gpu-blocklist','--js-flags=--max-old-space-size=4096',*([] if vera else finta),*altri])
