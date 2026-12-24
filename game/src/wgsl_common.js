// WGSL condiviso: tabelle, volume di luce, ombre, riflessi. Metri, z in alto; B = irradianza / pi.
export const FRAME = `diagnostic(off,derivative_uniformity);
struct Frame{ vp:mat4x4f, vpn:mat4x4f, vpp:mat4x4f, ivp:mat4x4f, sunM:mat4x4f, dynM:mat4x4f, cam:vec4f, sunD:vec4f, sunE:vec4f, res:vec4f, par:vec4f, foc:vec4f, sunS:vec4f, dynS:vec4f, fog:vec4f, camp:vec4f, spare:array<vec4f,2>, m0:vec4f, m1:vec4f, m2:vec4f, m3:vec4f, m4:vec4f, m5:vec4f, m6:vec4f, m7:vec4f };
// cam.w tempo; sunE.w cielo; par: fotogramma, passata (0 vista, 1 specchio, 2 sfera), lunghezza focale in pixel, numero di ostacoli; sunS: mezza larghezza, mezza altezza, profondita, 1/pixel; dynS idem; fog: raggi nell'aria, durata del fotogramma, forza della fiamma del camino
// m0: angolo e 1/misura del riquadro della mappa; m1: base bassa, soglia, base alta, numero di fasce; m2: passo del volume, luce che si spegne (0..1), numero di luci, quota dello specchio;
// m6: palla a specchi, posizione e forza (0 niente); m7: il solaio che la nasconde: aperto per x < m7.x oppure y > m7.y, a quota m7.z; tramezzo del piano di sopra a y m7.w
// m3: rettangolo fuori dal quale c'e il sole pieno; m4: rettangolo dei raggi nell'aria; m5: numero di sfere, strada di nastro (0 niente), notte, quanto e chiaro il cielo visto dalle finestre
struct Mat{ t:vec4f, e:vec4f, f:vec4f, g:vec4f }; // t: tinta, ruvidita; e: luce propria (negativa: si spegne con la seconda luce), metallo; f: rilievo, trasparenza della stoffa, pavimento speciale, foto (1 colore, 2 rilievo); g: velluto, vernice, segni (0 gomma, 1 neve, 2 terra), specchio
struct Probe{ lo:vec4f, hi:vec4f, c:vec4f, s0:vec4f, s1:vec4f }; // scatola della stanza, centro + luce, dove vale
struct Occ{ c:vec4f, x:vec4f, y:vec4f, z:vec4f }; // centro+raggio; assi + mezze misure
struct Lamp{ p:vec4f, d:vec4f, c:vec4f, q:vec4f, m:mat4x4f }; // fari: posizione+portata, verso+coseno, colore, riquadro dell'ombra (-1 senza), matrice
@group(0) @binding(0) var<uniform> F:Frame;
@group(0) @binding(1) var sLin:sampler;
@group(0) @binding(2) var sRep:sampler;
@group(0) @binding(3) var sCmp:sampler_comparison;
@group(0) @binding(4) var tLM:texture_2d_array<f32>;
@group(0) @binding(5) var tVR:texture_3d<f32>;
@group(0) @binding(6) var tVG:texture_3d<f32>;
@group(0) @binding(7) var tVB:texture_3d<f32>;
@group(0) @binding(8) var tSun:texture_depth_2d;
@group(0) @binding(9) var tVeil:texture_depth_2d;
@group(0) @binding(10) var tDyn:texture_depth_2d;
@group(0) @binding(11) var tEnv:texture_cube_array<f32>;
@group(0) @binding(12) var tMir:texture_2d<f32>;
@group(0) @binding(13) var<storage,read> mats:array<Mat>;
@group(0) @binding(14) var<storage,read> probes:array<Probe>;
@group(0) @binding(15) var<storage,read> occs:array<Occ>;
@group(0) @binding(16) var<storage,read> lamps:array<Lamp>;
@group(0) @binding(17) var tTrk:texture_2d<f32>;
@group(0) @binding(18) var tCar:texture_cube<f32>;
@group(0) @binding(19) var tHead:texture_depth_2d;
@group(0) @binding(20) var tStr:texture_2d<f32>;
const PI=3.14159265;
fn lum(c:vec3f)->f32{ return dot(c,vec3f(.2126,.7152,.0722)); }
fn sq(x:f32)->f32{ return x*x; }
fn sat(x:f32)->f32{ return clamp(x,0.,1.); }
fn ign(p:vec2f)->f32{ return fract(52.9829189*fract(dot(p,vec2f(.06711056,.00583715)))); }
fn noise(p:vec2f)->f32{ return ign(p+5.588238*(F.par.x%64.)); }
fn h21(p:vec2f)->f32{ var q=fract(p*vec2f(.1031,.1030)); q+=dot(q,q.yx+33.33); return fract((q.x+q.y)*q.y); }
fn h22(p:vec2f)->vec2f{ var q=fract(vec3f(p.xyx)*vec3f(.1031,.1030,.0973)); q+=dot(q,q.yzx+33.33); return fract((q.xx+q.yz)*q.zy); }
fn vn(p:vec2f)->f32{ let i=floor(p); let f=fract(p); let u=f*f*(3-2*f); return mix(mix(h21(i),h21(i+vec2f(1,0)),u.x),mix(h21(i+vec2f(0,1)),h21(i+vec2f(1,1)),u.x),u.y); }
fn fbm(p:vec2f)->f32{ return vn(p)*.5+vn(p*2.03+7.1)*.25+vn(p*4.1+3.7)*.125+vn(p*8.3+1.9)*.0625; }
struct SH{ r:vec4f, g:vec4f, b:vec4f };
// volume di luce: 8 quote per fascia (una o due), una o due luci in fila; la seconda si puo spegnere
fn volume(p:vec3f)->SH{ let hi=p.z>F.m1.y; let t=clamp((log2(1+max(p.z-select(F.m1.x,F.m1.z,hi),0)/.06)-.4)/.7,0.,7.); let u=vec3f((p.xy-F.m0.xy)*F.m0.zw,(t+.5+select(0.,8.,hi))*F.m2.x); var s=SH(textureSampleLevel(tVR,sLin,u,0),textureSampleLevel(tVG,sLin,u,0),textureSampleLevel(tVB,sLin,u,0)); if(F.m2.z>1){ let v=u+vec3f(0,0,.5); s.r+=textureSampleLevel(tVR,sLin,v,0)*F.m2.y; s.g+=textureSampleLevel(tVG,sLin,v,0)*F.m2.y; s.b+=textureSampleLevel(tVB,sLin,v,0)*F.m2.y; } return s; }
fn lightmap(u:vec2f)->vec3f{ var c=textureSampleLevel(tLM,sLin,u,0,0).rgb; if(F.m2.z>1){ c+=textureSampleLevel(tLM,sLin,u,1,0).rgb*F.m2.y; } return c; }
// dove si legge la mappa dei segni: con due piani, uno sopra l'altro nella stessa immagine
fn trkUV(w:vec3f)->vec2f{ let u=(w.xy-F.m0.xy)*F.m0.zw; if(F.m1.w>1){ return vec2f(u.x,(1-u.y+select(0.,1.,w.z>F.m1.y))*.5); } return vec2f(u.x,1-u.y); }
// la strada di nastro: colore e quanto copre. tStr porta coordinate (strada.js): coseno e seno della fase fra due frecce, scarto in mezze corsie / 1.25, piega con segno
fn nastro(w:vec3f)->vec4f{ let q=textureSampleLevel(tStr,sLin,trkUV(w),0); let d=q.z*1.25; let fv=fwidth(d)*.75+.004; let fp=length(vec2f(length(dpdx(q.xy)),length(dpdy(q.xy))))*.12+.002; if(F.m5.y<=0.||dot(q.xy,q.xy)<.4||min(abs(w.z-F.m1.x),abs(w.z-F.m1.z))>.6){ return vec4f(0); }
  let v=abs(d); let k=abs(q.w); let cur=k>.1; let p=fract(atan2(q.y,q.x)/6.2831853+1.); let S=smoothstep(vec4f(.84,.90,1.00,1.05)-vec4f(select(0.,.04,cur),select(0.,.05,cur),0,0)-fv,vec4f(.84,.90,1.00,1.05)-vec4f(select(0.,.04,cur),select(0.,.05,cur),0,0)+fv,vec4f(v));
  var c=vec3f(.012); var a=S.x*(1-S.w)*.85; let riga=S.y*(1-S.z); var t=vec3f(.80,.78,.72); if(cur){ let st=smoothstep(.5-fp*8.,.5+fp*8.,abs(fract(p*5.)-.5)*2.); t=mix(vec3f(.62,.025,.015),vec3f(.80,.78,.72),st); } c=mix(c,t,riga); a=max(a,riga);
  // frecce: una ogni periodo sui diritti, due e piu grosse nelle curve, dal giallo al rosso secondo quanto stringono
  let n=select(1.,2.,cur); let u=fract(p*n); let fu=fp*n; let hw=select(.40,.56,cur); let punta=.90-min(v/hw,1.4)*select(.30,.44,cur); let gr=select(.20,.36,cur); let b=select(.045,.07,cur);
  let f1=(1-smoothstep(hw-fv,hw+fv,v))*smoothstep(punta-gr-fu,punta-gr+fu,u)*(1-smoothstep(punta-fu,punta+fu,u)); let f0=(1-smoothstep(hw+.06-fv,hw+.06+fv,v))*smoothstep(punta-gr-b-fu,punta-gr-b+fu,u)*(1-smoothstep(punta+b-fu,punta+b+fu,u)); if(f0>0.){ let g=mix(vec3f(.86,.58,.03),vec3f(.86,.10,.02),sat((k-.35)*1.5)); c=mix(c,mix(vec3f(.012),g,f1/max(f0,1e-3)),f0); a=max(a,f0*.92); } return vec4f(c,a); }
fn shB(s:SH,n:vec3f)->vec3f{ let v=vec4f(.282095,.325735*n); return max(vec3f(dot(s.r,v),dot(s.g,v),dot(s.b,v)),vec3f(.0)); }
fn shDir(s:SH)->vec4f{ let d=.2126*s.r.yzw+.7152*s.g.yzw+.0722*s.b.yzw; let l=length(d); return vec4f(d/max(l,1e-6),sat(l/max(1e-6,1.7320508*(.2126*s.r.x+.7152*s.g.x+.0722*s.b.x)))); }
const PD=array<vec2f,16>(vec2f(-.942,-.399),vec2f(.946,-.769),vec2f(-.094,-.929),vec2f(.345,.294),vec2f(-.916,.458),vec2f(-.815,-.879),vec2f(-.383,.277),vec2f(.975,.756),vec2f(.443,-.975),vec2f(.537,-.474),vec2f(-.265,-.418),vec2f(.792,.191),vec2f(-.242,.997),vec2f(-.814,.914),vec2f(.200,.786),vec2f(.143,-.141));
// sole: mappa fissa della casa con penombra che cresce con la distanza, velo delle tende, mappa piccola delle cose che si muovono
fn sunFixed(w:vec3f,rot:f32,veil:bool)->f32{
  let q=F.sunM*vec4f(w,1); let uv=vec2f(q.x*.5+.5,.5-q.y*.5); if(any(uv<=vec2f(.001))||any(uv>=vec2f(.999))){ return select(0.,1.,any(w.xy<F.m3.xy)||any(w.xy>F.m3.zw)); }
  let dim=vec2f(textureDimensions(tSun)); let z=q.z-.0006; let k=.5/F.sunS.xy; let c=cos(rot*6.2831853); let s=sin(rot*6.2831853); var n=0.; var a=0.;
  for(var i=0;i<12;i++){ let o=PD[i]; let p=vec2f(o.x*c-o.y*s,o.x*s+o.y*c)*.030*k; let d=textureLoad(tSun,vec2i((uv+p)*dim),0); if(d<z){ n+=1; a+=d; } }
  var v=1.; if(n>0){ if(n>11.5){ v=0; } let r=clamp((z-a/n)*F.sunS.z*.0052,.0011,.032); var t=0.; for(var i=0;i<16;i++){ let o=PD[i]; t+=textureSampleCompareLevel(tSun,sCmp,uv+vec2f(o.x*c-o.y*s,o.x*s+o.y*c)*r*k,z); } v=t/16; }
  if(veil&&v>0){ var t=0.; for(var i=0;i<5;i++){ let o=PD[i*3]; t+=textureSampleCompareLevel(tVeil,sCmp,uv+vec2f(o.x*c-o.y*s,o.x*s+o.y*c)*.010*k,z); } v*=mix(.22,1.,t/5); }
  return v; }
fn sunMoving(w:vec3f,rot:f32)->f32{ let q=F.dynM*vec4f(w,1); let uv=vec2f(q.x*.5+.5,.5-q.y*.5); if(any(uv<=vec2f(.002))||any(uv>=vec2f(.998))||q.z>=1){ return 1; } let c=cos(rot*6.2831853); let s=sin(rot*6.2831853); var t=0.; for(var i=0;i<10;i++){ let o=PD[i]; t+=textureSampleCompareLevel(tDyn,sCmp,uv+vec2f(o.x*c-o.y*s,o.x*s+o.y*c)*.0016*.5/F.dynS.x,q.z-.0009); } return t/10; }
fn sunHard(w:vec3f)->f32{ let q=F.sunM*vec4f(w,1); let uv=vec2f(q.x*.5+.5,.5-q.y*.5); if(any(uv<=vec2f(.001))||any(uv>=vec2f(.999))){ return select(0.,1.,any(w.xy<F.m3.xy)||any(w.xy>F.m3.zw)); } return textureSampleCompareLevel(tSun,sCmp,uv,q.z-.0008)*mix(.22,1.,textureSampleCompareLevel(tVeil,sCmp,uv,q.z-.0008)); }
fn envBRDF(nv:f32,r:f32)->vec2f{ let c0=vec4f(-1,-.0275,-.572,.022); let c1=vec4f(1,.0425,1.04,-.04); let q=r*c0+c1; let a=min(q.x*q.x,exp2(-9.28*nv))*q.x+q.y; return vec2f(-1.04,1.04)*a+q.zw; }
fn ggx(n:vec3f,v:vec3f,l:vec3f,r:f32,f0:vec3f)->vec3f{ let h=normalize(v+l); let nh=sat(dot(n,h)); let nl=sat(dot(n,l)); let nv=max(dot(n,v),1e-3); let a=max(r*r,.0016); let a2=a*a; let d=a2/(PI*sq(nh*nh*(a2-1)+1)); let k=a*.5; let g=.25/((nl*(1-k)+k)*(nv*(1-k)+k)); return (f0+(1-f0)*pow(1-sat(dot(v,h)),5.))*min(d*g*nl,60.); }
fn probeAt(w:vec3f)->i32{ let n=i32(F.m5.x); for(var i=0;i<n;i++){ if(all(w>=probes[i].s0.xyz)&&all(w<=probes[i].s1.xyz)){ return i; } } return 0; }
fn env(w:vec3f,r:vec3f,rough:f32)->vec3f{ let i=probeAt(w); let P=probes[i]; let m=max((P.hi.xyz-w)/r,(P.lo.xyz-w)/r); let t=max(min(min(m.x,m.y),m.z),0.); let q=w+r*t-P.c.xyz; return textureSampleLevel(tEnv,sLin,q,i,rough*6).rgb; }
fn envGain(w:vec3f,B:vec3f)->f32{ return clamp(lum(B)/max(probes[probeAt(w)].c.w,1e-4),.04,1.25); }
// ombra morbida di auto e oggetti sulla luce diffusa: piastra sopra il piano (fattore di forma esatto) piu l'ombra verso la finestra
fn plate(p:vec2f,h:f32,b:vec2f)->f32{ let x=vec2f(b.x-p.x,b.x+p.x)/h; let y=vec2f(b.y-p.y,b.y+p.y)/h; var s=0.; for(var i=0;i<2;i++){ for(var j=0;j<2;j++){ let a=x[i]; let c=y[j]; let A=sqrt(1+a*a); let C=sqrt(1+c*c); s+=a/A*atan(c/A)+c/C*atan(a/C); } } return clamp(s/6.2831853,0.,1.); }
fn moving(w:vec3f,n:vec3f,dir:vec4f)->f32{ var v=1.; let N=i32(F.par.w); for(var i=0;i<N;i++){ let o=occs[i]; let d=w-o.c.xyz; let r2=dot(d,d); if(r2>sq(o.c.w*4.5)){ continue; }
    let q=vec3f(dot(d,o.x.xyz),dot(d,o.y.xyz),dot(d,o.z.xyz)); let hh=vec3f(o.x.w,o.y.w,o.z.w);
    if(o.c.w<0.){ continue; }
    if(all(abs(q)<hh*.96)){ continue; }
    let nl=vec3f(dot(n,o.x.xyz),dot(n,o.y.xyz),dot(n,o.z.xyz)); var f=0.;
    if(nl.z>.6&&q.z<0){ let h=max(-q.z-hh.z,.0025); f=plate(q.xy,h,hh.xy*.97); let l=vec3f(dot(dir.xyz,o.x.xyz),dot(dir.xyz,o.y.xyz),dot(dir.xyz,o.z.xyz)); if(l.z>.03){ let e=h+hh.z*.6; let s=q.xy+l.xy/l.z*e; let g=abs(s)-hh.xy; let sd=length(max(g,vec2f(0)))+min(max(g.x,g.y),0.); f=max(f,(1-smoothstep(-.35*e-.004,.75*e/max(l.z,.25)+.006,sd))*sat(dir.w*1.5)*.8); } }
    else { let e=max(abs(q)-hh*.6,vec3f(0)); let l=length(e)+1e-4; let a=min(hh.x,min(hh.y,hh.z))*1.1; f=sat(dot(n,-d)/max(sqrt(r2),1e-4)*.7+.3)*sat(a*a/(l*l+a*a)); }
    v*=1-sat(f)*.93; } return v; }
// ombra del faro: quattro prese girate a caso
fn headShadow(L:Lamp,w:vec3f,n:vec3f,rot:f32)->f32{ let q=L.m*vec4f(w+n*.0025,1); if(q.w<=0.){ return 0.; } let p=q.xyz/q.w; if(any(abs(p.xy)>=vec2f(.99))){ return 0.; } let c=cos(rot*6.2831853); let s=sin(rot*6.2831853); let u=vec2f((p.x*.5+.5+L.q.x)*L.q.y,.5-p.y*.5); var t=0.; for(var i=0;i<5;i++){ let o=PD[i*3]; t+=textureSampleCompareLevel(tHead,sCmp,u+vec2f((o.x*c-o.y*s)*L.q.y,o.x*s+o.y*c)*.0022,p.z-.00035); } return t/5; }
// macchie di luce della palla a specchi, che gira
fn palla(w:vec3f,n:vec3f)->vec3f{ if(F.m6.w<=0){ return vec3f(0); } let d=w-F.m6.xyz; let r=length(d); let l=d/r; let nl=-dot(n,l); if(nl<=0){ return vec3f(0); }
  if(w.z<F.m7.z){ let q=F.m6.xy+d.xy*((F.m6.z-F.m7.z)/max(F.m6.z-w.z,1e-3)); if(q.x>F.m7.x&&q.y<F.m7.y){ return vec3f(0); } } else if(w.y<F.m7.w&&F.m6.x+d.x*((F.m6.y-F.m7.w)/max(F.m6.y-w.y,1e-3))>F.m7.x){ return vec3f(0); }
  const S=.155; let a=atan2(l.y,l.x)+F.cam.w*.20; let e=asin(clamp(l.z,-1.,1.))/S; let j=floor(e); let nb=floor(6.2831853*max(cos((j+.5)*S),.15)/S); let u=fract(a/6.2831853)*nb; let h=h22(vec2f(floor(u)+3.,j+40.)); let q=(vec2f(fract(u),e-j)-.5-(h-.5)*.55)*S; let s=smoothstep(.0235,.0145,length(q))*step(.25,h.x)*(.5+h.y); return mix(vec3f(1.,.80,.62),vec3f(1.,.42,.60),step(.72,h.y))*(s*nl*F.m6.w/(.6+r*r*.16)); }
fn headlights(w:vec3f,n:vec3f,v:vec3f,alb:vec3f,rough:f32)->vec3f{ var s=vec3f(0); let N=i32(F.camp.w); for(var i=0;i<N;i++){ let L=lamps[i]; let d=L.p.xyz-w; let r2=dot(d,d); if(r2>L.p.w*L.p.w){ continue; } let l=d/sqrt(r2); let c=-dot(l,L.d.xyz); var a=smoothstep(L.d.w,mix(L.d.w,1.,.55),c); if(a<=0){ continue; } let nl=sat(dot(n,l)); if(nl<=0){ continue; } if(L.q.x>=0.){ a*=headShadow(L,w,n,h21(w.xy*917.+w.z*313.)); } s+=L.c.rgb*(a*sq(1-r2/(L.p.w*L.p.w))/(r2+.004))*(alb*nl+ggx(n,v,l,max(rough,.12),vec3f(.04))*.25); } return s; }
`;
export const FLOORS = `
struct Surf{ a:vec3f, r:f32, n:vec3f, m:f32 };
fn marks(w:vec3f,s0:Surf,kind:f32)->Surf{ var s=s0; let T=nastro(w); if(T.a>0.){ let k=T.a*(.86+.14*vn(w.xy*140)); s.a=mix(s.a,T.rgb,k); s.r=mix(s.r,.46,k); s.n=normalize(mix(s.n,vec3f(0,0,1),k*.6)); s.m*=1-k; } let u=trkUV(w); let t=textureSampleLevel(tTrk,sLin,u,0); if(kind>2.5){ s.a*=1-t.b*(.22+.22*vn(w.xy*90)); return s; } if(kind>.5&&kind<1.5){ let g=h22(floor(w.xy*720.)+3.); let q=step(.965,g.x)*sat(1.6-length(F.cam.xyz-w)); s.n=normalize(s.n+vec3f(g.y-.5,fract(g.y*7.3)-.5,0)*q*1.1); s.r=mix(s.r,.16,q); } if(t.r+t.g+t.a<=.004){ return s; }
  if(kind>.5){ let e=1.2/vec2f(textureDimensions(tTrk)); let gx=textureSampleLevel(tTrk,sLin,u+vec2f(e.x,0),0).r-textureSampleLevel(tTrk,sLin,u-vec2f(e.x,0),0).r; let gy=textureSampleLevel(tTrk,sLin,u-vec2f(0,e.y),0).r-textureSampleLevel(tTrk,sLin,u+vec2f(0,e.y),0).r; let snow=kind<1.5; let k=t.r*(.8+.4*vn(w.xy*180)); s.n=normalize(s.n+vec3f(gx,gy,0)*select(.7,1.1,snow)); s.a=mix(s.a,s.a*select(vec3f(.66,.63,.60),vec3f(.74,.82,.92),snow),min(k,1.)); s.r=mix(s.r,select(.95,.45,snow),k*.7); return s; }
  let k=t.r*(.75+.5*vn(w.xy*260)); s.a=mix(s.a,s.a*.16+vec3f(.004),min(k,.85)); s.r=mix(s.r,.42,min(k,1.)*.6); let m=smoothstep(.05,.5,t.g*(.6+.8*vn(w.xy*170))); s.a=mix(s.a,vec3f(.80,.79,.76),m*.62); s.r=mix(s.r,.07,m); s.n=normalize(mix(s.n,vec3f(0,0,1),m*.7)); let d=smoothstep(.04,.75,t.a*(.45+1.1*vn(w.xy*210))); s.a=mix(s.a,F.spare[0].rgb,d*.8); s.r=mix(s.r,F.spare[0].a,d); return s; }
// rovere a spina di pesce: assi 9 x 54 cm prese a caso da un atlante di 12, girate e ribaltate
fn parquet(w:vec3f)->Surf{
  let W=.09; let q=vec2f(w.x+w.y,w.y-w.x)*.70710678/W; let i=floor(q); let k=(i.x-i.y)-12*floor((i.x-i.y)/12); var id:vec3f; var a:f32; var b:f32; let hor=k<6;
  if(hor){ let x0=i.x-k; b=(q.x-x0)/6; a=q.y-i.y; id=vec3f(x0,i.y,0); } else { let y0=i.y-(11-k); b=(q.y-y0)/6; a=q.x-i.x; id=vec3f(i.x,y0,1); }
  let h=h22(id.xy+id.z*37.7+11.3); let h2=h22(id.yx*1.7+id.z*13.1+3.9); let fa=select(1.,-1.,h.x>.5); let fb=select(1.,-1.,h.y>.5); let ua=clamp(select(a,1-a,h.x>.5),.012,.988); let ub=select(b,1-b,h.y>.5)*.996+.002; let pk=floor(h2.x*11.999);
  let dx=dpdx(w.xy); let dy=dpdy(w.xy); let X=vec2f(dx.x+dx.y,dx.y-dx.x)*.70710678/W; let Y=vec2f(dy.x+dy.y,dy.y-dy.x)*.70710678/W; let ga=vec2f(select(X.y,X.x,!hor)*fa/12,select(X.x,X.y,!hor)*fb/6); let gb=vec2f(select(Y.y,Y.x,!hor)*fa/12,select(Y.x,Y.y,!hor)*fb/6);
  let uv=vec2f((pk+ua)/12,ub); var c=textureSampleGrad(tA,sRep,uv,ga,gb).rgb; let t=textureSampleGrad(tN,sRep,uv,ga,gb).xyz; let xy=(t.xy*2-1)*vec2f(fa,fb);
  c*=.80+.36*h2.y; c=mix(c,c*vec3f(1.07,.97,.86),h.y*.6);
  let foot=length(vec2f(length(dx),length(dy))); let ea=min(a,1-a)*W; let eb=min(b,1-b)*W*6; let e=min(ea,eb); let gap=1-smoothstep(.00022,.00055+foot*.7,e); let far=1/(1+foot*900); c*=1-gap*.72*far;
  let bev=(1-smoothstep(.0002,.0016,e))*sat(1-foot*500); var tl=vec2f(0); if(ea<eb){ tl.x=select(1.,-1.,a<.5); } else { tl.y=select(1.,-1.,b<.5); }
  let tilt=(h22(id.xy*3.1+id.z*7.7)-.5)*.0075; let loc=xy*.55*sat(1-foot*120)+tl*bev*.30+tilt; let U=select(vec2f(.70710678,-.70710678),vec2f(.70710678,.70710678),false);
  let ex=vec2f(.70710678,.70710678); let ey=vec2f(-.70710678,.70710678); // assi della spina nel mondo
  let across=select(ex,ey,hor); let along=select(ey,ex,hor); let g=ex*0+across*loc.x+along*loc.y;
  let wear=fbm(w.xy*1.3); let sm=fbm(w.xy*vec2f(9,7)+31); let r=clamp(t.z/.46*.62+.115+(wear-.45)*.16+(sm-.45)*.10+gap*.3,.12,.9);
  return Surf(c,r,normalize(vec3f(g,1)),0.); }
// marmette di graniglia 25 x 25 lucidate, fuga sottile
fn graniglia(w:vec3f)->Surf{
  let W=.25; let q=(w.xy+vec2f(.05,.07))/W; let i=floor(q); var f=fract(q); let h=h22(i+7.3); let h2=h22(i*1.9+2.1); let ro=i32(floor(h.x*3.999)); let dx=dpdx(w.xy)/W; let dy=dpdy(w.xy)/W; var ga=dx; var gb=dy; var u=f;
  if(ro==1){ u=vec2f(f.y,1-f.x); ga=vec2f(dx.y,-dx.x); gb=vec2f(dy.y,-dy.x); } if(ro==2){ u=1-f; ga=-dx; gb=-dy; } if(ro==3){ u=vec2f(1-f.y,f.x); ga=vec2f(-dx.y,dx.x); gb=vec2f(-dy.y,dy.x); }
  let pk=floor(h.y*7.999); let s=vec2f(.25,.5); let uv=(vec2f(pk%4,floor(pk/4))+clamp(u,vec2f(.004),vec2f(.996)))*s; var c=textureSampleGrad(tA,sRep,uv,ga*s,gb*s).rgb; let t=textureSampleGrad(tN,sRep,uv,ga*s,gb*s).xyz; c*=.90+.20*h2.x;
  let foot=length(vec2f(length(dx),length(dy)))*W; let e2=min(f,1-f)*W; let e=min(e2.x,e2.y); let g=1-smoothstep(.0009,.0013+foot*.7,e); let far=1/(1+foot*300); c=mix(c,vec3f(.17,.155,.135),g*far*.9);
  let bev=(1-smoothstep(.0012,.0028,e))*(1-g)*sat(1.2-foot*1400); var tl=vec2f(0); if(e2.x<e2.y){ tl.x=select(1.,-1.,f.x<.5); } else { tl.y=select(1.,-1.,f.y<.5); }
  let sm=fbm(w.xy*vec2f(6,8)+3); let r=clamp(.10+(t.z/.46-.5)*.12+(sm-.42)*.20+g*.22*far,.05,.8); return Surf(c,r,normalize(vec3f(tl*bev*.22+(h22(i+91.)-.5)*.0038+(t.xy*2-1)*.05,1)),0.); }
`;
export const STATIC_VS = `
struct VI{ @location(0) p:vec4f, @location(1) n:vec4f, @location(2) u:vec2f, @location(3) l:u32, @location(4) l2:u32, @builtin(instance_index) i:u32 };
struct VO{ @builtin(position) c:vec4f, @location(0) w:vec3f, @location(1) n:vec3f, @location(2) u:vec2f, @location(3) l:vec3f, @location(4) @interpolate(flat) m:u32 };
fn e5(l:u32)->vec3f{ return vec3f(f32(l&511u),f32((l>>9u)&511u),f32((l>>18u)&511u))*exp2(f32(l>>27u)-24.); }
fn unq(p:vec3f)->vec3f{ return p*F.spare[1].w+F.spare[1].xyz; }
fn vsBase(v:VI)->VO{ var o:VO; o.w=unq(v.p.xyz); o.n=v.n.xyz; o.u=v.u; o.m=v.i; o.c=F.vp*vec4f(o.w,1); return o; }
@vertex fn vsVL(v:VI)->VO{ var o=vsBase(v); o.l=e5(v.l)+e5(v.l2)*F.m2.y; return o; }
@vertex fn vsLM(v:VI)->VO{ var o=vsBase(v); o.l=vec3f(f32(v.l&65535u)/65535.,f32(v.l>>16u)/65535.,-1); return o; }
@group(1) @binding(0) var tA:texture_2d<f32>;
@group(1) @binding(1) var tN:texture_2d<f32>;
fn tbn(n:vec3f,p:vec3f,u:vec2f)->mat3x3f{ let p1=dpdx(p); let p2=dpdy(p); let u1=dpdx(u); let u2=dpdy(u); let a=cross(p2,n); let b=cross(n,p1); let T=a*u1.x+b*u2.x; let B=a*u1.y+b*u2.y; let s=1/sqrt(max(max(dot(T,T),dot(B,B)),1e-20)); return mat3x3f(T*s,B*s,n); }
`;
