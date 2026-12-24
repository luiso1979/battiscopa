// compilare: g++ -O3 -march=native -std=c++17 native/sdfb.cpp -I$EMBREE/include -L$EMBREE/lib -lembree4 -lpthread -Wl,-rpath,$EMBREE/lib -o ../build/sdfb
// Distanza con segno dagli oggetti fermi, a mattoncini di 8 passi (9x9x9 valori): byte con segno, un'unita = 1 mm.
// Dove non c'e niente entro 127 mm il mattoncino manca. ingresso: intestazione, scatole in cui gli urti contano, vertici, triangoli
#include <embree4/rtcore.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <thread>
#include <atomic>
#include <cstring>
#include <algorithm>
using namespace std; struct V{float x,y,z;}; static V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};} static V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} static V operator*(V a,float s){return{a.x*s,a.y*s,a.z*s};} static float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
vector<V>P; vector<int>F; RTCScene sc; static float SOL=1e9f; // quota del solaio: chi sta sotto non deve contare le cose di sopra
static V closest(V p,V a,V b,V c){ V ab=b-a,ac=c-a,ap=p-a; float d1=dot(ab,ap),d2=dot(ac,ap); if(d1<=0&&d2<=0)return a; V bp=p-b; float d3=dot(ab,bp),d4=dot(ac,bp); if(d3>=0&&d4<=d3)return b; float vc=d1*d4-d3*d2; if(vc<=0&&d1>=0&&d3<=0)return a+ab*(d1/(d1-d3)); V cp=p-c; float d5=dot(ab,cp),d6=dot(ac,cp); if(d6>=0&&d5<=d6)return c; float vb=d5*d2-d1*d6; if(vb<=0&&d2>=0&&d6<=0)return a+ac*(d2/(d2-d6)); float va=d3*d6-d5*d4; if(va<=0&&(d4-d3)>=0&&(d5-d6)>=0)return b+(c-b)*((d4-d3)/((d4-d3)+(d5-d6))); float n=1/(va+vb+vc); return a+ab*(vb*n)+ac*(vc*n); }
struct Q{float best;}; static bool cb(RTCPointQueryFunctionArguments*a){ V p{a->query->x,a->query->y,a->query->z}; int t=a->primID; V d=closest(p,P[F[t*3]],P[F[t*3+1]],P[F[t*3+2]])-p; float l=sqrtf(dot(d,d)); Q*q=(Q*)a->userPtr; if(l<q->best){q->best=l;a->query->radius=l;return true;} return false; }
static float dist(V p,float r){ RTCPointQuery q{p.x,p.y,p.z,0,r}; RTCPointQueryContext cx; rtcInitPointQueryContext(&cx); Q u{r}; rtcPointQuery(sc,&q,&cx,nullptr,&u); return u.best; }
static int wind(V o,V d){ int w=0; float L=o.z<SOL?min(4.f,(SOL-o.z)/d.z):4.f; for(int k=0;k<60&&L>0;k++){ RTCRayHit r; memset(&r,0,sizeof r); r.ray.org_x=o.x;r.ray.org_y=o.y;r.ray.org_z=o.z;r.ray.dir_x=d.x;r.ray.dir_y=d.y;r.ray.dir_z=d.z;r.ray.tfar=L;r.ray.mask=-1;r.hit.geomID=RTC_INVALID_GEOMETRY_ID;r.hit.instID[0]=RTC_INVALID_GEOMETRY_ID; rtcIntersect1(sc,&r); if(r.hit.geomID==RTC_INVALID_GEOMETRY_ID)break; w+=(r.hit.Ng_x*d.x+r.hit.Ng_y*d.y+r.hit.Ng_z*d.z)>0?1:-1; o=o+d*(r.ray.tfar+1e-5f); L-=r.ray.tfar+1e-5f; } return w; }
static bool inside(V p){ int a=0; V ds[3]={{.31f,.52f,.79f},{-.67f,.21f,.71f},{.13f,-.83f,.54f}}; for(auto e:ds) a+=wind(p,e)>0; return a>=2; }
int main(int c,char**v){ FILE*f=fopen(v[1],"rb"); int h[8]; float g[4]; if(fread(h,4,8,f)!=8||fread(g,4,4,f)!=4)return 1; vector<float>B(h[5]*6); P.resize(h[0]);F.resize(h[1]*3); if(fread(B.data(),4,B.size(),f)!=B.size()||fread(P.data(),12,h[0],f)!=(size_t)h[0]||fread(F.data(),12,h[1],f)!=(size_t)h[1])return 1; fclose(f); if(h[6])SOL=h[6]*.001f; int bx=h[2],by=h[3],bz=h[4]; float s=g[3];
  RTCDevice dv=rtcNewDevice(nullptr); sc=rtcNewScene(dv); rtcSetSceneFlags(sc,RTC_SCENE_FLAG_ROBUST); RTCGeometry ge=rtcNewGeometry(dv,RTC_GEOMETRY_TYPE_TRIANGLE); memcpy(rtcSetNewGeometryBuffer(ge,RTC_BUFFER_TYPE_VERTEX,0,RTC_FORMAT_FLOAT3,12,h[0]),P.data(),h[0]*12); memcpy(rtcSetNewGeometryBuffer(ge,RTC_BUFFER_TYPE_INDEX,0,RTC_FORMAT_UINT3,12,h[1]),F.data(),h[1]*12); rtcSetGeometryPointQueryFunction(ge,cb); rtcCommitGeometry(ge); rtcAttachGeometry(sc,ge); rtcCommitScene(sc);
  int nb=bx*by*bz; vector<unsigned>ix(nb,0); vector<vector<signed char>>D(nb); atomic<int>at{0}; vector<thread>T; float hd=4*s*1.7321f;
  for(unsigned t=0;t<thread::hardware_concurrency();t++)T.emplace_back([&]{ for(;;){int b=at++; if(b>=nb)break; int z=b/(bx*by),y=b/bx%by,x=b%bx; V lo{g[0]+x*8*s,g[1]+y*8*s,g[2]+z*8*s},m{lo.x+4*s,lo.y+4*s,lo.z+4*s}; bool vale=false; for(int k=0;k<h[5]&&!vale;k++){ float*q=&B[k*6]; vale=lo.x+8*s>=q[0]&&lo.x<=q[1]&&lo.y+8*s>=q[2]&&lo.y<=q[3]&&lo.z+8*s>=q[4]&&lo.z<=q[5]; } if(!vale)continue;
      float R=.128f+hd; float d0=dist(m,R); if(d0>=R-1e-4f){ ix[b]=inside(m)?1:0; continue; } auto&O=D[b]; O.resize(729); for(int k=0;k<9;k++)for(int j=0;j<9;j++)for(int i=0;i<9;i++){ V p{lo.x+i*s,lo.y+j*s,lo.z+k*s}; float d=dist(p,.128f); if(inside(p))d=-d; O[(k*9+j)*9+i]=(signed char)max(-127.f,min(127.f,roundf((d-.0015f)*1000))); } ix[b]=2; } }); for(auto&t:T)t.join();
  unsigned n=0; for(int b=0;b<nb;b++) if(ix[b]==2) ix[b]=2+n++; f=fopen(v[2],"wb"); fwrite(&n,4,1,f); fwrite(ix.data(),4,nb,f); for(int b=0;b<nb;b++) if(!D[b].empty()) fwrite(D[b].data(),1,729,f); fclose(f); printf("mattoncini %u su %d\n",n,nb); return 0; }
