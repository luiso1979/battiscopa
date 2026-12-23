// compilare: g++ -O3 -march=native -ffast-math -std=c++17 native/bake.cpp -I$EMBREE/include -L$EMBREE/lib -lembree4 -lpthread -Wl,-rpath,$EMBREE/lib -o ../build/bake
// Luce della casa: radiosita con raccolta finale su Embree. Ogni superficie tiene B = irradianza/pi; il sole diretto resta fuori dal risultato perche lo disegna il gioco.
// uso: bake ingresso.bin uscita.bin raggi_finali passaggi
#include <embree4/rtcore.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <cstring>
#include <algorithm>
#include <thread>
#include <atomic>
#include <chrono>
#include <functional>
#include <string>
using namespace std; typedef float f32;
struct V{f32 x,y,z;}; static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} static inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};} static inline V operator*(V a,f32 s){return{a.x*s,a.y*s,a.z*s};} static inline V operator*(V a,V b){return{a.x*b.x,a.y*b.y,a.z*b.z};} static inline f32 dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};} static inline f32 len(V a){return sqrtf(dot(a,a));} static inline V norm(V a){f32 l=len(a);return l>1e-12f?a*(1/l):a;}
static const f32 PI=3.14159265f;
struct Rng{uint64_t s;uint32_t n(){uint64_t o=s;s=o*6364136223846793005ULL+1442695040888963407ULL;uint32_t x=((o>>18)^o)>>27,r=o>>59;return(x>>r)|(x<<((-r)&31));} f32 f(){return (n()>>8)*(1.f/16777216.f);}};
int nV,nT,nVL,W,H,SW,SH,nS,nP; vector<V>P,N,alb,emi; vector<int>F; vector<uint8_t>fl; vector<f32>uv; vector<V>sky; struct Sph{V c;f32 r;V L;}; vector<Sph>S; struct Por{V o,a,b,n;f32 A;V L;int sky;}; vector<Por>Q; V sunD,sunE; f32 sunR; RTCScene scene;
vector<V>VB,VS,LB,LS; // cielo+lampade+rimbalzi, sole diretto; per vertice e per punto della mappa
static void rd(FILE*f,void*p,size_t n){ if(fread(p,1,n,f)!=n){fprintf(stderr,"file corto\n");exit(1);} }
static inline void basis(V n,V&t,V&b){ f32 s=copysignf(1.f,n.z),a=-1/(s+n.z),c=n.x*n.y*a; t={1+s*n.x*n.x*a,s*c,-s*n.x}; b={c,s+n.y*n.y*a,-n.y}; }
static inline V skyL(V d){ f32 u=.5f+atan2f(d.x,-d.y)/(2*PI); f32 v=acosf(min(1.f,max(-1.f,d.z)))/PI; int x=min(SW-1,max(0,int(u*SW))),y=min(SH-1,max(0,int(v*SH))); return sky[y*SW+x]; }
struct Hit{int t;f32 u,v,d;bool back;};
static inline bool trace(V o,V d,f32 tmax,Hit&h){ RTCRayHit r; r.ray.org_x=o.x;r.ray.org_y=o.y;r.ray.org_z=o.z;r.ray.dir_x=d.x;r.ray.dir_y=d.y;r.ray.dir_z=d.z;r.ray.tnear=0;r.ray.tfar=tmax;r.ray.mask=-1;r.ray.flags=0;r.ray.time=0;r.hit.geomID=RTC_INVALID_GEOMETRY_ID;r.hit.instID[0]=RTC_INVALID_GEOMETRY_ID; rtcIntersect1(scene,&r); if(r.hit.geomID==RTC_INVALID_GEOMETRY_ID)return false; h.t=r.hit.primID;h.u=r.hit.u;h.v=r.hit.v;h.d=r.ray.tfar;h.back=(r.hit.Ng_x*d.x+r.hit.Ng_y*d.y+r.hit.Ng_z*d.z)>0;return true; }
static vector<int> prim; // indice embree -> triangolo
static const f32 THRU=.22f;
static inline f32 visible(V o,V d,f32 tmax){ f32 T=1; for(int k=0;k<6;k++){ Hit h; if(!trace(o,d,tmax,h))return T; int t=prim[h.t]; if(!(fl[t]&2))return 0; T*=THRU; o=o+d*(h.d+2e-4f); tmax-=h.d+2e-4f; if(tmax<=0)return T; } return 0; }
static inline V lookLM(const vector<V>&A,int t,f32 u,f32 v){ const int*f=&F[t*3]; f32 w=1-u-v; f32 x=(uv[(f[0]-nVL)*2]*w+uv[(f[1]-nVL)*2]*u+uv[(f[2]-nVL)*2]*v),y=(uv[(f[0]-nVL)*2+1]*w+uv[(f[1]-nVL)*2+1]*u+uv[(f[2]-nVL)*2+1]*v); int X=min(W-1,max(0,int(x))),Y=min(H-1,max(0,int(y))); return A[Y*W+X]; }
static inline V getB(int t,f32 u,f32 v,bool sun){ if(fl[t]&4){ V a=lookLM(LB,t,u,v); return sun?a+lookLM(LS,t,u,v):a; } const int*f=&F[t*3]; f32 w=1-u-v; V a=VB[f[0]]*w+VB[f[1]]*u+VB[f[2]]*v; return sun?a+VS[f[0]]*w+VS[f[1]]*u+VS[f[2]]*v:a; }
static inline bool outside(V p){ return p.y<-.345f||p.x>12.345f; }
static inline V up(V p,V g){ return p+g*2.5e-4f; }
// luce del cielo attraverso le finestre e delle lampade: k(d, L) riceve direzione e radianza per angolo solido
template<class K> static inline void direct(V p,Rng&r,int nsky,int nlam,K k){
  if(!outside(p)) for(auto&q:Q){ if(q.sky){ f32 side=dot(p-q.o,q.n); if(side<1e-4f) continue; } int m=max(1,(int)roundf(sqrtf((f32)nsky))); if(!q.sky) m=max(1,m/2); f32 w=1.f/(m*m);
    for(int i=0;i<m;i++)for(int j=0;j<m;j++){ f32 a=(i+r.f())/m,b=(j+r.f())/m; V x=q.o+q.a*a+q.b*b; V d=x-p; f32 l2=dot(d,d); if(l2<1e-6f)continue; f32 l=sqrtf(l2); d=d*(1/l); f32 c=-dot(d,q.n); if(c<=0)continue; f32 g=c/max(l2,.0016f)*q.A*w; if(!k(d,V{0,0,0},0.f))continue; f32 T=visible(p,d,q.sky?1e9f:l-1e-3f); if(T<=0)continue; k(d,(q.sky?skyL(d):q.L)*T,g); } }
  for(auto&s:S){ V c=s.c-p; f32 l2=dot(c,c),l=sqrtf(l2); if(l>9) continue; f32 st2=min(.9999f,s.r*s.r/l2),ct=sqrtf(1-st2),om=2*PI*(1-ct); V a=c*(1/l),t,b; basis(a,t,b); int m=s.r>.1f?nlam:max(1,nlam/4); if(!k(a,V{0,0,0},0.f)&&st2<.02f)continue;
    for(int i=0;i<m;i++){ f32 z=1-(i+r.f())/m*(1-ct),q=sqrtf(max(0.f,1-z*z)),h=2*PI*r.f(); V d=a*z+t*(q*cosf(h))+b*(q*sinf(h)); f32 T=visible(p,d,l-s.r*.9f); if(T>0) k(d,s.L*T,om/m); } }
}
static inline V sunAt(V p,Rng&r,int n){ V t,b; basis(sunD,t,b); f32 T=0; for(int i=0;i<n;i++){ f32 q=sunR*sqrtf((i+r.f())/n),h=2*PI*r.f(); T+=visible(p,norm(sunD+t*(q*cosf(h))+b*(q*sinf(h))),1e9f);} return sunE*(T/n/PI); }
struct Acc{V b,s;f32 bad,n;};
// un punto: aggiunge a A. gather: raggi di raccolta; se 0 solo luce diretta
static inline void shade(V p,V g,V n,bool trans,Rng&r,int nsky,int nlam,int nsun,int ng,f32 rx,f32 ry,int base,int total,Acc&A,bool doDirect){
  for(int s=0;s<(trans?2:1);s++){ V nn=s?n*-1:n,gg=s?g*-1:g; f32 wt=trans?.5f:1.f; V o=up(p,gg);
    if(doDirect){ V sum{0,0,0}; direct(o,r,nsky,nlam,[&](V d,V L,f32 w){ f32 c=dot(d,nn); if(c<=0||dot(d,gg)<=0)return false; if(w>0) sum=sum+L*(c*w/PI); return true; }); A.b=A.b+sum*wt; f32 c=dot(sunD,nn); if(c>0&&dot(sunD,gg)>0) A.s=A.s+sunAt(o,r,nsun)*(c*wt); }
    V t,b; basis(nn,t,b); bool out=outside(p);
    for(int i=0;i<ng;i++){ f32 k=base+i; f32 a=rx+k*.7548776662f,c=ry+k*.5698402910f; a-=floorf(a); c-=floorf(c); f32 q=sqrtf(a),h=2*PI*c; V d=t*(q*cosf(h))+b*(q*sinf(h))+nn*sqrtf(max(0.f,1-a)); if(dot(d,gg)<=1e-3f)continue; Hit H; A.n+=wt;
      if(!trace(o,d,1e9f,H)){ if(out) A.b=A.b+skyL(d)*(wt/total); continue; } int x=prim[H.t]; if(H.back&&!(fl[x]&(2|8))){ if(H.d<.6f) A.bad+=wt; continue; } A.b=A.b+(alb[x]*getB(x,H.u,H.v,true)+emi[x])*(wt/total); } } }
static void par(int n,int chunk,const char*what,function<void(int,Rng&)>f){ atomic<int>at{0}; int nt=thread::hardware_concurrency(); auto t0=chrono::steady_clock::now(); vector<thread>T; for(int i=0;i<nt;i++)T.emplace_back([&,i]{ Rng r{(uint64_t)i*7919+12345}; for(;;){int a=at.fetch_add(chunk); if(a>=n)break; for(int j=a;j<min(n,a+chunk);j++){ r.s=(uint64_t)j*0x9E3779B97F4A7C15ULL+777; r.n(); f(j,r);} }}); for(auto&t:T)t.join(); printf("  %s: %.1fs\n",what,chrono::duration<double>(chrono::steady_clock::now()-t0).count()); fflush(stdout); }
int main(int c,char**v){
  FILE*f=fopen(v[1],"rb"); int h[16]; rd(f,h,64); nV=h[0];nT=h[1];nVL=h[2];W=h[3];H=h[4];SW=h[5];SH=h[6];nS=h[7];nP=h[8]; int gx=h[9],gy=h[10],gz=h[11]; int NF=atoi(v[3]),PASS=atoi(v[4]);
  P.resize(nV);N.resize(nV);F.resize(nT*3);alb.resize(nT);emi.resize(nT);fl.resize(nT);uv.resize((nV-nVL)*2);sky.resize(SW*SH); rd(f,P.data(),nV*12);rd(f,N.data(),nV*12);rd(f,F.data(),nT*12);rd(f,alb.data(),nT*12);rd(f,emi.data(),nT*12);rd(f,fl.data(),nT);rd(f,uv.data(),uv.size()*4);rd(f,sky.data(),SW*SH*12); f32 sn[7]; rd(f,sn,28); sunD=norm({sn[0],sn[1],sn[2]});sunE={sn[3],sn[4],sn[5]};sunR=sn[6]; S.resize(nS);rd(f,S.data(),nS*28); Q.resize(nP); for(auto&q:Q){ f32 t[13]; rd(f,t,52); q.o={t[0],t[1],t[2]};q.a={t[3],t[4],t[5]};q.b={t[6],t[7],t[8]};q.L={t[9],t[10],t[11]};q.sky=t[12]>.5f; V n=cross(q.a,q.b); q.A=len(n); q.n=norm(n);} vector<f32>gp(gx*gy*gz*3); rd(f,gp.data(),gp.size()*4); fclose(f);
  RTCDevice dev=rtcNewDevice(nullptr); scene=rtcNewScene(dev); rtcSetSceneBuildQuality(scene,RTC_BUILD_QUALITY_HIGH); rtcSetSceneFlags(scene,RTC_SCENE_FLAG_ROBUST); RTCGeometry g=rtcNewGeometry(dev,RTC_GEOMETRY_TYPE_TRIANGLE); for(int i=0;i<nT;i++) if(!(fl[i]&1)) prim.push_back(i); f32*vb=(f32*)rtcSetNewGeometryBuffer(g,RTC_BUFFER_TYPE_VERTEX,0,RTC_FORMAT_FLOAT3,12,nV); memcpy(vb,P.data(),nV*12); unsigned*ib=(unsigned*)rtcSetNewGeometryBuffer(g,RTC_BUFFER_TYPE_INDEX,0,RTC_FORMAT_UINT3,12,prim.size()); for(size_t i=0;i<prim.size();i++)for(int k=0;k<3;k++)ib[i*3+k]=F[prim[i]*3+k]; rtcCommitGeometry(g); rtcAttachGeometry(scene,g); rtcCommitScene(scene);
  // punti della mappa
  struct Tx{int t;f32 a,b;int x;}; vector<Tx>tx; { vector<int>own(W*H,-1); vector<f32>best(W*H,1e9f); vector<f32>ba(W*H),bb(W*H); for(int t=0;t<nT;t++)if(fl[t]&4){ f32 x[3],y[3]; for(int k=0;k<3;k++){x[k]=uv[(F[t*3+k]-nVL)*2];y[k]=uv[(F[t*3+k]-nVL)*2+1];} f32 ar=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0]); if(fabsf(ar)<1e-9f)continue; int x0=max(0,(int)floorf(min({x[0],x[1],x[2]})-1)),x1=min(W-1,(int)ceilf(max({x[0],x[1],x[2]})+1)),y0=max(0,(int)floorf(min({y[0],y[1],y[2]})-1)),y1=min(H-1,(int)ceilf(max({y[0],y[1],y[2]})+1));
      for(int Y=y0;Y<=y1;Y++)for(int X=x0;X<=x1;X++){ f32 px=X+.5f,py=Y+.5f; f32 u=((px-x[0])*(y[2]-y[0])-(x[2]-x[0])*(py-y[0]))/ar,w=((x[1]-x[0])*(py-y[0])-(px-x[0])*(y[1]-y[0]))/ar; f32 d=0; if(u<0||w<0||u+w>1){ // punto piu vicino del triangolo
            f32 bd=1e9f,bu=0,bw=0; for(int e=0;e<3;e++){int a=e,b=(e+1)%3; f32 ex=x[b]-x[a],ey=y[b]-y[a],l=ex*ex+ey*ey,s=l>0?min(1.f,max(0.f,((px-x[a])*ex+(py-y[a])*ey)/l)):0; f32 qx=x[a]+ex*s-px,qy=y[a]+ey*s-py,dd=qx*qx+qy*qy; if(dd<bd){bd=dd; f32 B[3]={0,0,0}; B[a]=1-s;B[b]=s; bu=B[1];bw=B[2];} } if(bd>1.0f)continue; d=bd; u=bu; w=bw; }
          int i=Y*W+X; if(d<best[i]){best[i]=d;own[i]=t;ba[i]=u;bb[i]=w;} } } for(int i=0;i<W*H;i++)if(own[i]>=0)tx.push_back({own[i],ba[i],bb[i],i}); }
  printf("triangoli %d, vertici %d, punti %zu, luci %d+%d\n",nT,nVL,tx.size(),nS,nP); fflush(stdout);
  // triangoli attorno a ogni vertice
  vector<int>as(nVL+1,0),ad; vector<f32>area(nT); for(int t=0;t<nT;t++){ V a=P[F[t*3]],b=P[F[t*3+1]],d=P[F[t*3+2]]; area[t]=len(cross(b-a,d-a)); if(!(fl[t]&4)&&F[t*3]<nVL)for(int k=0;k<3;k++)as[F[t*3+k]+1]++; } for(int i=0;i<nVL;i++)as[i+1]+=as[i]; ad.resize(as[nVL]); {vector<int>q(as.begin(),as.end()-1); for(int t=0;t<nT;t++)if(!(fl[t]&4)&&F[t*3]<nVL)for(int k=0;k<3;k++)ad[q[F[t*3+k]]++]=t;}
  VB.assign(nV,{0,0,0});VS=VB;LB.assign(W*H,{0,0,0});LS=LB; vector<V>VD(nV,{0,0,0}),LD(W*H,{0,0,0}); vector<uint8_t>bad(W*H,0),vbad(nVL,0);
  auto doV=[&](int i,Rng&r,int spp,int nsky,int nlam,int nsun,int ng,bool dir,V*out,V*sun,uint8_t*bd){ int a=as[i],m=as[i+1]-a; if(!m){*out={0,0,0};return;} f32 tot=0; for(int k=0;k<m;k++)tot+=area[ad[a+k]]; Acc A{{0,0,0},{0,0,0},0,0}; f32 rx=r.f(),ry=r.f(); for(int s=0;s<spp;s++){ f32 q=(s+r.f())/spp*tot; int k=0; while(k<m-1&&q>area[ad[a+k]]){q-=area[ad[a+k]];k++;} int t=ad[a+k]; int me=F[t*3]==i?0:F[t*3+1]==i?1:2; f32 x=sqrtf(r.f()),y=r.f(); f32 B[3]={1-x,x*(1-y),x*y}; int mx=B[0]>B[1]?(B[0]>B[2]?0:2):(B[1]>B[2]?1:2); swap(B[mx],B[me]); V p{0,0,0},n{0,0,0}; for(int e=0;e<3;e++){p=p+P[F[t*3+e]]*B[e];n=n+N[F[t*3+e]]*B[e];} n=norm(n); V ge=norm(cross(P[F[t*3+1]]-P[F[t*3]],P[F[t*3+2]]-P[F[t*3]])); if(dot(ge,n)<0)ge=ge*-1; shade(p,ge,n,fl[t]&2,r,nsky,nlam,nsun,ng,rx,ry,s*ng,spp*ng,A,dir);} f32 w=1.f/spp; if(dir){ /* la parte diretta e sommata spp volte, quella raccolta e gia mediata */ } *out=A.b; if(sun)*sun=A.s*w; if(bd)*bd=A.bad>.3f*A.n; };
  auto doL=[&](Tx&T,Rng&r,int spp,int nsky,int nlam,int nsun,int ng,bool dir,V*out,V*sun,uint8_t*bd){ int t=T.t; V p0=P[F[t*3]],e1=P[F[t*3+1]]-p0,e2=P[F[t*3+2]]-p0; V ge=norm(cross(e1,e2)); f32 x[3],y[3]; for(int k=0;k<3;k++){x[k]=uv[(F[t*3+k]-nVL)*2];y[k]=uv[(F[t*3+k]-nVL)*2+1];} f32 ar=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0]); f32 ux=(y[2]-y[0])/ar,uy=-(x[2]-x[0])/ar,wx=-(y[1]-y[0])/ar,wy=(x[1]-x[0])/ar; Acc A{{0,0,0},{0,0,0},0,0}; f32 rx=r.f(),ry=r.f(); for(int s=0;s<spp;s++){ f32 jx=r.f()-.5f,jy=r.f()-.5f; f32 u=T.a+jx*ux+jy*uy,w=T.b+jx*wx+jy*wy; u=max(0.f,min(1.f,u));w=max(0.f,min(1.f-u,w)); V p=p0+e1*u+e2*w; V n=norm(N[F[t*3]]*(1-u-w)+N[F[t*3+1]]*u+N[F[t*3+2]]*w); V g=dot(ge,n)<0?ge*-1:ge; shade(p,g,n,fl[t]&2,r,nsky,nlam,nsun,ng,rx,ry,s*ng,spp*ng,A,dir);} *out=A.b; if(sun)*sun=A.s*(1.f/spp); if(bd)*bd=A.bad>.3f*A.n; };
  // luce diretta: spp punti, somma divisa qui
  auto directAll=[&](int spp,int nsky,int nlam,const char*s){ par(nVL,256,(string(s)+" vertici").c_str(),[&](int i,Rng&r){ V o; doV(i,r,spp,nsky,nlam,2,0,true,&o,&VS[i],nullptr); VD[i]=o*(1.f/spp); }); par(tx.size(),256,(string(s)+" mappa").c_str(),[&](int i,Rng&r){ V o; doL(tx[i],r,spp,nsky,nlam,2,0,true,&o,&LS[tx[i].x],nullptr); LD[tx[i].x]=o*(1.f/spp); }); };
  directAll(4,4,2,"diretta"); VB=VD; LB=LD;
  for(int p=0;p<PASS;p++){ vector<V>v2=VD,l2=LD; int n=16; par(nVL,256,"rimbalzo vertici",[&](int i,Rng&r){ V o; r.s+=p*999; doV(i,r,4,0,0,0,n/4*2,false,&o,nullptr,nullptr); v2[i]=VD[i]+o; }); par(tx.size(),256,"rimbalzo mappa",[&](int i,Rng&r){ V o; r.s+=p*999; doL(tx[i],r,4,0,0,0,n/4*2,false,&o,nullptr,nullptr); l2[tx[i].x]=LD[tx[i].x]+o; }); VB=v2; LB=l2; }
  if(NF>64) directAll(8,16,8,"diretta fine");
  { vector<V>v2=VD,l2=LD; int sp=NF>64?16:8; par(nVL,128,"finale vertici",[&](int i,Rng&r){ V o; doV(i,r,sp,0,0,0,NF/sp,false,&o,nullptr,&vbad[i]); v2[i]=VD[i]+o; }); par(tx.size(),128,"finale mappa",[&](int i,Rng&r){ V o; doL(tx[i],r,sp,0,0,0,NF/sp,false,&o,nullptr,&bad[tx[i].x]); l2[tx[i].x]=LD[tx[i].x]+o; }); VB=v2; LB=l2; }
  // volume: armoniche L0 L1 della radianza (senza sole diretto)
  int ng=gx*gy*gz; vector<f32>G(ng*12,0); vector<uint8_t>gb(ng,0); int NR=NF>64?768:192; par(ng,64,"volume",[&](int i,Rng&r){ V p{gp[i*3],gp[i*3+1],gp[i*3+2]}; f32*o=&G[i*12]; auto add=[&](V d,V L,f32 w){ f32 y[4]={.282095f,.488603f*d.x,.488603f*d.y,.488603f*d.z}; for(int k=0;k<4;k++){o[k*3]+=L.x*w*y[k];o[k*3+1]+=L.y*w*y[k];o[k*3+2]+=L.z*w*y[k];} }; direct(p,r,NF>64?64:16,8,[&](V d,V L,f32 w){ if(w>0)add(d,L,w); return true; }); f32 rx=r.f(),ry=r.f(); int nb=0; for(int s=0;s<NR;s++){ f32 a=rx+s*.7548776662f,b=ry+s*.5698402910f; a-=floorf(a); b-=floorf(b); f32 z=1-2*a,q=sqrtf(max(0.f,1-z*z)); V d{q*cosf(2*PI*b),q*sinf(2*PI*b),z}; Hit H; if(!trace(p,d,1e9f,H)){ if(outside(p)) add(d,skyL(d),4*PI/NR); continue; } int x=prim[H.t]; if(H.back&&!(fl[x]&(2|8))){nb++;continue;} add(d,alb[x]*getB(x,H.u,H.v,true)+emi[x],4*PI/NR);} gb[i]=nb>NR*.22f; });
  f=fopen(v[2],"wb"); fwrite(VB.data(),12,nVL,f); fwrite(VS.data(),12,nVL,f); fwrite(vbad.data(),1,nVL,f); fwrite(LB.data(),12,W*H,f); fwrite(LS.data(),12,W*H,f); fwrite(bad.data(),1,W*H,f); vector<int>own(W*H,-1); for(auto&t:tx)own[t.x]=t.t; fwrite(own.data(),4,W*H,f); fwrite(G.data(),4,G.size(),f); fwrite(gb.data(),1,ng,f); fclose(f); return 0; }
