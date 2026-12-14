#include <algorithm>
#include <cmath>
#include <iostream>
#include <iomanip>
#include <random>
#include <stdexcept>
#include <vector>
using D=long double;
const D pi=acosl(-1);
struct Stat {D w=INFINITY,e2=0;};
D R=4,h=3,e=.025L;
void add(Stat& s,D p2,D q){
 D w=h*h+q-p2;
 s.w=std::min(s.w,w);
 if(w>=0)s.e2=std::max(s.e2,p2+powl(h-sqrtl(w),2));
}
void add_pair(Stat& s,D a,D b){
 D k=hypotl(R,h)*e;
 D u=powl(k/(R*sinl(a/2)*sinl(b/2)),2),v=2*k*fabsl(1/(tanl(a/2)*tanl(b/2)));
 add(s,u,e*e-v);
 // Also evaluate the other sign, so this code stays correct without assuming domination.
 add(s,u,e*e+v);
}
Stat cyclic(const std::vector<D>& x,bool path){
 const auto n=x.size(); std::vector<D> g;
 for(size_t i=0;i<n;++i)g.push_back((i+1<n?x[i+1]:x[0]+2*pi)-x[i]);
 auto k=std::distance(g.begin(),std::max_element(g.begin(),g.end()));
 Stat s; add(s,0,e*e-2*hypotl(R,h)*e);add(s,0,e*e+2*hypotl(R,h)*e);
 for(size_t i=0;i<n;++i)if(!path || (i!=size_t(k)&&(i+1)%n!=size_t(k)))
    add_pair(s,g[i],g[(i+1)%n]);
 return s;
}
Stat direct(const std::vector<D>& x){
 using std::cos;using std::sin;
 auto n=x.size();Stat s;
 for(size_t i=0;i<n;++i)for(size_t j=i+1;j<n;++j)for(size_t k=j+1;k<n;++k){
  D ax=R*cos(x[i]),ay=R*sin(x[i]),bx=R*cos(x[j])-ax,by=R*sin(x[j])-ay;
  D cx=R*cos(x[k])-ax,cy=R*sin(x[k])-ay,det=bx*cy-by*cx;
  for(unsigned v=0;v<8;++v){
   D delta[3];for(unsigned a=0;a<3;++a)delta[a]=e*e+2*hypotl(h,R)*e*((v&(1<<a))?1:-1);
   D B=(delta[0]-delta[1])/2,C=(delta[0]-delta[2])/2;
   D p=(B*cy-C*by)/det,q=(bx*C-cx*B)/det;
   add(s,p*p+q*q,delta[0]+2*(ax*p+ay*q));
  }
 }
 return s;
}
void assert_eq(Stat a,Stat b){
 auto near=[](D x,D y){return fabsl(x-y)<1e-7L*(1+fabsl(x));};
 if(!near(a.w,b.w)||(a.w>1e-7L&&!near(a.e2,b.e2)))throw std::runtime_error("reduction mismatch");
}
std::vector<D> dominating(const std::vector<D>& x,D omega) {
 const auto n=x.size();std::vector<D>g;
 for(size_t i=0;i<n;++i)g.push_back((i+1<n?x[i+1]:x[0]+2*pi)-x[i]);
 auto k=std::distance(g.begin(),std::max_element(g.begin(),g.end()));
 D largest=g[k], L=2*pi-omega,cap=2*pi/n;
 std::vector<D> out{0};
 if(L<=cap+1e-14L){
  for(size_t i=1;i<n;++i)out.push_back(i*cap);
  return out;
 }
 D u=omega/(n-1),v=u;
 if(n%2==0){
  bool found=false;
  D m=n/2,budget=2*pi-largest;
  for(size_t i=0;i+2<n;++i){
   D a=g[(k+1+i)%n],b=g[(k+2+i)%n];
   if(i%2)std::swap(a,b);
   if(m*a+(m-1)*b>budget+1e-14L)continue;
   if(b<a)std::swap(a,b);
   if(b>v&&b<=L){v=b;u=(omega-(m-1)*v)/m;}
   else if(b>L){v=L;u=2*pi/m-L;}
   found=true;break;
  }
  if(!found)throw std::runtime_error("weighted witness missing");
 }
 for(size_t j=1;j<n;++j)out.push_back(out.back()+(j%2?u:v));
 if(out.back()>omega+1e-10L)throw std::runtime_error("design exceeds allowed arc");
 return out;
}
void assert_dominating(Stat orig,Stat repl){
 D wt=1e-7L*(1+fabsl(orig.w)), et=1e-7L*(1+fabsl(orig.e2));
 if(repl.w<orig.w-wt||(orig.w>wt&&repl.e2>orig.e2+et))
   throw std::runtime_error("constructive comparison mismatch");
}
int main(){
 std::mt19937_64 rng(614279);auto choose=[&](){return D(rng()>>11)/9007199254740992.L;};
 size_t count=0,wide=0,n3=0,feasible=0;
 for(unsigned i=0;i<6000;++i){
  size_t n=3+rng()%10;D span=pi*(.3L+1.69L*choose());std::vector<D>x{0,span};
  for(size_t j=2;j<n;++j)x.push_back(span*choose());
  std::sort(x.begin(),x.end());
  if(std::adjacent_find(x.begin(),x.end(),[](D a,D b){return b-a<1e-4L;})!=x.end())continue;
  e=i%2?.025L:.2L;auto a=direct(x);
  assert_eq(a,cyclic(x,false));if(n>=4)assert_eq(a,cyclic(x,true));
  ++count;feasible+=a.w>=0;n3+=n==3;
  D largest=2*pi-span;for(size_t k=1;k<n;++k)largest=std::max(largest,x[k]-x[k-1]);
  wide+=largest<pi;
  auto omega=2*pi-largest;
  auto greater=2*pi-(largest+2*pi/n)/2;
  for(D t:{omega,greater})assert_dominating(a,direct(dominating(x,t)));
 }
 std::cout<<"layouts "<<count<<", genuinely beyond a semicircle "<<wide<<", N=3 "<<n3<<", feasible "<<feasible<<"\n";
 std::cout<<"Constructive dominance comparisons using the direct oracle: "<<count*2<<"\n";
 std::cout<<std::fixed<<std::setprecision(8);
 e=.025L;
 for(D degrees:{179,180,210,269,270,271}){
  D span=degrees*pi/180,L=2*pi-span,bestw=-INFINITY,beste=INFINITY,xw=0,xe=0;
  if(degrees>=270) {
   auto out=direct({0,pi/2,pi,3*pi/2});assert_eq(out,cyclic({0,pi/2,pi,3*pi/2},true));
   bestw=out.w;beste=out.e2;xw=xe=pi/2;
  } else {
   D low=std::max(D(.0001),pi-L),high=span/3;
   for(int i=0;i<=10000;++i){
    D u=low+(high-low)*i/10000,v=span-2*u;Stat s;add_pair(s,u,v);
    if(s.w>bestw){bestw=s.w;xw=u;}
    if(s.w>=0&&s.e2<beste){beste=s.e2;xe=u;}
   }
   for(D u:{xw,xe})assert_eq(direct({0,u,span-u,span}),cyclic({0,u,span-u,span},true));
  }
  std::cout<<"arc "<<degrees<<" deg, best W "<<bestw<<" at outer gap "<<xw*180/pi
           <<", best E "<<sqrtl(beste)<<" at outer gap "<<xe*180/pi<<" (grid for short arcs)\n";
 }
}
