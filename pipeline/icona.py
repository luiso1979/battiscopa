"""l'icona del programma: il Buggy visto dall'alto che sgomma sul nastro giallo dei menu. -> desktop/icona.png (Windows, Linux), desktop/icona_mac.png (col margine che vuole macOS)
python icona.py [campioni]"""
import sys; N=int(sys.argv[1]) if len(sys.argv)>1 else 200; sys.argv=[sys.argv[0],'tutto']
from banco import *
import cairo
L_=1024; X0,Y0=AUTO_XY; GIRO=-38; CAMPO=.318
def auto():
    foglio('terra',X0-1,Y0-1,X0+1,Y0+1,0,kit.material('crema')); L=gruppo(vettura,'buggy_0'); metti(L,X0,Y0,GIRO,.0004)
    nt=bpy.data.materials['livrea'].node_tree; b=nt.nodes['Principled BSDF']; [nt.nodes.remove(q) for q in list(nt.nodes) if q.type=='TEX_IMAGE']; im=nt.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(RADICE+'game/assets/tex/livrea_0.jpg',check_existing=True); uv=nt.nodes.new('ShaderNodeUVMap'); nt.links.new(uv.outputs[0],im.inputs[0]); nt.links.new(im.outputs[0],b.inputs['Base Color'])
    vernici.SQUADRA=(.62,.06,.05); vernici.cicli('nessuna'); sc=luce(); sc.world.node_tree.nodes['Background'].inputs[1].default_value=.38; sc.view_settings.exposure=.20; sc.cycles.samples=N; r=sc.render; r.resolution_x=r.resolution_y=L_; r.film_transparent=True; bpy.data.objects['terra'].is_shadow_catcher=True
    sc.camera.data.ortho_scale=CAMPO; sc.camera.location=(X0+.004,Y0+.002,2); r.filepath=TMP+'icona.png'; bpy.ops.render.render(write_still=True); return Image.open(TMP+'icona.png')
def fondo():
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,L_,L_); c=cairo.Context(s); m,r=22,205; c.new_path()
    for x,y,a in((L_-m-r,m+r,-90),(L_-m-r,L_-m-r,0),(m+r,L_-m-r,90),(m+r,m+r,180)): c.arc(x,y,r,math.radians(a),math.radians(a+90))
    c.close_path(); c.clip_preserve(); g=cairo.LinearGradient(0,0,0,L_); g.add_color_stop_rgb(0,1,.835,.24); g.add_color_stop_rgb(1,.925,.70,.08); c.set_source(g); c.fill()
    q=random.Random(4) # grana del nastro di carta
    for _ in range(150): x=q.uniform(0,L_); c.set_source_rgba(*((1,1,1,.07) if q.random()<.5 else (.35,.22,0,.05))); c.set_line_width(q.uniform(1,5)); c.move_to(x,0); c.line_to(x+q.uniform(-16,16),L_); c.stroke()
    a=math.radians(GIRO); k=L_/CAMPO; f=(-math.sin(a),math.cos(a)); d=(f[1],-f[0]); P=lambda u,v:(L_/2+(f[0]*u+d[0]*v-.004)*k,L_/2-(f[1]*u+d[1]*v-.002)*k)
    for lato in(-1,1): # le due sgommate: partono dalle ruote dietro e curvano via
        T=[(-.085-t*.30,lato*.066+t*t*.17) for t in np.linspace(0,1,60)]
        for i in range(len(T)-1): (x0,y0),(x1,y1)=P(*T[i]),P(*T[i+1]); c.set_source_rgba(.10,.07,.03,.62*(1-i/70)); c.set_line_width(k*.030); c.move_to(x0,y0); c.line_to(x0+(x1-x0)*.80,y0+(y1-y0)*.80); c.stroke()
    s.flush(); a=np.ndarray((L_,L_,4),'u1',s.get_data())[:,:,[2,1,0,3]].copy(); return Image.fromarray(a,'RGBA')
if __name__=='__main__':
    a=auto(); f=fondo(); m=f.getchannel('A'); im=Image.alpha_composite(f,a); im.putalpha(m); D=RADICE+'desktop/'; im.save(D+'icona.png'); g=Image.new('RGBA',(L_,L_)); q=im.crop((22,22,L_-22,L_-22)).resize((824,824),Image.LANCZOS); g.paste(q,(100,100)); g.save(D+'icona_mac.png'); print('icona')
