// The only reused numerical routine is the memoryless edge root from 24A.
#include "../reduction/kernel.cpp"

namespace sweep {
constexpr int N=64, nodes=2*N, wave=2*nodes;
constexpr int width=wave+3, size=4*width;
enum Model { Reference, Live, Replay, LocalReplay };

inline int offset(int i,int center) {
    return (i+N+N/2-center)%N-N/2;
}

// Four independent copies for comparison. Reference supplies replay weights.
// Only Live/Reference are closed systems. No component labels inside a wave.
struct Graph {
    int u[3*N],v[3*N],location[3*N],count=0;
    bool local[3*N];
    Graph(int source,int receiver,bool cut) {
        for(int e=0;e<3*N;++e) {
            int k=e%N;
            int gap=(receiver-source+N)%N;
            if(cut && e>=N && (k==(source+gap/2)%N || k==(source+(N+gap)/2)%N)) continue;
            int i=e<N ? k : e-N;
            int j=e<N ? k+N : i-k+(k+1)%N;
            u[count]=i; v[count]=j;
            int a=offset(i,receiver);
            local[count]=std::abs(a)<=3 || std::abs(offset(j,receiver))<=3;
            // current integral slots: 0 internal, 1 entering left, 2 leaving right
            location[count]=e<N ? -1 : (a>=-3 && a<3 ? 0 : (a==-4 ? 1 : (a==3 ? 2 : -1)));
            count++;
        }
    }

    template<bool check,int models=4>
    void rhs(const double* x,double* dx,double* H,double& residual) const {
        std::fill_n(dx,models*width,0.);
        double reference[3*N];
        for(int m=0;m<models;m++) {
            const double *z=x+m*width;
            double *dz=dx+m*width;
            double energy=0.;
            for(int e=0;e<count;e++) {
                int i=u[e],j=v[e];
                double dr=z[i]-z[j], di=z[nodes+i]-z[nodes+j],s=dr*dr+di*di;
                double w,q=0;
                if(m==Replay || (m==LocalReplay && local[e])) w=reference[e];
                else {
                    double f;
                    q=root(6*s,f);
                    w=1-.5*f;
                    if(m==Reference) reference[e]=w;
                    residual=std::max(residual,std::abs(q/(1-f*f)-6*s));
                }
                dz[i]+=w*di; dz[j]-=w*di;
                dz[nodes+i]-=w*dr; dz[nodes+j]+=w*dr;
                if(location[e]>=0)
                    dz[wave+location[e]]+=2*w*(z[i]*z[nodes+j]-z[nodes+i]*z[j]);
                if constexpr(check) energy+=w*s+q*q/24;
            }
            if constexpr(check) H[m]=energy;
        }
    }
};

inline double density(const double *z,int j) {
    int i=(j+N)%N;
    double sum=0;
    for(int k=0;k<4;k++) sum+=z[i+k*N]*z[i+k*N];
    return sum;
}
} // namespace sweep

API int pairRun(int source,int receiver,int cut,int sub,const double* input,double* out,double* stats) {
    using namespace sweep;
    Graph graph(source,receiver,cut);
    double x[size]={},a[size],b[size],c[size],d[size],temp[size];
    double H[4],H0[4],M0[4];
    std::fill_n(stats,6,0.);
    for(int m=0;m<4;m++)
        std::copy_n(input+(m==0?0:wave),wave,x+m*width);
    double h=.25/sub;
    for(int n=0;n<=80*sub;n++) {
        graph.rhs<true>(x,a,H,stats[2]);
        for(int m=0;m<4;m++) {
            const double* z=x+m*width;
            double M=0;
            for(int j=0;j<wave;j++) M+=z[j]*z[j];
            if(!std::isfinite(M+H[m]+z[wave])) return 1;
            if(n==0) {
                M0[m]=M; H0[m]=H[m];
                if(m==Live) stats[3]=H[m];
                stats[4]=std::max(stats[4],std::abs(M-2));
                stats[5]=std::max(stats[5],std::abs(a[m*width+wave]-a[wave]));
            }
            stats[0]=std::max(stats[0],std::abs(M-M0[m]));
            if(m<=Live) stats[1]=std::max(stats[1],std::abs(H[m]-H0[m]));
            if(n%sub==0) {
                double A=0,B=0,moment=0;
                for(int l=-3;l<=3;l++){
                    double y=density(z,receiver+l);
                    A+=density(z,source+l);
                    B+=y; moment+=l*y;
                }
                *out++=z[wave]; *out++=z[wave+1]; *out++=z[wave+2];
                *out++=A; *out++=B; *out++=moment;
                *out++=a[m*width+wave];
            }
        }
        if(n==80*sub) break;
        for(int j=0;j<size;j++) temp[j]=x[j]+.5*h*a[j];
        graph.rhs<false>(temp,b,nullptr,stats[2]);
        for(int j=0;j<size;j++) temp[j]=x[j]+.5*h*b[j];
        graph.rhs<false>(temp,c,nullptr,stats[2]);
        for(int j=0;j<size;j++) temp[j]=x[j]+h*c[j];
        graph.rhs<false>(temp,d,nullptr,stats[2]);
        for(int j=0;j<size;j++) x[j]+=h/6*(a[j]+2*b[j]+2*c[j]+d[j]);
    }
    return 0;
}

API int form(int source,int receiver,int cut,int sub,const double* input,double* out,double* stats) {
    using namespace sweep;
    Graph graph(source,receiver,cut);
    double x[size]={},a[size],b[size],c[size],d[size],temp[size];
    double H[4],H0[4],M0[4];
    std::fill_n(stats,6,0.);
    for(int m=0;m<1;m++)
        std::copy_n(input+(m==0?0:wave),wave,x+m*width);
    double h=.5/sub;
    for(int n=0;n<=800*sub;n++) {
        graph.rhs<true,1>(x,a,H,stats[2]);
        for(int m=0;m<1;m++) {
            const double* z=x+m*width;
            double M=0;
            for(int j=0;j<wave;j++) M+=z[j]*z[j];
            if(!std::isfinite(M+H[m]+z[wave])) return 1;
            if(n==0) {
                M0[m]=M; H0[m]=H[m];
                if(m==Live) stats[3]=H[m];
                stats[4]=std::max(stats[4],std::abs(M-2));
                stats[5]=std::max(stats[5],std::abs(a[m*width+wave]-a[wave]));
            }
            stats[0]=std::max(stats[0],std::abs(M-M0[m]));
            if(m<=Live) stats[1]=std::max(stats[1],std::abs(H[m]-H0[m]));
            if(n%sub==0) { std::copy_n(z,wave,out); out+=wave; }
        }
        if(n==800*sub) break;
        for(int j=0;j<width;j++) temp[j]=x[j]+.5*h*a[j];
        graph.rhs<false,1>(temp,b,nullptr,stats[2]);
        for(int j=0;j<width;j++) temp[j]=x[j]+.5*h*b[j];
        graph.rhs<false,1>(temp,c,nullptr,stats[2]);
        for(int j=0;j<width;j++) temp[j]=x[j]+h*c[j];
        graph.rhs<false,1>(temp,d,nullptr,stats[2]);
        for(int j=0;j<width;j++) x[j]+=h/6*(a[j]+2*b[j]+2*c[j]+d[j]);
    }
    return 0;
}
