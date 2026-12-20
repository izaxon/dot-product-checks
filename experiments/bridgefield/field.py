"""Same instantaneous law as 24A. The dynamical state is only z."""
from pathlib import Path
import numpy as np
import json,csv
HERE=Path(__file__).parent
GRAPHS=json.loads((HERE/"graphs.json").read_text())
N=64

def write(name,data):
    with (HERE/name).open("w",newline="") as f:
        out=csv.DictWriter(f,fieldnames=data[0].keys(),lineterminator="\n")
        out.writeheader();out.writerows(data)

def start(seed):
    return np.exp(2j*np.pi*np.random.default_rng(seed+20000).random(N))/np.sqrt(N)

def geometry(edges):
    links=np.asarray(edges)
    i,j=links.T
    D=np.eye(N)[i]-np.eye(N)[j]
    adj=np.eye(N);adj[i,j]=adj[j,i]=1
    return i,j,D,adj

def weights(s):
    # Newton solve q = 6s (1 - tanh(q)^2). The arguments in the
    # simulations satisfy 0 <= s <= 2 by norm conservation.
    h=6*s;q=.5*np.arcsinh(2*h)
    for _ in range(6):
        f=np.tanh(q);a=h*(1-f*f)
        q-=(q-a)/(1+2*a*f)
    return 1-.5*np.tanh(q),q

def rhs(z,D,linear=False):
    u=z@D.T
    w=1. if linear else weights(abs(u)**2)[0]
    return (w*u)@D

def step(z,dt,deriv):
    a=deriv(z)
    b=deriv(z+dt*.5*a)
    c=deriv(z+dt*.5*b)
    d=deriv(z+dt*c)
    return z+dt/6*(a+2*(b+c)+d)

def longest(a):
    n=best=0
    for b in a:
        n=n+1 if b else 0
        best=max(n,best)
    return best

def simulate(group,dt):
    # Blocks of equal size are vectorized. First half live, second half linear.
    m=len(group)
    i,j,D,A=[np.stack(x) for x in zip(*(geometry(g["edges"]) for g in group))]
    L=D.transpose(0,2,1)@D
    P=np.eye(i.shape[1])-D@np.linalg.pinv(L,hermitian=True)@D.transpose(0,2,1)
    assert np.max(abs(P@D))<1e-10
    z=np.stack([start(g["seed"]) for g in group])
    z=np.stack([z,z])
    order=np.arange(m)[:,None]
    flat=np.arange(2*m)[:,None]*N
    idx=(flat+np.tile(i,(2,1))).ravel()
    jdx=(flat+np.tile(j,(2,1))).ravel()
    def deriv(z):
        u=(z.ravel()[idx]-z.ravel()[jdx]).reshape(2,m,-1)
        u[0]*=weights(abs(u[0])**2)[0]
        u=u.ravel()
        def scatter(x):
            return np.bincount(idx,x,minlength=z.size)-np.bincount(jdx,x,minlength=z.size)
        return (scatter(u.imag)-1j*scatter(u.real)).reshape(z.shape)
    norms=[];energies=[];balls=[];cycles=[];record=[]
    for frame in range(201):
        intens=abs(z)**2
        a=z[:,order,i];b=z[:,order,j]
        s=abs(a-b)**2
        w,q=weights(s[0])
        assert np.max(abs(q*np.cosh(q)**2-6*s[0]))<1e-10
        E=np.stack([(w*s[0]+q*q/24).sum(axis=1),s[1].sum(axis=1)])
        J=2*(a.conj()*b).imag;J[0]*=w
        PJ=np.einsum("mij,bmj->bmi",P,J)
        cycles.append((PJ**2).sum(axis=-1)/np.maximum((J**2).sum(axis=-1),1e-30))
        balls.append(np.einsum("mij,bmj->bmi",A,intens).max(axis=-1))
        norms.append(intens.sum(axis=-1));energies.append(E)
        if frame in [0,1,2,4,10,20,40,80,120,160,200]:record.append(intens[:,0].round(8).tolist())
        if frame<200:
            for _ in range(round(.5/dt)):z=step(z,dt,deriv)
    assert np.isfinite(z).all()
    drift=np.max(np.abs(np.array(energies)-energies[0])/np.maximum(1,energies[0]),axis=0)
    err=np.max(abs(np.array(norms)-1),axis=0)
    data=[]
    for b,model in enumerate(["R","L"]):
        for j,g in enumerate(group):
            seq=np.array(balls)[:,b,j];dur=longest(seq>=.5)
            data.append(dict(seed=g["seed"],variant=g["variant"],model=model,dt=dt,
                normError=err[b,j],energyError=drift[b,j],peak=seq.max(),longest=dur,
                passed=int(dur>=41),cycleFraction=np.median(np.array(cycles)[:,b,j])))
    print(group[0]["variant"],dt,"errors",err.max(),drift.max(),"max concentration",np.max(balls,axis=(0,2)),flush=True)
    return data,record

if __name__=="__main__":
    data=[]
    for mode in ["mixed","cubic"]:
        for dt in [.01,.005]:
            rows,record=simulate([g for g in GRAPHS if g["variant"]==mode],dt)
            data+=rows
            if dt==.005 and mode=="mixed":
                (HERE/"frames.json").write_text(json.dumps(record,separators=(",",":"))+"\n")
    write("field.csv",data)
