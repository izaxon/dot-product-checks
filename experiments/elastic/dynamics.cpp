// Event-driven R on simple cubic graphs. Build with C++17, assertions enabled.
#include <algorithm>
#include <array>
#include <atomic>
#include <cassert>
#include <chrono>
#include <cmath>
#include <complex>
#include <filesystem>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <numeric>
#include <string>
#include <stdexcept>
#include <thread>
#include <vector>
using namespace std;
using Z=complex<double>;
using Field=vector<Z>;
#ifdef HETERO
using Neighbours=vector<int>;
#else
using Neighbours=array<int,3>;
#endif
struct Path {
    int a=-1,b=-1,c=-1,d=-1;
    Path inverse()const{return {d,b,c,a};}
    bool same(const Path& p)const{return b==p.b && c==p.c && a==p.a && d==p.d;}
};
struct Graph {
    vector<Neighbours> g;
    explicit Graph(int n):g(n,Neighbours{-1,-1,-1}){}
    bool has(int i,int j)const{
#ifdef HETERO
        auto &q=g[i];return find(q.begin(),q.end(),j)!=q.end();
#else
        auto q=g[i];return q[0]==j || q[1]==j || q[2]==j;
#endif
    }
    void replace(int i,int old,int x){
        auto &q=g[i];auto it=find(q.begin(),q.end(),old);
        assert(it!=q.end() && !has(i,x) && i!=x);*it=x;
    }
    void add(int i,int j){replace(i,-1,j);replace(j,-1,i);}
    void change(Path p){
        auto [a,b,c,d]=p;
        replace(a,b,c);replace(b,a,d);replace(c,d,a);replace(d,c,b);
    }
    int common(int i,int j)const{
        int u=0;for(int a:g[i])u+=has(a,j);return u;
    }
    int gain(Path p)const{
        auto [a,b,c,d]=p;
        // The middle edge bc and possibly ad cannot form triangles with new edges.
        return common(a,c)+common(b,d)-2-2*has(a,d)-common(a,b)-common(c,d);
    }
    template<class Callback> void paths(Callback fn)const{
        for(int b=0;b<int(g.size());b++)for(int c:g[b])if(b<c){
            for(int a:g[b])if(a!=c && !has(c,a))
                for(int d:g[c])if(d!=b && !has(b,d)){
                    // A four-cycle has two witnesses for the same exchange.
                    if(min(a,d)<b && has(a,d))continue;
                    fn(Path{a,b,c,d});
                }
        }
    }
};
// Interpolate both w and F using their analytic derivatives. Norm M=1 implies s<=2.
constexpr int K=32768;
struct Pair {double w,F;};
struct Sample {double w,F,dw;};
Sample tab[2*K+2];
Sample direct(double s){
#ifdef DOT_LINEAR
    return {1.,s,0.};
#else
    double h=6*s,q=asinh(2*h)/2;
    for(int k=0;k<8;k++){double u=tanh(q),a=h*(1-u*u);q-=(q-a)/(1+2*a*u);}
    double u=tanh(q),w=1-.5*u;
    return {w,s*w+q*q/24,-3*(1-u*u)*(1-u*u)/(1+2*q*u)};
#endif
}
double cubic(double v0,double v1,double d0,double d1,double x){
    double a=v1-v0;
    return v0+x*(d0/K+x*((3*a-(2*d0+d1)/K)+x*((d0+d1)/K-2*a)));
}
Pair lookup(double s){
#ifdef DOT_LINEAR
    return {1.,s};
#else
    double x=s*K;int i=int(x);assert(i>=0 && i<=2*K);
    auto a=tab[i],b=tab[i+1];
    return {cubic(a.w,b.w,a.dw,b.dw,x-i),cubic(a.F,b.F,a.w,b.w,x-i)};
#endif
}
double inner(Z x,Z y){return x.real()*y.real()+x.imag()*y.imag();}
struct Stepper {
    int n;
    Graph G;
    Field z,y,k1,k2,k3,k4,tmp,endVel;
    Stepper(int n):n(n),G(n),z(n),y(n),k1(n),k2(n),k3(n),k4(n),tmp(n),endVel(n){}
#ifdef HETERO
    // Store y_i = sqrt(p_i) z_i. p=1 for D+ and p=3/d for normalized D+.
    vector<double> p;
    double rate(int i)const{return p[i];}
#else
    double rate(int)const{return 1.;}
#endif
    void rhs(const Field &x,Field &r)const{
        fill(r.begin(),r.end(),Z{});
        for(int i=0;i<n;i++)for(auto j:G.g[i])if(i<j){
            Z u=x[i]-x[j];Z v=Z(u.imag(),-u.real())*lookup(norm(u)).w;
            r[i]+=rate(i)*v;r[j]-=rate(j)*v;
        }
    }
    void trial(double h){
        // k1 is valid until an integration interval is accepted.
        for(int i=0;i<n;i++)tmp[i]=z[i]+(.5*h)*k1[i];rhs(tmp,k2);
        for(int i=0;i<n;i++)tmp[i]=z[i]+(.5*h)*k2[i];rhs(tmp,k3);
        for(int i=0;i<n;i++)tmp[i]=z[i]+h*k3[i];rhs(tmp,k4);
        for(int i=0;i<n;i++)y[i]=z[i]+(h/6)*(k1[i]+2.*(k2[i]+k3[i])+k4[i]);
    }
    struct Stats {double H=0,M=0;Z S={};};
    Stats stats()const{
        Stats r;
        for(int i=0;i<n;i++){
            r.M+=norm(z[i])/rate(i);r.S+=z[i]/rate(i);
            for(int j:G.g[i])if(i<j)r.H+=direct(norm(z[i]-z[j])).F;
        }
        return r;
    }
    static double delta(Path p,const Field& x){
        auto [a,b,c,d]=p;
#ifdef DOT_LINEAR
        return 2*inner(x[a]-x[d],x[b]-x[c]);
#else
        auto f=[&](int i,int j){return lookup(norm(x[i]-x[j])).F;};
        return (f(a,c)+f(b,d))-(f(a,b)+f(c,d));
#endif
    }
    static double slope(Path p,const Field& x,const Field& v){
        auto [a,b,c,d]=p;
        auto f=[&](int i,int j){Z u=x[i]-x[j];return 2*inner(u,v[i]-v[j])*lookup(norm(u)).w;};
        return (f(a,c)+f(b,d))-(f(a,b)+f(c,d));
    }
    double directDelta(Path p)const{
        auto [a,b,c,d]=p;
        auto f=[&](int i,int j){return direct(norm(z[i]-z[j])).F;};
        return (f(a,c)+f(b,d))-(f(a,b)+f(c,d));
    }
    // Interpolate the four field values to isolate candidate roots inside the trial.
    double dense(Path p,double h,double t)const{
        double A=t*t*(3-2*t),B=h*t*(1-t)*(1-t),C=-h*t*t*(1-t);
        auto at=[&](int i){return z[i]+A*(y[i]-z[i])+B*k1[i]+C*endVel[i];};
        Z a=at(p.a),b=at(p.b),c=at(p.c),d=at(p.d);
#ifdef DOT_LINEAR
        return 2*inner(a-d,b-c);
#else
        return (lookup(norm(a-c)).F+lookup(norm(b-d)).F)-(lookup(norm(a-b)).F+lookup(norm(c-d)).F);
#endif
    }
    struct Event {Path p;double frac=2;int sign=0;};
    Path previous;
    long long changes=0,steps=0,nearTies=0,turnbacks=0;
    double worst=0,smallest=1e30,speedMismatch=0;
    char rule='U';
    double kineticDelta(Path p,double h,double t)const{
        double A=t*t*(3-2*t),B=h*t*(1-t)*(1-t),C=-h*t*t*(1-t);
        auto at=[&](int i){return z[i]+A*(y[i]-z[i])+B*k1[i]+C*endVel[i];};
        auto flux=[&](int i,int j){Z u=at(i)-at(j);return lookup(norm(u)).w*u;};
        auto shift=[&](int i,int lost,int add){
            Z old{};for(int j:G.g[i])old+=flux(i,j);
            Z diff=flux(i,add)-flux(i,lost);
            return rate(i)*(2*inner(old,diff)+norm(diff));
        };
        auto [a,b,c,d]=p;
        return shift(a,b,c)+shift(b,a,d)+shift(c,d,a)+shift(d,c,b);
    }
    // P is the positive rule with a numerical dead band for equal-speed exchanges.
    bool allowed(Path p,int direction)const{
        if(rule=='-' || rule=='+' || rule=='P')return true;
        if(rule=='S')return direction<0;
        if(rule=='U')return true;
        if(rule=='T')return G.gain(p)>=0;
        if(rule=='I')return G.gain(p)>0;
        return false;
    }
    Event locate(double h){
        Event best;
        bool haveEnd=false;
        auto needEnd=[&](){if(!haveEnd){rhs(y,endVel);haveEnd=true;}};
        auto bracket=[&](Path p,double l,double r,double fl,double fr){
            if(l>=best.frac || fl==0 || (fl>0 ? fr>0 : fr<0))return;
            int sign=fl<0 ? 1 : -1;
            if(!allowed(p,sign))return;
            needEnd();
            for(int k=0;k<38;k++){
                double mid=(l+r)/2;
                double fm=dense(p,h,mid);
                if(fm*sign<0)l=mid;else r=mid;
            }
            double root=(l+r)*.5;
            if(rule=='-' || rule=='+' || rule=='P'){
                double deltaK=kineticDelta(p,h,root);
                if(rule=='-' ? deltaK>=0 : deltaK<=(rule=='P' ? 1e-10 : 0.))return;
            }
            if(abs(root-best.frac)*h<1e-11)nearTies++;
            if(root<best.frac)best={p,root,sign};
        };
        G.paths([&](Path p){
            double f=delta(p,z),g=delta(p,y);
            // After a swap the incoming surface is exactly zero in the new chart.
            // Look for a second crossing if the outgoing derivative points back.
            if(p.same(previous) || f==0){
                double d=slope(p,z,k1);
                if(d*g>=0 || d==0)return;
                needEnd();double t=.5;
                for(int k=0;k<30;k++,t*=.5){
                    double x=dense(p,h,t);
                    if(x*d>0){bracket(p,t,1,x,g);return;}
                }
                return;
            }
            if(f*g<=0){bracket(p,0,1,f,g);return;}
            // Equal endpoint signs can hide a grazing pair of crossings.
            // Probe a cubic stationary point if both values are close to zero.
            if(min(abs(f),abs(g))>128*h*h/n)return;
            double df=slope(p,z,k1)*h;
            if(df*f>=0)return;
            needEnd();double dg=slope(p,y,endVel)*h;
            if(dg*f<=0)return;
            double a=3*(df+dg-2*(g-f)),b=2*(3*(g-f)-2*df-dg);
            double disc=b*b-4*a*df;
            if(disc<=0)return;
            double t=-2*df/(b+copysign(sqrt(disc),f));
            if(!(t>0 && t<1))return;
            double value=dense(p,h,t);
            if(value*f<0){bracket(p,0,t,f,value);bracket(p,t,1,value,g);}
        });
        return best;
    }
    // Refine the time against a fresh RK4 trial, not only the dense interpolation.
    double advance(double h,ofstream *log,double time){
        rhs(z,k1);trial(h);steps++;
        auto event=rule=='R'?Event{}:locate(h);
        if(event.frac>1){z.swap(y);previous=Path{};return h;}
        Path p=event.p;double dt=h*event.frac;
        for(int it=0;it<6;it++){
            trial(dt);rhs(y,endVel);
            double f=delta(p,y),d=slope(p,y,endVel);
            if(abs(f)<2e-15 && d*event.sign>0)break;
            double update=dt-f/d;
            if(it==5 || !(update>1e-13 && update<=h+1e-12)){
                assert(h>1e-10);
                return advance(h*.5,log,time);
            }
            dt=min(h,update);
        }
        assert(dt>0 && dt<=h);
        // Check the speed comparison with the refined state too.
        if(rule=='-' || rule=='+' || rule=='P'){
            double dg=kineticDelta(p,dt,1);
            if(rule=='-' ? dg>=0 : dg<=(rule=='P' ? 1e-10 : 0.)){
                assert(h>1e-10);
                return advance(h*.5,log,time);
            }
        }
        z.swap(y);
        double jump=abs(directDelta(p)),before=slope(p,z,endVel);
        if(p.same(previous))turnbacks++;
        int tri=G.gain(p);
        G.change(p);previous=p.inverse();
        rhs(z,endVel);
        double after=-slope(previous,z,endVel);
        speedMismatch=max(speedMismatch,abs(before-after));
        worst=max(worst,jump);smallest=min(smallest,abs(before));
        changes++;
        assert(jump<1e-10 && changes<100000000);
        if(log)*log<<time+dt<<' '<<p.a<<' '<<p.b<<' '<<p.c<<' '<<p.d<<' '<<tri<<' '<<jump<<' '<<before<<'\n';
        return dt;
    }
};

struct Job {
    string name,input;
    char rule;
    double h,interval;
    int count,events;
    long long budget=0;
};
void solve(const Job& job){
    auto start=chrono::steady_clock::now();
    ifstream in(job.input);int n;in>>n;assert(in && n>3 && n%2==0);
    Stepper s(n);
    s.rule=job.rule;
    for(Z& a:s.z){double x,y;in>>x>>y;a={x,y};}
#ifdef HETERO
    int normalized;in>>normalized;
    for(int i=0;i<n;++i){
        int degree;in>>degree;assert(degree>=2 && degree<=4);
        s.G.g[i].assign(degree,-1);
        s.p.push_back(normalized?3./degree:1.);
        s.z[i]*=sqrt(s.rate(i));
    }
#endif
    for(int k=0;k<3*n/2;k++){int i,j;in>>i>>j;s.G.add(i,j);}
    assert(in);for(auto q:s.G.g)for(int j:q)assert(j>=0);
    ofstream samples(job.name+".bin",ios::binary);
    ofstream out(job.name+".txt");out<<setprecision(17);
    ofstream log;if(job.events){log.open(job.name+".events");log<<setprecision(17);}
    assert(samples && out && (!job.events || log));
    static_assert(sizeof(Z)==2*sizeof(double));
#ifndef HETERO
    static_assert(sizeof(Neighbours)==12);
#endif
    auto initial=s.stats();
    double time=0;
    ofstream trace;
    if(job.events==2){
#ifdef HETERO
        throw std::invalid_argument("full event capture requires fixed cubic degree");
#endif
        trace.open(job.name+".states",ios::binary);assert(trace);}
    bool hit=false;
    for(int frame=0;frame<=job.count;frame++){
        double target=frame*job.interval;
        while(time<target-2e-14*max(1.,target)){
            double dt=s.advance(min(job.h,target-time),job.events?&log:nullptr,time);
            assert(time+dt>time);time+=dt;
            if(job.events==2 && s.previous.a>=0){
                trace.write((char*)s.z.data(),n*sizeof(Z));
                trace.write((char*)s.G.g.data(),n*sizeof(Neighbours));
            }
            if(job.budget && s.changes>=job.budget){
                ofstream cut(job.name+".limit");cut<<setprecision(17)<<time<<" "<<s.changes<<" "<<s.worst<<"\n";
                hit=true;break;
            }
        }
        if(hit)break;
        time=target;
        auto r=s.stats();
        out<<frame<<' '<<s.changes<<' '<<s.steps<<' '<<abs(r.H-initial.H)/max(1.,initial.H)
           <<' '<<abs(r.M-initial.M)<<' '<<abs(r.S-initial.S)<<' '<<s.worst<<' '<<s.speedMismatch
           <<' '<<s.nearTies<<' '<<s.turnbacks<<' '<<s.smallest<<'\n';
#ifdef HETERO
        for(int i=0;i<n;i++)s.tmp[i]=s.z[i]/sqrt(s.rate(i));
        vector<int> packed(n*4,-1);
        for(int i=0;i<n;i++)copy(s.G.g[i].begin(),s.G.g[i].end(),packed.begin()+i*4);
        samples.write((char*)s.tmp.data(),n*sizeof(Z));
        samples.write((char*)packed.data(),n*4*sizeof(int));
#else
        samples.write((char*)s.z.data(),n*sizeof(Z));
        samples.write((char*)s.G.g.data(),n*sizeof(Neighbours));
#endif
    }
    assert(samples.good() && out.good());
    double elapsed=chrono::duration<double>(chrono::steady_clock::now()-start).count();
    out.close();samples.close();if(job.events)log.close();
    static atomic<int> done{0};
    string line=to_string(++done)+" "+job.name+" events="+to_string(s.changes)+" seconds="+to_string(elapsed);
    cout<<line<<endl;
}
int main(int argc,char **argv){
    if(argc<2){cerr<<"dynamics manifest.txt [threads]\n";return 1;}
    for(int i=0;i<2*K+2;i++)tab[i]=direct(double(i)/K);
    int threads=argc>2?stoi(argv[2]):8;
    ifstream f(argv[1]);Job j;vector<Job> jobs;
    while(f>>j.name>>j.input>>j.rule>>j.h>>j.interval>>j.count>>j.events>>j.budget)jobs.push_back(j);
    assert(!jobs.empty() && f.eof());
    atomic<int> next{0};vector<thread> pool;
    for(int i=0;i<threads;i++)pool.emplace_back([&]{
        while(true){int k=next++;if(k>=int(jobs.size()))break;solve(jobs[k]);}
    });
    for(auto &t:pool)t.join();
}
