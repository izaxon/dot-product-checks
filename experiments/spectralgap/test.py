"""25Z. Exact antisymmetric reduction of 24A, on arbitrary base graphs."""
import sys,json
from pathlib import Path
import numpy as np
import networkx as nx
HERE=Path(__file__).parent
sys.path.insert(0,str(HERE.parent/"bridgefield"))
from field import weights,step,longest
import csv

def save(name,rows):
    with (HERE/name).open("w",newline="") as f:
        out=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator="\n")
        out.writeheader();out.writerows(rows)

def graphs():
    data=[]
    for d in [2,3,4,6]:
        for seed in range(250901,250909):
            if d==2:g=nx.cycle_graph(32)
            else:
                j=seed
                while True:
                    g=nx.random_regular_graph(d,32,seed=j)
                    if nx.is_connected(g):break
                    j+=10000
            data.append(dict(degree=d,seed=seed,edges=sorted(sorted(e) for e in g.edges())))
    return data

def F(s):
    w,q=weights(s)
    return w*s+q*q/24

def slope(s):
    w,q=weights(s)
    return 3*(1-np.tanh(q)**2)**2/(1+2*q*np.tanh(q))

a=.125
s0=4*a*a
freq=2*weights(s0)[0]
crit=4*s0*slope(s0)
def barrier(gap,u,H):
    # Bound |u_i| by a+sqrt(D); the mean magnitude is sqrt(a*a-D/32).
    D0=float(np.sum(abs(u-u.mean())**2))
    b=np.geomspace(1e-8,.1,1500)
    mean=np.sqrt(a*a-b/32)
    top=a+np.sqrt(b)
    low=np.maximum(mean-np.sqrt(b),0)
    curvature=slope(4*low**2)
    lower=2*gap*weights(2*b)[0]*b-8*curvature*(top+a)**2*b
    margin=lower-(H-32*F(s0))
    bound=2*(a*np.sqrt(7)+np.sqrt(b))**2
    i=int(np.argmax(np.where((b>D0)&(bound<.5),margin,-np.inf)))
    return dict(D0=D0,level=b[i],margin=margin[i],bound=bound[i],
                certified=int(margin[i]>1e-8 and b[i]>D0 and bound[i]<.5))

class Batch:
    def __init__(self,gs):
        self.gs=gs
        self.i,self.j=np.array([(k*32+i,k*32+j) for k,g in enumerate(gs) for i,j in g["edges"]]).T
        self.k=self.i//32
        self.gaps=[];self.axes=[]
        for g in gs:
            i,j=np.array(g["edges"]).T
            D=np.eye(32)[i]-np.eye(32)[j]
            eig,V=np.linalg.eigh(D.T@D)
            self.gaps.append(eig[1]);self.axes.append(V[:,1])
        self.gaps=np.array(self.gaps);self.axes=np.array(self.axes)
        self.initial=np.stack([a*np.exp(.01j*np.random.default_rng(g["seed"]).normal(size=32)) for g in gs])
    def energy(self,u):
        D=u.ravel()[self.i]-u.ravel()[self.j]
        return 2*np.bincount(self.k,F(abs(D)**2))+np.sum(F(4*abs(u)**2),axis=1)
    def deriv(self,u):
        z=u.ravel();D=z[self.i]-z[self.j]
        w,_=weights(np.concatenate((abs(D)**2,4*abs(z)**2)))
        flow=w[:len(D)]*D
        def scatter(x):
            return np.bincount(self.i,x,minlength=z.size)-np.bincount(self.j,x,minlength=z.size)
        return (-1j*(2*w[len(D):]*z+scatter(flow.real)+1j*scatter(flow.imag))).reshape(u.shape)
    def spectrum(self):
        eps=1e-7
        u=a*np.exp(1j*eps*self.axes)
        g=self.gaps
        r=np.sqrt((g*(crit-g)).astype(complex))
        errors=[]
        for j in range(25):
            t=j*.5
            projected=np.sum((u*np.exp(1j*freq*t)/a-1).real*self.axes,axis=1)/eps
            theory=(g*np.sinh(t*r)/r).real
            errors.append(abs(projected-theory))
            if j<24:
                for _ in range(100):u=step(u,.005,self.deriv)
        h=self.energy(self.initial)
        return [dict(degree=v["degree"],seed=v["seed"],gap=g[i],critical=crit,
                     unstable=int(g[i]<crit),projectionError=np.max(errors,axis=0)[i],
                     **barrier(g[i],self.initial[i],h[i])) for i,v in enumerate(self.gs)]
    def long(self,dt):
        u=self.initial.copy();h=self.energy(u);e=[];m=[];top=[];cy=[];peakD=[]
        for j in range(801):
            weights2=2*abs(u)**2
            top.append(np.sort(weights2,axis=1)[:,-7:].sum(axis=1))
            cy.append(sum(np.roll(weights2[:8],i,axis=1) for i in range(7)).max(axis=1))
            peakD.append(np.sum(abs(u-u.mean(axis=1,keepdims=True))**2,axis=1))
            e.append(abs(self.energy(u)-h)/np.maximum(1,h))
            m.append(abs(weights2.sum(axis=1)-1))
            if j<800:
                for _ in range(round(.5/dt)):u=step(u,dt,self.deriv)
            if j%200==0:print("dt",dt,"t",j*.5,flush=True)
        assert np.isfinite(u).all()
        def metrics(a,i):
            seq=np.asarray(a)[:,i]
            return longest(seq>=.5),np.max(seq)
        rows=[]
        for i,v in enumerate(self.gs):
            hits,peak=metrics(top,i)
            ring,ringpeak=metrics(cy,i) if i<8 else ("","")
            rows.append(dict(degree=v["degree"],seed=v["seed"],dt=dt,peak=peak,run=hits,ring=ring,
                ringPeak=ringpeak,maxD=np.max(peakD,axis=0)[i],energyError=np.max(e,axis=0)[i],
                normError=np.max(m,axis=0)[i]))
        return rows
if __name__=="__main__":
    gs=graphs()
    (HERE/"graphs.json").write_text(json.dumps(gs,separators=(",",":"))+"\n")
    model=Batch(gs)
    results=model.spectrum()
    save("spectrum.csv",results)
    print("critical",crit,"error",max(r["projectionError"] for r in results))
    for dt in [.005,.01]:
        save("fine.csv" if dt==.005 else "coarse.csv",model.long(dt))
