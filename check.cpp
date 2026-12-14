#include <algorithm>
#include <array>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
#include <random>
#include <stdexcept>
using ld=long double;
const ld pi=acosl(-1);
struct Result { ld w, e2; };
Result formula(ld R,ld h,ld eps,ld a,ld b) {
  ld D=hypotl(R,h), U=powl(D*eps/(R*sinl(a/2)*sinl(b/2)),2);
  ld V=2*D*eps/(tanl(a/2)*tanl(b/2));
  ld W=h*h+eps*eps-U-V;
  return {W,W<0?INFINITY:U+powl(h-sqrtl(W),2)};
}
template<class F> ld minimize(ld a,ld b,F f) {
  for(int i=0;i<120;++i) {ld u=(2*a+b)/3,v=(a+2*b)/3;
    if(f(u)<=f(v)) b=v; else a=u;}
  return (a+b)/2;
}
Result oracle(ld R,ld h,ld eps,const std::array<ld,4>& t) {
  Result out{INFINITY,0};
  for(int i=0;i<2;++i)for(int j=i+1;j<3;++j)for(int k=j+1;k<4;++k) {
    ld x1=R*cosl(t[i]),y1=R*sinl(t[i]),ux=R*cosl(t[j])-x1,uy=R*sinl(t[j])-y1;
    ld vx=R*cosl(t[k])-x1,vy=R*sinl(t[k])-y1,d=ux*vy-uy*vx;
    for(int signs=0;signs<8;++signs) {
      ld delta[3];for(int l=0;l<3;++l)delta[l]=eps*eps+2*hypotl(h,R)*eps*((signs&(1<<l))?1:-1);
      ld B=(delta[0]-delta[1])/2,C=(delta[0]-delta[2])/2;
      ld x=(B*vy-uy*C)/d,y=(ux*C-B*vx)/d;
      ld W=h*h+delta[0]+2*(x*x1+y*y1)-x*x-y*y;
      out.w=std::min(out.w,W); if(W>=0)out.e2=std::max(out.e2,x*x+y*y+powl(h-sqrtl(W),2));
    }
  }
  if(out.w<0)out.e2=INFINITY;
  return out;
}
int main() {
  std::mt19937_64 g(9501);
  std::uniform_real_distribution<ld> angle(.03L,pi-.03L);
  int deg=0;
  for(int i=0;i<10000;++i) {
    ld x=angle(g),y=angle(g);if(y<x)std::swap(x,y);
    if(y-x<.02L){++deg;continue;}
    ld eps=i%2?.025L:.2L;
    auto a=oracle(4,3,eps,{0,x,y,pi});
    auto p=formula(4,3,eps,std::min(x,pi-y),y-x);
    if(fabsl(a.w-p.w)>1e-9L*(1+fabsl(a.w)) || (a.w>=0 && fabsl(a.e2-p.e2)>1e-9L)) throw std::runtime_error("oracle mismatch");
  }
  auto calc=[](ld t){return formula(4,3,.025L,acosl(1/t),pi-2*acosl(1/t));};
  ld hi=minimize(1.000001L,1.5L,[&](ld t){return -calc(t).w;});
  ld er=minimize(hi,1.5L,[&](ld t){return calc(t).e2;});
  std::cout<<std::fixed<<std::setprecision(9)<<"oracle placements checked: "<<10000-deg<<"\n";
  for(auto z:std::array<ld,3>{2,hi,er}) {auto r=calc(z);std::cout<<"x_deg "<<acosl(1/z)*180/pi<<"  W "<<r.w<<"  E "<<sqrtl(r.e2)<<"\n";}
}
