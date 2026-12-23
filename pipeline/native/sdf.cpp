// compilare: g++ -O3 -march=native -std=c++17 native/sdf.cpp -I$EMBREE/include -L$EMBREE/lib -lembree4 -lpthread -Wl,-rpath,$EMBREE/lib -o ../build/sdf
// Distanza con segno dagli oggetti fermi, su una griglia regolare: byte con segno, un'unita = 1 mm
#include <embree4/rtcore.h>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <thread>
#include <atomic>
#include <cstring>
#include <algorithm>
using namespace std; struct V{float x,y,z;}; static V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};} static V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} static V operator*(V a,float s){return{a.x*s,a.y*s,a.z*s};} static float dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static V cross(V a,V b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
vector<V>P; vector<int>F; RTCScene sc;
static V closest(V p,V a,V b,V c){ V ab=b-a,ac=c-a,ap=p-a; float d1=dot(ab,ap),d2=dot(ac,ap); if(d1<=0&&d2<=0)return a; V bp=p-b; float d3=dot(ab,bp),d4=dot(ac,bp); if(d3>=0&&d4<=d3)return b; float vc=d1*d4-d3*d2; if(vc<=0&&d1>=0&&d3<=0)return a+ab*(d1/(d1-d3)); V cp=p-c; float d5=dot(ab,cp),d6=dot(ac,cp); if(d6>=0&&d5<=d6)return c; float vb=d5*d2-d1*d6; if(vb<=0&&d2>=0&&d6<=0)return a+ac*(d2/(d2-d6)); float va=d3*d6-d5*d4; if(va<=0&&(d4-d3)>=0&&(d5-d6)>=0)return b+(c-b)*((d4-d3)/((d4-d3)+(d5-d6))); float n=1/(va+vb+vc); return a+ab*(vb*n)+ac*(vc*n); }
struct Q{float best;}; static bool cb(RTCPointQueryFunctionArguments*a){ V p{a->query->x,a->query->y,a->query->z}; int t=a->primID; V d=closest(p,P[F[t*3]],P[F[t*3+1]],P[F[t*3+2]])-p; float l=sqrtf(dot(d,d)); Q*q=(Q*)a->userPtr; if(l<q->best){q->best=l;a->query->radius=l;return true;} return false; }
static int wind(V o,V d){ int w=0; for(int k=0;k<60;k++){ RTCRayHit r; memset(&r,0,sizeof r); r.ray.org_x=o.x;r.ray.org_y=o.y;r.ray.org_z=o.z;r.ray.dir_x=d.x;r.ray.dir_y=d.y;r.ray.dir_z=d.z;r.ray.tfar=4;r.ray.mask=-1;r.hit.geomID=RTC_INVALID_GEOMETRY_ID;r.hit.instID[0]=RTC_INVALID_GEOMETRY_ID; rtcIntersect1(sc,&r); if(r.hit.geomID==RTC_INVALID_GEOMETRY_ID)break; w+=(r.hit.Ng_x*d.x+r.hit.Ng_y*d.y+r.hit.Ng_z*d.z)>0?1:-1; o=o+d*(r.ray.tfar+1e-5f); } return w; }
int main(int c,char**v){ FILE*f=fopen(v[1],"rb"); int h[8]; float g[4]; if(fread(h,4,8,f)!=8||fread(g,4,4,f)!=4)return 1; P.resize(h[0]);F.resize(h[1]*3); if(fread(P.data(),12,h[0],f)!=(size_t)h[0]||fread(F.data(),12,h[1],f)!=(size_t)h[1])return 1; fclose(f); int nx=h[2],ny=h[3],nz=h[4]; float s=g[3];
  RTCDevice dv=rtcNewDevice(nullptr); sc=rtcNewScene(dv); rtcSetSceneFlags(sc,RTC_SCENE_FLAG_ROBUST); RTCGeometry ge=rtcNewGeometry(dv,RTC_GEOMETRY_TYPE_TRIANGLE); memcpy(rtcSetNewGeometryBuffer(ge,RTC_BUFFER_TYPE_VERTEX,0,RTC_FORMAT_FLOAT3,12,h[0]),P.data(),h[0]*12); memcpy(rtcSetNewGeometryBuffer(ge,RTC_BUFFER_TYPE_INDEX,0,RTC_FORMAT_UINT3,12,h[1]),F.data(),h[1]*12); rtcSetGeometryPointQueryFunction(ge,cb); rtcCommitGeometry(ge); rtcAttachGeometry(sc,ge); rtcCommitScene(sc);
  vector<signed char>D((size_t)nx*ny*nz); atomic<int>at{0}; vector<thread>T; for(unsigned t=0;t<thread::hardware_concurrency();t++)T.emplace_back([&]{ for(;;){int k=at++; if(k>=nz*ny)break; int z=k/ny,y=k%ny; for(int x=0;x<nx;x++){ V p{g[0]+x*s,g[1]+y*s,g[2]+z*s}; RTCPointQuery q{p.x,p.y,p.z,0,.128f}; RTCPointQueryContext cx; rtcInitPointQueryContext(&cx); Q u{.128f}; rtcPointQuery(sc,&q,&cx,nullptr,&u); float d=u.best; if(d<.128f||(x%4==0&&y%4==0)){ int a=0; V ds[3]={{.31f,.52f,.79f},{-.67f,.21f,.71f},{.13f,-.83f,.54f}}; for(auto e:ds) a+=wind(p,e)>0; if(a>=2) d=-d; } D[(size_t)(z*ny+y)*nx+x]=(signed char)max(-127.f,min(127.f,roundf((d-.0015f)*1000))); } } }); for(auto&t:T)t.join(); f=fopen(v[2],"wb"); fwrite(D.data(),1,D.size(),f); fclose(f); return 0; }
