// 24B: reuse only the scalar equilibrium solver and API macros from 24A.
// Evolve all 64 nodes. Each copy stores real/imag, integrated current,
// then 96 coordinates and momenta only for the dynamic model.
#include "../reduction/kernel.cpp"

enum Model { R, De, Frozen, Replay };
constexpr int copies=5;

template<int mode>
static double derivatives(const int *edge,const double *q0,const double *x,double *y,
                          double *energy) {
    constexpr int n=mode==De?321:129;
    std::fill_n(y,n*copies,0.);
    double wref[96], maxResidual=0.;
    for(int m=0;m<copies;m++) {
        const double* z=x+n*m;
        double *dz=y+n*m;
        double H=0;
        for(int e=0;e<96;e++) {
            const int i=edge[2*e], j=edge[2*e+1];
            double u=z[i]-z[j], v=z[i+64]-z[j+64];
            double s=u*u+v*v, q=0., p=0., f=0., w=0.;
            if constexpr(mode==De) {
                q=z[129+e]; p=z[225+e]; f=std::tanh(q);
                dz[129+e]=2*p;
                dz[225+e]=2*(6*s*(1-f*f)-q);
                w=1-.5*f;
            } else if constexpr(mode==Frozen) {
                w=q0[e]; // precomputed static weights
            } else {
                if(mode==R || m==0) {
                    q=root(6*s,f);
                    w=1-.5*f;
                    if(mode==Replay) wref[e]=w;
                    maxResidual=std::max(maxResidual,std::abs(q/(1-f*f)-6*s));
                } else w=wref[e];
            }
            dz[i]+=w*v; dz[j]-=w*v;
            dz[64+i]-=w*u; dz[64+j]+=w*u;
            if(e>=32) dz[128]+=2*w*(z[i]*z[64+j]-z[64+i]*z[j]);
            if(energy) H+=w*s+(q*q+p*p)/24;
        }
        if(energy) energy[m]=H;
    }
    return maxResidual;
}

template<int mode>
static int integrateFive(const int* edges,const double* z,const double* q,
                         int sub,double* out,double* stats) {
    constexpr int n=mode==De?321:129, size=copies*n;
    double x[size]={},a[size],b[size],c[size],d[size],tmp[size],fixed[96];
    double H[copies],H0[copies],M0[copies];
    std::fill_n(stats,3,0.);
    for(int e=0;e<96;e++) fixed[e]=1-.5*std::tanh(q[e]);
    for(int m=0;m<copies;m++) {
        std::copy_n(z+m*128,128,x+m*n);
        if(mode==De) std::copy_n(q,96,x+m*n+129);
    }
    double h=.25/sub;
    auto rhs=[&](const double* u,double* v,double* energies) {
        stats[2]=std::max(stats[2],derivatives<mode>(edges,fixed,u,v,energies));
    };
    for(int k=0;k<=80*sub;k++) {
        rhs(x,a,H);
        for(int m=0;m<copies;m++) {
            const double *u=x+m*n;
            double M=0;
            for(int i=0;i<128;i++) M+=u[i]*u[i];
            if(!std::isfinite(M+H[m]+u[128])) return 1;
            if(!k) {H0[m]=H[m]; M0[m]=M;}
            stats[0]=std::max(stats[0],std::abs(M-M0[m]));
            if(mode!=Replay)
                stats[1]=std::max(stats[1],std::abs(H[m]-H0[m])/std::max(1.,std::abs(H0[m])));
            if(k%sub==0) {
                for(int j=0;j<32;j++)
                    out[j]=u[j]*u[j]+u[32+j]*u[32+j]+u[64+j]*u[64+j]+u[96+j]*u[96+j];
                out[32]=u[128]; out[33]=a[m*n+128];
                out+=34;
            }
        }
        if(k==80*sub) break;
        for(int i=0;i<size;i++) tmp[i]=x[i]+h*.5*a[i];
        rhs(tmp,b,nullptr);
        for(int i=0;i<size;i++) tmp[i]=x[i]+h*.5*b[i];
        rhs(tmp,c,nullptr);
        for(int i=0;i<size;i++) tmp[i]=x[i]+h*c[i];
        rhs(tmp,d,nullptr);
        for(int i=0;i<size;i++) x[i]+=h/6*(a[i]+2*b[i]+2*c[i]+d[i]);
    }
    return 0;
}

API int impulse(int kind,const int* e,const double* z,const double* q,int sub,
                double* out,double* stats) {
    switch(kind) {
    case R: return integrateFive<R>(e,z,q,sub,out,stats);
    case De: return integrateFive<De>(e,z,q,sub,out,stats);
    case Frozen: return integrateFive<Frozen>(e,z,q,sub,out,stats);
    case Replay: return integrateFive<Replay>(e,z,q,sub,out,stats);
    default: return 2;
    }
}
