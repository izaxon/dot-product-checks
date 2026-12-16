// Full 64-node graph. State layout: real, imaginary, then q,p if dynamic.
#include <algorithm>
#include <cmath>
#include <limits>
#ifdef _WIN32
#define API extern "C" __declspec(dllexport)
#else
#define API extern "C"
#endif

// Solve q cosh(q)^2=h. Use the fixed-point residual divided by sech^2.
static inline double root(double h, double &f) {
    if (h==0) { f=0; return 0; }
    double lo=0, hi=h, q=h<.6 ? h/(1+h*h) : .5*std::asinh(2*h);
    for(int k=0;k<64;++k) {
        f=std::tanh(q);
        double b=1-f*f, t=h*b, r=q-t;
        if(std::abs(r)<=1.e-14*b) return q;
        if(r>0) hi=q; else lo=q;
        q-=r/(1+2*t*f);
        if(q<=lo || q>=hi) q=.5*(lo+hi);
    }
    return f=std::numeric_limits<double>::quiet_NaN();
}

// 0: linear, 1: independent oscillators, 2: static elimination.
template<int kind, bool measure>
static inline double field(const int *edges,const double *x,double *y) {
    std::fill_n(y,128,0.);
    double H=0;
    for(int e=0;e<96;++e) {
        int i=edges[2*e], j=edges[2*e+1];
        double u=x[i]-x[j], v=x[64+i]-x[64+j], s=u*u+v*v;
        double q=0,p=0,f=0;
        if constexpr(kind==1) {
            q=x[128+e]; p=x[224+e]; f=std::tanh(q);
            y[128+e]=2*p;
            y[224+e]=2*(6*s*(1-f*f)-q);
        }
        if constexpr(kind==2) q=root(6*s,f);
        double w=1-.5*f;
        y[i]+=w*v; y[j]-=w*v;
        y[i+64]-=w*u; y[j+64]+=w*u;
        if constexpr(measure) H+=w*s+(q*q+p*p)/24;
    }
    return H;
}

template<int kind>
static int evolve(const int *edges,double *x,double h,int sub,int frames,double *out,
                  double *stats,double *initial) {
    constexpr int n=kind==1?320:128;
    double a[n],b[n],c[n],d[n],tmp[n],H0=0,M0=0;
    stats[0]=stats[1]=0;
    for(int k=0;k<=frames*sub;k++) {
        double H=field<kind,true>(edges,x,a), M=0;
        for(int i=0;i<128;i++) M+=x[i]*x[i];
        if(!std::isfinite(H+M)) return 1;
        if(k==0) {
            stats[2]=H0=H; M0=M;
            std::copy_n(a,n,initial);
        }
        stats[0]=std::max(stats[0],std::abs(M-M0));
        stats[1]=std::max(stats[1],std::abs(H-H0)/std::max(1.,std::abs(H0)));
        if(k%sub==0) {
            std::copy_n(x,128,out); out+=128;
            if(k==frames*sub) break;
        }
        for(int i=0;i<n;++i) tmp[i]=x[i]+h*.5*a[i];
        field<kind,false>(edges,tmp,b);
        for(int i=0;i<n;++i) tmp[i]=x[i]+h*.5*b[i];
        field<kind,false>(edges,tmp,c);
        for(int i=0;i<n;++i) tmp[i]=x[i]+h*c[i];
        field<kind,false>(edges,tmp,d);
        for(int i=0;i<n;++i) x[i]+=h/6*(a[i]+2*b[i]+2*c[i]+d[i]);
    }
    return 0;
}
API int solve(int kind,const int *e,double *x,double h,int sub,int count,
              double *out,double *stats,double *initial) {
    if(kind==0) return evolve<0>(e,x,h,sub,count,out,stats,initial);
    if(kind==1) return evolve<1>(e,x,h,sub,count,out,stats,initial);
    return evolve<2>(e,x,h,sub,count,out,stats,initial);
}
