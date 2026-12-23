// WGSL condiviso: tabelle, volume di luce, ombre, riflessi. Metri, z in alto; B = irradianza / pi.
export const FRAME = `diagnostic(off,derivative_uniformity);
struct Frame{ vp:mat4x4f, vpn:mat4x4f, vpp:mat4x4f, ivp:mat4x4f, sunM:mat4x4f, dynM:mat4x4f, cam:vec4f, sunD:vec4f, sunE:vec4f, res:vec4f, par:vec4f, foc:vec4f, sunS:vec4f, dynS:vec4f, fog:vec4f, camp:vec4f, spare:array<vec4f,2> };
// cam.w tempo; sunE.w cielo; par: fotogramma, passata (0 vista, 1 specchio, 2 sfera), lunghezza focale in pixel, numero di ostacoli; sunS: mezza larghezza, mezza altezza, profondita, 1/pixel; dynS idem
struct Mat{ t:vec4f, e:vec4f, f:vec4f, g:vec4f }; // t: tinta, ruvidita; e: luce propria, metallo; f: rilievo, trasparenza della stoffa, pavimento speciale, foto (1 colore, 2 rilievo); g: velluto, vernice, -, -
struct Probe{ lo:vec4f, hi:vec4f, c:vec4f };
struct Occ{ c:vec4f, x:vec4f, y:vec4f, z:vec4f }; // centro+raggio; assi + mezze misure
struct Lamp{ p:vec4f, d:vec4f, c:vec4f };         // fari: posizione+portata, verso+coseno, colore
@group(0) @binding(0) var<uniform> F:Frame;
@group(0) @binding(1) var sLin:sampler;
@group(0) @binding(2) var sRep:sampler;
@group(0) @binding(3) var sCmp:sampler_comparison;
@group(0) @binding(4) var tLM:texture_2d<f32>;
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
fn volume(p:vec3f)->SH{ let u=vec3f(p.x/12,p.y/9,(log2(1+max(p.z,0)/.06)-.4)/5.6+.0625); return SH(textureSampleLevel(tVR,sLin,u,0),textureSampleLevel(tVG,sLin,u,0),textureSampleLevel(tVB,sLin,u,0)); }
fn shB(s:SH,n:vec3f)->vec3f{ let v=vec4f(.282095,.325735*n); return max(vec3f(dot(s.r,v),dot(s.g,v),dot(s.b,v)),vec3f(.0)); }
fn shDir(s:SH)->vec4f{ let d=.2126*s.r.yzw+.7152*s.g.yzw+.0722*s.b.yzw; let l=length(d); return vec4f(d/max(l,1e-6),sat(l/max(1e-6,1.7320508*(.2126*s.r.x+.7152*s.g.x+.0722*s.b.x)))); }
const PD=array<vec2f,16>(vec2f(-.942,-.399),vec2f(.946,-.769),vec2f(-.094,-.929),vec2f(.345,.294),vec2f(-.916,.458),vec2f(-.815,-.879),vec2f(-.383,.277),vec2f(.975,.756),vec2f(.443,-.975),vec2f(.537,-.474),vec2f(-.265,-.418),vec2f(.792,.191),vec2f(-.242,.997),vec2f(-.814,.914),vec2f(.200,.786),vec2f(.143,-.141));
// sole: mappa fissa della casa con penombra che cresce con la distanza, velo delle tende, mappa piccola delle cose che si muovono
fn sunFixed(w:vec3f,rot:f32,veil:bool)->f32{
  let q=F.sunM*vec4f(w,1); let uv=vec2f(q.x*.5+.5,.5-q.y*.5); if(any(uv<=vec2f(.001))||any(uv>=vec2f(.999))){ return select(0.,1.,w.y< -.37||w.x>12.37); }
  let dim=vec2f(textureDimensions(tSun)); let z=q.z-.0006; let k=.5/F.sunS.xy; let c=cos(rot*6.2831853); let s=sin(rot*6.2831853); var n=0.; var a=0.;
  for(var i=0;i<12;i++){ let o=PD[i]; let p=vec2f(o.x*c-o.y*s,o.x*s+o.y*c)*.030*k; let d=textureLoad(tSun,vec2i((uv+p)*dim),0); if(d<z){ n+=1; a+=d; } }
  var v=1.; if(n>0){ if(n>11.5){ v=0; } let r=clamp((z-a/n)*F.sunS.z*.0052,.0011,.032); var t=0.; for(var i=0;i<16;i++){ let o=PD[i]; t+=textureSampleCompareLevel(tSun,sCmp,uv+vec2f(o.x*c-o.y*s,o.x*s+o.y*c)*r*k,z); } v=t/16; }
  if(veil&&v>0){ var t=0.; for(var i=0;i<5;i++){ let o=PD[i*3]; t+=textureSampleCompareLevel(tVeil,sCmp,uv+vec2f(o.x*c-o.y*s,o.x*s+o.y*c)*.010*k,z); } v*=mix(.22,1.,t/5); }
  return v; }
fn sunMoving(w:vec3f,rot:f32)->f32{ let q=F.dynM*vec4f(w,1); let uv=vec2f(q.x*.5+.5,.5-q.y*.5); if(any(uv<=vec2f(.002))||any(uv>=vec2f(.998))||q.z>=1){ return 1; } let c=cos(rot*6.2831853); let s=sin(rot*6.2831853); var t=0.; for(var i=0;i<10;i++){ let o=PD[i]; t+=textureSampleCompareLevel(tDyn,sCmp,uv+vec2f(o.x*c-o.y*s,o.x*s+o.y*c)*.0016*.5/F.dynS.x,q.z-.0009); } return t/10; }
fn sunHard(w:vec3f)->f32{ let q=F.sunM*vec4f(w,1); let uv=vec2f(q.x*.5+.5,.5-q.y*.5); if(any(uv<=vec2f(.001))||any(uv>=vec2f(.999))){ return select(0.,1.,w.y< -.37||w.x>12.37); } return textureSampleCompareLevel(tSun,sCmp,uv,q.z-.0008)*mix(.22,1.,textureSampleCompareLevel(tVeil,sCmp,uv,q.z-.0008)); }
fn envBRDF(nv:f32,r:f32)->vec2f{ let c0=vec4f(-1,-.0275,-.572,.022); let c1=vec4f(1,.0425,1.04,-.04); let q=r*c0+c1; let a=min(q.x*q.x,exp2(-9.28*nv))*q.x+q.y; return vec2f(-1.04,1.04)*a+q.zw; }
fn ggx(n:vec3f,v:vec3f,l:vec3f,r:f32,f0:vec3f)->vec3f{ let h=normalize(v+l); let nh=sat(dot(n,h)); let nl=sat(dot(n,l)); let nv=max(dot(n,v),1e-3); let a=max(r*r,.0016); let a2=a*a; let d=a2/(PI*sq(nh*nh*(a2-1)+1)); let k=a*.5; let g=.25/((nl*(1-k)+k)*(nv*(1-k)+k)); return (f0+(1-f0)*pow(1-sat(dot(v,h)),5.))*min(d*g*nl,60.); }
fn probeAt(w:vec3f)->i32{ if(w.y< -.3){ return 6; } if(w.x<4.54){ if(w.y<4.26){ return 0; } } else { if(w.y<5.26){ return select(1,2,w.x>8.9); } if(w.x>6.96){ return 3; } } return select(4,5,w.y<7.5); }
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
fn headlights(w:vec3f,n:vec3f,v:vec3f,alb:vec3f,rough:f32)->vec3f{ var s=vec3f(0); let N=i32(F.camp.w); for(var i=0;i<N;i++){ let L=lamps[i]; let d=L.p.xyz-w; let r2=dot(d,d); if(r2>L.p.w*L.p.w){ continue; } let l=d/sqrt(r2); let c=-dot(l,L.d.xyz); let a=smoothstep(L.d.w,mix(L.d.w,1.,.55),c); if(a<=0){ continue; } let nl=sat(dot(n,l)); s+=L.c.rgb*(a*sq(1-r2/(L.p.w*L.p.w))/(r2+.004))*(alb*nl+ggx(n,v,l,max(rough,.12),vec3f(.04))*.25); } return s; }
`;
export const FLOORS = `
struct Surf{ a:vec3f, r:f32, n:vec3f, m:f32 };
fn marks(w:vec3f,s0:Surf)->Surf{ var s=s0; let t=textureSampleLevel(tTrk,sLin,vec2f(w.x/12,1-w.y/9),0); if(t.r+t.g>.004){ let k=t.r*(.75+.5*vn(w.xy*260)); s.a=mix(s.a,s.a*.16+vec3f(.004),min(k,.85)); s.r=mix(s.r,.42,min(k,1.)*.6); let m=smoothstep(.05,.5,t.g*(.6+.8*vn(w.xy*170))); s.a=mix(s.a,vec3f(.80,.79,.76),m*.62); s.r=mix(s.r,.07,m); s.n=normalize(mix(s.n,vec3f(0,0,1),m*.7)); } return s; }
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
struct VI{ @location(0) p:vec4f, @location(1) n:vec4f, @location(2) u:vec2f, @location(3) l:u32, @builtin(instance_index) i:u32 };
struct VO{ @builtin(position) c:vec4f, @location(0) w:vec3f, @location(1) n:vec3f, @location(2) u:vec2f, @location(3) l:vec3f, @location(4) @interpolate(flat) m:u32 };
fn e5(l:u32)->vec3f{ return vec3f(f32(l&511u),f32((l>>9u)&511u),f32((l>>18u)&511u))*exp2(f32(l>>27u)-24.); }
fn unq(p:vec3f)->vec3f{ return p*vec3f(QS)+vec3f(QO); }
fn vsBase(v:VI)->VO{ var o:VO; o.w=unq(v.p.xyz); o.n=v.n.xyz; o.u=v.u; o.m=v.i; o.c=F.vp*vec4f(o.w,1); return o; }
@vertex fn vsVL(v:VI)->VO{ var o=vsBase(v); o.l=e5(v.l); return o; }
@vertex fn vsLM(v:VI)->VO{ var o=vsBase(v); o.l=vec3f(f32(v.l&65535u)/65535.,f32(v.l>>16u)/65535.,-1); return o; }
@group(1) @binding(0) var tA:texture_2d<f32>;
@group(1) @binding(1) var tN:texture_2d<f32>;
fn tbn(n:vec3f,p:vec3f,u:vec2f)->mat3x3f{ let p1=dpdx(p); let p2=dpdy(p); let u1=dpdx(u); let u2=dpdy(u); let a=cross(p2,n); let b=cross(n,p1); let T=a*u1.x+b*u2.x; let B=a*u1.y+b*u2.y; let s=1/sqrt(max(max(dot(T,T),dot(B,B)),1e-20)); return mat3x3f(T*s,B*s,n); }
`;
