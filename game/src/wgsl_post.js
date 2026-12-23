// Dalla luce alla fotografia: accumulo nel tempo, mosso, profondita di campo, aloni, pellicola
export const TAA = `
struct T{ ivp:mat4x4f, vpp:mat4x4f, r:vec4f, o:vec4f, j:vec4f }; // r: misura interna; o: misura finale; j: scarto (pixel interni), azzera, -
@group(0) @binding(0) var<uniform> U:T; @group(0) @binding(1) var s:sampler; @group(0) @binding(2) var tC:texture_2d<f32>; @group(0) @binding(3) var tV:texture_2d<f32>; @group(0) @binding(4) var tD:texture_depth_2d; @group(0) @binding(5) var tH:texture_2d<f32>;
fn tm(c:vec3f)->vec3f{ return c/(1+max(c.r,max(c.g,c.b))); } fn itm(c:vec3f)->vec3f{ return c/max(1-max(c.r,max(c.g,c.b)),1e-4); }
fn yc(c:vec3f)->vec3f{ return vec3f(dot(c,vec3f(.25,.5,.25)),dot(c,vec3f(.5,0,-.5)),dot(c,vec3f(-.25,.5,-.25))); } fn cy(c:vec3f)->vec3f{ let t=c.x-c.z; return vec3f(t+c.y,c.x+c.z,t-c.y); }
fn hist(u:vec2f)->vec4f{ let p=u*U.o.xy; let c=floor(p-.5)+.5; let f=p-c; let w0=f*(-.5+f*(1-.5*f)); let w1=1+f*f*(-2.5+1.5*f); let w2=f*(.5+f*(2-1.5*f)); let w3=f*f*(-.5+.5*f); let w=w1+w2; let a=(c-1)*U.o.zw; let b=(c+w2/w)*U.o.zw; let d=(c+2)*U.o.zw; var r=textureSampleLevel(tH,s,vec2f(b.x,a.y),0)*w.x*w0.y+textureSampleLevel(tH,s,vec2f(a.x,b.y),0)*w0.x*w.y+textureSampleLevel(tH,s,b,0)*w.x*w.y+textureSampleLevel(tH,s,vec2f(d.x,b.y),0)*w3.x*w.y+textureSampleLevel(tH,s,vec2f(b.x,d.y),0)*w.x*w3.y; let k=w.x*w0.y+w0.x*w.y+w.x*w.y+w3.x*w.y+w.x*w3.y; return max(r/k,vec4f(0)); }
@fragment fn fs(i:FO)->@location(0) vec4f{
  let px=i.u*U.r.xy; let c=vec2i(floor(px)); let mx=vec2i(U.r.xy)-1; var m1=vec3f(0); var m2=vec3f(0); var zc=0.; var zp=c; var sum=vec3f(0); var ws=0.;
  for(var y=-1;y<=1;y++){ for(var x=-1;x<=1;x++){ let q=clamp(c+vec2i(x,y),vec2i(0),mx); let k=yc(tm(max(textureLoad(tC,q,0).rgb,vec3f(0)))); m1+=k; m2+=k*k; let z=textureLoad(tD,q,0); if(z>zc){ zc=z; zp=q; } let d=vec2f(q)+.5-U.j.xy*vec2f(1,-1)-px; let w=exp(-2.2*dot(d,d)); sum+=k*w; ws+=w; } }
  m1/=9; let sd=sqrt(max(m2/9-m1*m1,vec3f(0))); let cur=sum/ws; let v=textureLoad(tV,zp,0).xy; let mvg=textureLoad(tC,zp,0).a<.5; var u=i.u;
  if(mvg){ u=i.u-v; } else { let n=vec2f(i.u.x*2-1,1-i.u.y*2); let w=U.ivp*vec4f(n,zc,1); let p=U.vpp*vec4f(w.xyz/w.w,1); u=vec2f(p.x/p.w*.5+.5,.5-p.y/p.w*.5); }
  if(U.j.z>.5||any(u<=vec2f(0))||any(u>=vec2f(1))){ return vec4f(itm(cy(cur)),1); }
  let h=hist(u); var g=yc(tm(h.rgb)); let sp=length((i.u-u)*U.o.xy); let wd=mix(1.55,1.0,clamp(sp/12,0.,1.)); let lo=m1-sd*wd; let hi=m1+sd*wd; let q=clamp(g,lo,hi); let far=length(q-g); let n=min(h.a,select(24.,9.,mvg)); var a=1/(n+1); a=max(a,clamp(far*3.2,0.,.28)); let up=clamp(U.r.x/U.o.x,.3,1.); a*=mix(.55,1.,up); g=mix(q,cur,clamp(a,.03,1.)); return vec4f(itm(cy(g)),n+1); }
`;
export const POST_U = `
struct P{ ivp:mat4x4f, vpp:mat4x4f, o:vec4f, r:vec4f, a:vec4f, b:vec4f, c:vec4f, d:vec4f };
// o: finale w,h,1/w,1/h; r: interna; a: fuoco (m), apertura, tempo, mosso; b: esposizione a mano, grana, aloni, vignetta; c: vicino, focale px, fotogramma, dissolvenza; d: bordo mosso, -, -, -
@group(0) @binding(0) var<uniform> U:P; @group(0) @binding(1) var s:sampler;
fn lum(c:vec3f)->f32{ return dot(c,vec3f(.2126,.7152,.0722)); }
fn ign(p:vec2f)->f32{ return fract(52.9829189*fract(dot(p,vec2f(.06711056,.00583715)))); }
`;
// mosso: 8 passi lungo il percorso del pixel durante l'esposizione
export const MOTION = POST_U + `
@group(0) @binding(2) var tC:texture_2d<f32>; @group(0) @binding(3) var tV:texture_2d<f32>; @group(0) @binding(4) var tD:texture_depth_2d; @group(0) @binding(5) var tC0:texture_2d<f32>;
fn vel(u:vec2f)->vec3f{ let q=vec2i(clamp(u,vec2f(0),vec2f(.9999))*U.r.xy); let z=textureLoad(tD,q,0); if(textureLoad(tC0,q,0).a<.5){ return vec3f(textureLoad(tV,q,0).xy,z); } let w=U.ivp*vec4f(u.x*2-1,1-u.y*2,max(z,1e-6),1); let p=U.vpp*vec4f(w.xyz/w.w,1); return vec3f(u-vec2f(p.x/p.w*.5+.5,.5-p.y/p.w*.5),z); }
@fragment fn fs(i:FO)->@location(0) vec4f{ let v0=vel(i.u); var v=v0.xy*U.a.w; let l=length(v*U.o.xy); let c0=textureSampleLevel(tC,s,i.u,0).rgb; let dist=U.c.x/max(v0.z,1e-6); if(l<1.){ return vec4f(c0,dist); } v*=min(1.,U.o.y*.09/l); let j=ign(i.p.xy+5.588*(U.c.z%64))-.5; var c=c0; var w=1.;
  for(var k=0;k<8;k++){ let t=(f32(k)+.5+j)/8-.5; let u=i.u+v*t; if(any(u<vec2f(0))||any(u>vec2f(1))){ continue; } let q=vel(u); let same=select(1.,clamp(length(q.xy*U.a.w*U.o.xy)/max(l,1.)*1.6,0.,1.),q.z>v0.z*1.15); c+=textureSampleLevel(tC,s,u,0).rgb*same; w+=same; } return vec4f(c/w,dist); }
`;
// cerchio di confusione e meta misura
export const COC = POST_U + `
@group(0) @binding(2) var tC:texture_2d<f32>;
fn coc(z:f32)->f32{ let k=U.a.y*(z-U.a.x)/max(z,.02); return clamp(k,-14.,11.)*U.o.y/1080.; }
@fragment fn fs(i:FO)->@location(0) vec4f{ var c=vec3f(0); var w=0.; var m=0.; let e=U.o.zw*.5; for(var k=0;k<4;k++){ let q=textureSampleLevel(tC,s,i.u+e*vec2f(f32(k&1)*2-1,f32(k>>1)*2-1),0); let g=1/(1+lum(q.rgb)*.12); c+=q.rgb*g; w+=g; let d=coc(q.a); if(abs(d)>abs(m)){ m=d; } } return vec4f(c/w,m*.5); }
`;
export const DOF = POST_U + `
@group(0) @binding(2) var tH:texture_2d<f32>;
@fragment fn fs(i:FO)->@location(0) vec4f{ let c0=textureSampleLevel(tH,s,i.u,0); let e=U.o.zw*2; let R=8.*U.o.y/1080.; let j=ign(i.p.xy+5.588*(U.c.z%64))*6.283; var c=c0.rgb; var w=1.; var nw=0.; let me=c0.a;
  for(var k=1;k<34;k++){ let r=sqrt(f32(k)/34)*R; let t=f32(k)*2.39996+j; let q=textureSampleLevel(tH,s,i.u+vec2f(cos(t),sin(t))*r*e,0); let a=q.a; let sz=select(min(abs(a),max(abs(me),0.)+.0),abs(a),a<0); let g=smoothstep(r-1.,r+.6,sz); c+=q.rgb*g; w+=g; if(a<-.4){ nw+=g; } } return vec4f(c/w,max(clamp(abs(me)*1.6-.25,0.,1.),clamp(nw/12,0.,1.))); }
`;
export const DOWN = POST_U + `
@group(0) @binding(2) var tC:texture_2d<f32>;
@fragment fn fs(i:FO)->@location(0) vec4f{ let e=1/vec2f(textureDimensions(tC)); var c=textureSampleLevel(tC,s,i.u,0).rgb*4; let o=array<vec2f,12>(vec2f(-1,-1),vec2f(1,-1),vec2f(-1,1),vec2f(1,1),vec2f(-2,0),vec2f(2,0),vec2f(0,-2),vec2f(0,2),vec2f(-2,-2),vec2f(2,-2),vec2f(-2,2),vec2f(2,2)); for(var k=0;k<12;k++){ c+=textureSampleLevel(tC,s,i.u+o[k]*e,0).rgb*select(select(1.,2.,k<8),4.,k<4); } return vec4f(min(c/32,vec3f(300)),1); }
`;
export const UP = POST_U + `
@group(0) @binding(2) var tC:texture_2d<f32>;
@fragment fn fs(i:FO)->@location(0) vec4f{ let e=1/vec2f(textureDimensions(tC)); var c=textureSampleLevel(tC,s,i.u,0).rgb*4; for(var y=-1;y<=1;y++){ for(var x=-1;x<=1;x++){ if(x==0&&y==0){ continue; } c+=textureSampleLevel(tC,s,i.u+vec2f(f32(x),f32(y))*e,0).rgb*select(1.,2.,x==0||y==0); } } return vec4f(c/16,1); }
`;
// alone in salita e in discesa, tutto in una passata di calcolo
export const BLOOM_DOWN = `
@group(0) @binding(0) var tC:texture_2d<f32>; @group(0) @binding(1) var s:sampler; @group(0) @binding(2) var o:texture_storage_2d<rgba16float,write>;
@compute @workgroup_size(8,8) fn cs(@builtin(global_invocation_id) g:vec3u){ let d=textureDimensions(o); if(any(g.xy>=d)){ return; } let u=(vec2f(g.xy)+.5)/vec2f(d); let e=1/vec2f(textureDimensions(tC)); var c=textureSampleLevel(tC,s,u,0).rgb*4; let O=array<vec2f,12>(vec2f(-1,-1),vec2f(1,-1),vec2f(-1,1),vec2f(1,1),vec2f(-2,0),vec2f(2,0),vec2f(0,-2),vec2f(0,2),vec2f(-2,-2),vec2f(2,-2),vec2f(-2,2),vec2f(2,2)); for(var k=0;k<12;k++){ c+=textureSampleLevel(tC,s,u+O[k]*e,0).rgb*select(select(1.,2.,k<8),4.,k<4); } textureStore(o,g.xy,vec4f(min(c/32,vec3f(300)),1)); }
`;
export const BLOOM_UP = `
override K=1.;
@group(0) @binding(0) var tA:texture_2d<f32>; @group(0) @binding(1) var tB:texture_2d<f32>; @group(0) @binding(2) var s:sampler; @group(0) @binding(3) var o:texture_storage_2d<rgba16float,write>;
fn up(t:texture_2d<f32>,u:vec2f)->vec3f{ let e=1/vec2f(textureDimensions(t)); var c=textureSampleLevel(t,s,u,0).rgb*4; for(var y=-1;y<=1;y++){ for(var x=-1;x<=1;x++){ if(x==0&&y==0){ continue; } c+=textureSampleLevel(t,s,u+vec2f(f32(x),f32(y))*e,0).rgb*select(1.,2.,x==0||y==0); } } return c/16; }
@compute @workgroup_size(8,8) fn cs(@builtin(global_invocation_id) g:vec3u){ let d=textureDimensions(o); if(any(g.xy>=d)){ return; } let u=(vec2f(g.xy)+.5)/vec2f(d); var c=up(tA,u); if(K>0){ c+=up(tB,u); } textureStore(o,g.xy,vec4f(c,1)); }
`;
// esposizione: media logaritmica pesata al centro, inseguita nel tempo
export const METER = `
struct E{ v:f32, t:f32, a:f32, b:f32 }; @group(0) @binding(0) var<storage,read_write> X:E; @group(0) @binding(1) var tC:texture_2d<f32>; @group(0) @binding(2) var<uniform> Q:vec4f; // dt, minimo, massimo, scatto
@compute @workgroup_size(1) fn cs(){ let d=vec2i(textureDimensions(tC)); var l=0.; var w=0.; for(var y=0;y<d.y;y++){ for(var x=0;x<d.x;x++){ let u=(vec2f(vec2i(x,y))+.5)/vec2f(d)*2-1; let g=exp(-1.1*u.x*u.x-1.5*(u.y+.12)*(u.y+.12)); l+=log2(clamp(dot(textureLoad(tC,vec2i(x,y),0).rgb,vec3f(.2126,.7152,.0722)),.004,6.))*g; w+=g; } } let m=l/w; let key=.170*exp2(clamp((m+2.)*.13,-.34,.32)); let e=clamp(key/exp2(m),Q.y,Q.z); X.t=e; if(Q.w>.5||X.v<=0){ X.v=e; } else { let r=select(1.5,3.2,e<X.v); X.v=X.v*exp2((log2(e)-log2(X.v))*(1-exp(-Q.x*r))); } }
`;
export const FINAL = POST_U + `
struct E{ v:f32, t:f32, a:f32, b:f32 };
@group(0) @binding(2) var tC:texture_2d<f32>; @group(0) @binding(3) var tH:texture_2d<f32>; @group(0) @binding(4) var tB:texture_2d<f32>; @group(0) @binding(5) var<storage,read> X:E;
fn curve(x:vec3f)->vec3f{ let a=mat3x3f(.842479062253094,.0423282422610123,.0423756549057051,.0784335999999992,.878468636469772,.0784336,.0792237451477643,.0791661274605434,.879142973793104)*x; let l=clamp((log2(max(a,vec3f(1e-9)))+12.47393)/16.5,vec3f(0),vec3f(1)); let y=l; let y2=y*y; let y4=y2*y2; return 15.5*y4*y2-40.14*y4*y+31.96*y4-6.868*y2*y+.4298*y2+.1191*y-.00232; }
fn look(v:vec3f)->vec3f{ let l=lum(v); let c=pow(max(v*vec3f(.995,1.,1.02),vec3f(0)),vec3f(1.16)); return mix(vec3f(lum(c)),c,1.17)+l*0; }
fn fin(x:vec3f)->vec3f{ let m=mat3x3f(1.19687900512017,-.0528968517574562,-.0529716355144438,-.0980208811401368,1.15190312990417,-.0980434501171241,-.0990297440797205,-.0989611768448433,1.15107367264116); return clamp(m*x,vec3f(0),vec3f(1)); }
fn h3(p:vec3f)->f32{ var q=fract(p*vec3f(.1031,.1030,.0973)); q+=dot(q,q.zyx+31.32); return fract((q.x+q.y)*q.z); }
fn pick(u:vec2f)->vec3f{ let h=textureSampleLevel(tH,s,u,0); return mix(textureSampleLevel(tC,s,u,0).rgb,h.rgb,h.a*step(1e-5,U.a.y)); }
@fragment fn fs(i:FO)->@location(0) vec4f{ let q=i.u-.5; let r2=dot(q*vec2f(1,U.o.y/U.o.x)*2,q*vec2f(1,U.o.y/U.o.x)*2); let ca=q*r2*.0016; var c=vec3f(pick(i.u+ca).r,pick(i.u).g,pick(i.u-ca).b);
  let sh=c-(textureSampleLevel(tC,s,i.u+vec2f(U.o.z,0),0).rgb+textureSampleLevel(tC,s,i.u-vec2f(U.o.z,0),0).rgb+textureSampleLevel(tC,s,i.u+vec2f(0,U.o.w),0).rgb+textureSampleLevel(tC,s,i.u-vec2f(0,U.o.w),0).rgb)*.25; c=max(c+clamp(sh*.35,-c*.25,c*.25)*(1-textureSampleLevel(tH,s,i.u,0).a),vec3f(0));
  let b=textureSampleLevel(tB,s,i.u,0).rgb*U.d.x; c=mix(c,b,.045*U.b.z)+max(b-vec3f(1.2),vec3f(0))*vec3f(.05,.022,.010)*U.b.z; c*=X.v*U.b.x; c*=1-U.b.w*smoothstep(.15,1.35,r2);
  var o=fin(look(curve(c))); let g=h3(vec3f(floor(i.p.xy/1.35),U.c.z%211))+h3(vec3f(i.p.xy,U.c.z%197+300))-1; let l=lum(o); o+=g*U.b.y*(.35+.65*sqrt(l)*(1-l)*2)+(ign(i.p.xy*1.7+3.)-.5)/255; return vec4f(pow(max(o,vec3f(0)),vec3f(1.0))*U.c.w,1); }
`;
