// R on 32 or 64 sites. Build with a C++17 compiler. Run in this directory.
#include <array>
#include <cmath>
#include <vector>
#include <fstream>
#include <iostream>
#include <atomic>
#include <thread>
#include <cassert>
#include <string>
using namespace std;
#ifdef ABLATION
constexpr int N=64, countJobs=48;
string prefix="ab";
#else
constexpr int N=32, countJobs=40;
const string prefix="wave";
#endif
constexpr int K=65536;
struct Z {double x,y;};
Z operator+(Z a,Z b){return {a.x+b.x,a.y+b.y};}
Z operator-(Z a,Z b){return {a.x-b.x,a.y-b.y};}
Z operator*(Z a,double b){return {a.x*b,a.y*b};}
double sq(Z a){return a.x*a.x+a.y*a.y;}
using V=array<Z,N>;
struct Edge{int i,j;};
struct Job{int id; V start; vector<Edge> edges;};
double lut[2*K+4];
double direct(double s){
    double h=6*s,q=asinh(2*h)/2;
    for(int k=0;k<8;++k){double t=tanh(q),a=h*(1-t*t);q-=(q-a)/(1+2*a*t);}
    return 1-.5*tanh(q);
}
double weight(double s){
    double a=K*s;
    int i=int(a)+1;
    assert(i>=1 && i<=2*K+1);
    double t=a-(i-1);
    // Cubic interpolation through four consecutive samples including w(-s)=2-w(s).
    const double *p=lut+i;
    return p[0]+t*((p[1]-p[0])+(t-1)*((p[1]-2*p[0]+p[-1])/2+
        (t+1)*(p[2]-3*p[1]+3*p[0]-p[-1])/6));
}
V shift(const V &v,const V &k,double h){
    V t;for(int i=0;i<N;i++)t[i]=v[i]+k[i]*h;return t;
}
void solve(const Job& g,int level){
    bool dense=g.edges.size()==496;
    V v=g.start; Z mean{};
    double shiftW=dense?.85:0;
    if(dense){
        for(Z a:v)mean=mean+a*(1./N);
        for(Z &a:v)a=a-mean;
    }
    // Complete graph only: remove the conserved mean and a common phase
    // of the mean-zero field. Restore both before observing intensities.
    auto rhs=[&](const V& v){
        V out{};
        for(auto e:g.edges){
            Z a=v[e.i]-v[e.j];
            double w=weight(sq(a))-shiftW;
            Z f={a.y*w,-a.x*w};
            out[e.i]=out[e.i]+f;
            out[e.j]=out[e.j]-f;
        }
        return out;
    };
    int steps=(50<<level)*(dense?2:1);
    double h=.5/steps;
    ofstream f(prefix+to_string(g.id)+string(1,"cfx"[level])+".bin",ios::binary);
    static_assert(sizeof(V)==N*2*sizeof(double));
    for(int frame=0;frame<=800;frame++){
        V sample=v;
        if(dense){
            double t=-N*shiftW*(.5*frame);
            for(Z &a:sample)a=mean+Z{a.x*cos(t)-a.y*sin(t),a.x*sin(t)+a.y*cos(t)};
        }
        f.write((char*)&sample,sizeof(V));
        if(frame==800)break;
        for(int s=0;s<steps;s++){
            auto a=rhs(v),b=rhs(shift(v,a,h*.5)),c=rhs(shift(v,b,h*.5)),d=rhs(shift(v,c,h));
            for(int i=0;i<N;i++)v[i]=v[i]+(a[i]+(b[i]+c[i])*2+d[i])*(h/6);
        }
    }
    assert(f.good());
}
int main(int argc,char **argv){
#ifdef ABLATION
    if(argc>1 && string(argv[1])=="matched")prefix="match";
#endif
    for(int i=-1;i<=2*K+2;i++)lut[i+1]=direct(double(i)/K);
    double err=0;
    for(int i=0;i<200001;i++){
        double s=2.*i/200001;err=max(err,abs(direct(s)-weight(s)));
    }
    cout<<"interpolation spot check "<<err<<endl;assert(err<1e-13);
    ifstream f(N==32?"jobs.txt":prefix+"jobs.txt");int id,m;vector<Job> jobs;
    while(f>>id>>m){
        Job g;g.id=id;
        for(auto &z:g.start){double t;f>>t;z={cos(t)/sqrt(N),sin(t)/sqrt(N)};}
        for(int i=0;i<m;i++){Edge e;f>>e.i>>e.j;g.edges.push_back(e);}
        assert(f);jobs.push_back(g);
    }
    assert(prefix=="match" ? !jobs.empty() && jobs.size()<=16 : jobs.size()==countJobs);
    int levels=prefix=="ab"?3:2, startLevel=prefix=="match"?1:0;
    atomic<int> cur{0};vector<thread> workers;
    for(int j=0;j<8;j++)workers.emplace_back([&]{
        while(true){int i=cur++;if(i>=int(levels*jobs.size()))return;solve(jobs[i/levels],startLevel+i%levels);}
    });
    for(auto &t:workers)t.join();
}
