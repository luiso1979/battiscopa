// Superfici ferme della casa: vista principale, passata economica (specchio e sfere), sola profondita, cielo, vetri, tappeti
export const MIRROR = `
// riflesso sul pavimento: l'immagine capovolta, sfocata secondo ruvidita e distanza dal piano, allungata in verticale agli angoli radenti
fn floorMirror(px:vec2f,w:vec3f,n:vec3f,v:vec3f,rough:f32)->vec3f{
  let uv=px*F.res.zw; let dist=length(F.cam.xyz-w); let nv=max(v.z,.02); let a=max(rough*rough,.0009); let foc=F.par.z*F.res.w; let ar=F.res.y*F.res.z; let r0=noise(px); let r1=fract(r0*7.31+.37+ign(px.yx+3.7)); let dim=F.res.y*.5; var s=vec3f(0); var W=0.;
  let base=vec2f(dot(n.xy,normalize(vec2f(-v.y,v.x)+1e-5)),dot(n.xy,normalize(-v.xy+1e-5))); // pendenza locale: laterale e verso l'orizzonte
  var hit=max(textureSampleLevel(tMir,sLin,uv,2.).a-dist,.004);
  for(var i=0;i<7;i++){ let u=(f32(i)+r0)/7.; let ph=6.2831853*fract(f32(i)*.61803399+r1); let t=min(a*sqrt(u/max(1-u,.04)),1.2); let h=vec2f(cos(ph),sin(ph))*t+base; let sc=hit/(hit+dist)*foc*2.; let o=vec2f(h.x*nv*ar*sc,-h.y*sc); let sp=a*sc*dim*.55; let q=textureSampleLevel(tMir,sLin,clamp(uv+o,vec2f(.002),vec2f(.998)),clamp(log2(max(sp,1.)),0.,5.)); let k=1/(1+lum(q.rgb)*.35); s+=q.rgb*k; W+=k; if(i==0){ hit=mix(hit,max(q.a-dist,.004),.5); } }
  return s/W; }
`;
export const STATIC_FS = `
override KIND:i32=0; // 0 comune, 1 parquet, 2 graniglia, 3 foglie, 4 stoffa che lascia passare la luce, 5 pavimento con foto, segni e a volte specchio
struct FO2{ @location(0) c:vec4f, @location(1) v:vec2f };
fn surf(i:VO,M:Mat,V:vec3f)->Surf{ if(KIND==1){ return marks(i.w,parquet(i.w),0.); } if(KIND==2){ return marks(i.w,graniglia(i.w),0.); }
  var n=normalize(i.n); var a=M.t.rgb; var r=M.t.a; var m=M.e.a; if(KIND>=3&&KIND<5&&dot(n,V)<0){ n=-n; }
  if(M.f.w>.5){ let q=textureSample(tA,sRep,i.u); if(KIND==3&&q.a<.42){ discard; } a*=q.rgb; if(M.f.w>1.5){ let t=textureSample(tN,sRep,i.u).xyz; let xy=(t.xy*2-1)*M.f.x; if(t.z>.5){ m=1.; r*=(t.z-.54)/.46; } else { r*=t.z/.46; } n=normalize(tbn(n,i.w,i.u)*vec3f(xy,sqrt(max(.05,1-dot(xy,xy))))); } }
  if(dot(n,V)<.02){ n=normalize(n+V*(.02-dot(n,V))); } if(KIND==5){ let g=fbm(i.w.xy*.9+i.w.z)-.45; let h=fbm(i.w.yx*3.7+11.)-.45; let q=marks(i.w,Surf(min(a*(1+g*.34+h*.14),vec3f(.92)),clamp(r*(1+h*.5),.05,1.),n,m),M.g.z); return q; } return Surf(min(a,vec3f(.92)),clamp(r,.045,1.),n,m); }
fn shade(i:VO,px:vec2f)->vec3f{
  let M=mats[i.m]; let V=normalize(F.cam.xyz-i.w); var ng=normalize(i.n); if(KIND>=3&&KIND<5&&dot(ng,V)<0){ ng=-ng; } let S=surf(i,M,V); let n=S.n;
  let sh=volume(i.w+ng*.01); var B=i.l; if(i.l.z<0){ B=lightmap(i.l.xy); } let k=clamp(lum(shB(sh,n))/max(lum(shB(sh,ng)),1e-5),.45,1.7); B*=k; let dom=shDir(sh); let mv=moving(i.w,ng,dom);
  let rot=noise(px); let nl=dot(n,F.sunD.xyz); let gl=dot(ng,F.sunD.xyz); var sun=vec3f(0); var spec=vec3f(0); let f0=mix(vec3f(.04),S.a,S.m); let nv=max(dot(n,V),1e-3);
  if(F.sunD.w>0){ if(KIND==4){ let s=sunFixed(i.w+F.sunD.xyz*.03,rot,false)*sunMoving(i.w,rot); sun=F.sunE.rgb/PI*abs(gl)*.5*s; } else if(KIND==3){ let s=sunFixed(i.w+F.sunD.xyz*.006,rot,true)*sunMoving(i.w,rot); sun=F.sunE.rgb/PI*s*(max(nl,0.)+max(-nl,0.)*.55*vec3f(1.1,1.2,.5)); spec=ggx(n,V,F.sunD.xyz,S.r,vec3f(.04))*F.sunE.rgb*s; }
    else if(gl>0&&nl>0){ let s=sunFixed(i.w+ng*.0015,rot,true)*sunMoving(i.w+ng*.001,rot); if(s>0){ sun=F.sunE.rgb/PI*nl*s; spec=ggx(n,V,F.sunD.xyz,S.r,f0)*F.sunE.rgb*s; } } }
  let ab=envBRDF(nv,S.r); let R=reflect(-V,n); var E:vec3f; if(KIND==1||KIND==2||(KIND==5&&M.g.w>0&&abs(i.w.z-F.m2.w)<.004)){ E=floorMirror(px,i.w,n,V,S.r)*mix(1.,mv,.35); } else { E=env(i.w,R,S.r)*envGain(i.w,B)*mv*sat(1+dot(R,ng)*3); }
  var c=S.a*(1-S.m)*(B*mv+sun)+spec+E*(f0*ab.x+ab.y)+headlights(i.w,n,V,S.a*(1-S.m),S.r)+S.a*(1-S.m)*palla(i.w,n);
  if(M.g.x>0){ c+=S.a*(B*mv+sun*.6)*pow(1-nv,3.)*M.g.x; }
  return c+select(M.e.rgb,-M.e.rgb*F.m2.y,M.e.r<0.); }
@fragment fn fsMain(i:VO)->FO2{ return FO2(vec4f(min(shade(i,i.c.xy),vec3f(400)),1),vec2f(0)); }
// passata economica: solo luce diffusa; alfa = distanza lungo il raggio riflesso
@fragment fn fsCheap(i:VO)->@location(0) vec4f{ if(F.par.y==1&&i.w.z<F.m2.w+.0012){ discard; } let M=mats[i.m]; var a=M.t.rgb; var ng=normalize(i.n); let V=normalize(F.cam.xyz-i.w); if(KIND>=3&&KIND<5&&dot(ng,V)<0){ ng=-ng; } var m=M.e.a; var r=M.t.a;
  if(KIND==1){ let s=parquet(i.w); a=s.a; r=.35; } else if(KIND==2){ let s=graniglia(i.w); a=s.a; r=.2; } else if(M.f.w>.5){ let q=textureSample(tA,sRep,i.u); if(KIND==3&&q.a<.42){ discard; } a*=q.rgb; if(M.f.w>1.5){ let t=textureSample(tN,sRep,i.u); if(t.z>.5){ m=1.; } } }
  var B=i.l; if(i.l.z<0){ B=lightmap(i.l.xy); } var s=0.; let gl=dot(ng,F.sunD.xyz); if(F.sunD.w>0){ if(KIND==4){ s=abs(gl)*.5*sunHard(i.w+F.sunD.xyz*.03); } else if(gl>0){ s=gl*sunHard(i.w+ng*.002); } if(KIND==3){ s=max(s,abs(gl)*.5*sunHard(i.w)); } }
  var c=a*(1-m*.6)*(B+F.sunE.rgb/PI*s)+select(M.e.rgb,-M.e.rgb*F.m2.y,M.e.r<0.); if(F.par.y==2&&(KIND==1||KIND==2)){ c+=B*.06; } if(F.m5.z>0&&F.par.y<2){ c+=headlights(i.w,ng,V,a*(1-m),r); } return vec4f(min(c,vec3f(120)),length(F.cam.xyz-i.w)); }
@fragment fn fsAlpha(i:VO){ if(textureSample(tA,sRep,i.u).a<.42){ discard; } }
`;
export const DEPTH_VS = `
@vertex fn vsDepth(@location(0) p:vec4f)->@builtin(position) vec4f{ return F.vp*vec4f(unq(p.xyz),1); }
`;
// vetri e teli di plastica: solo riflesso, piu un velo di sporco dove li attraversa il sole
export const GLASS_FS = `
@fragment fn fsGlass(i:VO)->@location(0) vec4f{ let V=normalize(F.cam.xyz-i.w); var n=normalize(i.n); if(dot(n,V)<0){ n=-n; } let nv=max(dot(n,V),.001); let f=.04+.96*pow(1-nv,5.); let R=reflect(-V,n); let E=env(i.w,R,.03); let s=sunHard(i.w+F.sunD.xyz*.05)*F.sunD.w; let M=mats[i.m];
  if(M.f.y>0){ let sh=volume(i.w); let B=(shB(sh,n)+shB(sh,-n))*.5; let nl=dot(n,F.sunD.xyz); let a=1-pow(1-M.f.y,1/max(nv,.25)); let G=env(i.w,R,M.t.a)*envGain(i.w,B); return vec4f(M.t.rgb*(B+F.sunE.rgb/PI*s*abs(nl)*.55)*a+G*f*1.4+ggx(n,V,F.sunD.xyz,M.t.a,vec3f(.05))*F.sunE.rgb*s*select(0.,1.,nl>0),clamp(a+f,0.,1.)); } // teli di plastica
   return vec4f(E*min(f*1.8,1.)+F.sunE.rgb*s*.0012*(1+2*fbm(i.w.xz*7)),min(f*1.6,.9)); }
`;
export const SKY = `
struct SO{ @builtin(position) p:vec4f, @location(0) d:vec3f };
@group(1) @binding(0) var tSky:texture_2d<f32>;
@vertex fn vsSky(@builtin(vertex_index) i:u32)->SO{ let q=vec2f(f32((i<<1u)&2u),f32(i&2u))*2-1; let a=F.ivp*vec4f(q,.5,1); return SO(vec4f(q,0,1),a.xyz/a.w-F.cam.xyz); }
fn skyC(d0:vec3f)->vec3f{ let d=normalize(d0); let u=vec2f(.5+atan2(d.x,-d.y)/(2*PI),1-acos(clamp(d.z,-1.,1.))/PI); let c=textureSampleLevel(tSky,sRep,u,0).rgb; return c*c*F.sunE.w; }
struct FO2{ @location(0) c:vec4f, @location(1) v:vec2f };
@fragment fn fsSky(i:SO)->FO2{ return FO2(vec4f(skyC(i.d)*F.m5.w,1),vec2f(0)); }
@fragment fn fsSky1(i:SO)->@location(0) vec4f{ let d=normalize(i.d); if(F.par.y==1&&d.z<.004&&F.m2.w>-9){ let w=vec3f(F.cam.xy,F.m2.w+.12); return vec4f(env(w,normalize(vec3f(d.xy,abs(d.z)+.03)),.25),4); } return vec4f(skyC(i.d)*select(F.m5.w,1.,F.par.y==2),60); }
`;
