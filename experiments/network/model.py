"""One undirected graph. No input embedding, face order, or FFT."""
import numpy as np
from itertools import combinations
from collections import defaultdict
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent

def make_graphs():
    # A cycle with two hubs. Replace edges by two edges plus links to the
    # endpoints' two common neighbours. Discard construction history.
    rng=np.random.default_rng(413)
    def pair(i,j):return tuple(sorted((i,j)))
    E={pair(i,(i+1)%5) for i in range(5)}
    E.update((i,h) for h in (5,6) for i in range(5))
    for k in range(7,29):
        i,j=sorted(E)[rng.integers(len(E))]
        common=[a for a in range(k) if pair(i,a) in E and pair(j,a) in E]
        assert len(common)==2
        E.remove(pair(i,j))
        E.update((a,k) for a in common+[i,j])
    perm=rng.permutation(29).tolist()
    return dict(shell=sorted(pair(perm[i],perm[j]) for i,j in E),
                path=[(0,2),(1,3),(2,3)],star=[(0,k) for k in range(1,7)])

def graph(edges):
    n=max(max(t) for t in edges)+1
    A=np.zeros((n,n),dtype=int)
    for i,j in edges:A[i,j]=A[j,i]=1
    L=np.diag(A.sum(axis=1))-A
    return A,L

def colors(A):
    # Canonical color refinement uses no node ID in a comparison.
    c=[0]*len(A)
    for _ in range(len(A)):
        rows=[(c[i],tuple(sorted(c[j] for j in np.flatnonzero(A[i])))) for i in range(len(A))]
        palette={key:i for i,key in enumerate(sorted(set(rows)))}
        d=[palette[k] for k in rows]
        if d==c:return d
        c=d
    return c

def alternating(n,faces):
    T=np.zeros((n,n,n),dtype=int)
    for a,b,c in faces:
        for i,j,k in ((a,b,c),(b,c,a),(c,a,b)):
            T[i,j,k]+=1
            T[i,k,j]-=1
    assert not T.sum(axis=0).any()
    assert np.array_equal(T,-T.swapaxes(0,1))
    assert np.array_equal(T,-T.swapaxes(1,2))
    return T

def tetra(a,b,c,d):
    return [(b,c,d),(a,d,c),(a,b,d),(a,c,b)]

def bracket(A):
    n=len(A)
    deg=sorted(A.sum(axis=1))
    if deg==[1,1,2,2]:
        paths=[]
        for a in range(n):
            if A[a].sum()!=1:continue
            b,=np.flatnonzero(A[a])
            c,=[v for v in np.flatnonzero(A[b]) if v!=a]
            d,=[v for v in range(n) if v not in (a,b,c)]
            paths.append(alternating(n,tetra(a,b,c,d)))
        assert np.array_equal(*paths) # reversal of four elements has even parity
        return paths[0]
    if deg==[1]*(n-1)+[n-1]:
        return np.zeros((n,n,n),int) # leaf swaps force all entries to zero
    # Closed, connected triangle shell. Determine a reference orientation
    # from graph-intrinsic colors, and transport it across all edges.
    c=colors(A)
    assert len(set(c))==n
    faces=[tuple(sorted(t,key=c.__getitem__)) for t in combinations(range(n),3)
           if all(A[a,b] for a,b in combinations(t,2))]
    incidence=defaultdict(list)
    for f in faces:
        for a,b in zip(f,f[1:]+f[:1]):
            incidence[min(a,b),max(a,b)].append(f)
    assert len(incidence)==A.sum()//2 and all(len(v)==2 for v in incidence.values())
    start=min(faces,key=lambda f:tuple(c[i] for i in f))
    order={start:start}
    stack=[start]
    while stack:
        f=stack.pop()
        tri=order[f]
        for a,b in zip(tri,tri[1:]+tri[:1]):
            g,=[v for v in incidence[min(a,b),max(a,b)] if v!=f]
            if g in order:continue
            k,=[i for i in g if i not in (a,b)]
            order[g]=(b,a,k)
            stack.append(g)
    assert len(order)==len(faces)
    return alternating(n,order.values())

def run(A,L,T):
    n=len(A)
    lam,U=np.linalg.eigh(L)
    assert lam[1]>1e-8
    inv=(U[:,1:]/lam[1:])@U[:,1:].T
    assert np.max(abs(L@inv-(np.eye(n)-1/n)))<1e-11
    c=colors(A)
    # The initial signal is part of the experiment, not part of the law.
    start=int(np.argmax(c)) if n>7 else (0 if n==4 else 1)
    other=int(np.argmin(c)) if n>7 else (3 if n==4 else 2)
    s=np.zeros(n)
    s[start]=1
    s[other]=.65
    z0=s/np.linalg.norm(s)
    u0=s/s.sum()
    w0=s-s.mean()
    K=T.reshape(n*n,n).astype(float)
    def rhs(w):
        psi=inv@w
        return (K@w).reshape(n,n)@psi
    def step(w,h):
        y=w+h*rhs(w)
        for _ in range(25):
            z=w+h*rhs((w+y)*.5)
            if np.max(abs(z-y))<2e-15:return z
            y=z
        raise RuntimeError('midpoint iteration did not converge')
    def moments(w):
        return np.array([w.sum(),w@w/2,w@inv@w/2,np.mean(w**3)])
    # Same time on all panels. Separate model constants only for diffusion.
    time=12.
    count=120
    def evolve(substeps):
        h=time/(count*substeps)
        w=w0.copy()
        path=[w]
        for j in range(count):
            for _ in range(substeps):w=step(w,h)
            path.append(w)
        return np.array(path)
    rough=evolve(2)
    fine=evolve(4)
    flow=evolve(8)
    back=flow[-1]
    for _ in range(count*8):back=step(back,-time/(count*8))
    t=np.linspace(0,time,count+1)
    z=(np.exp(-1j*np.outer(t,lam))*(U.T@z0))@U.T
    prob=abs(z)**2
    heat=(np.exp(-.08*np.outer(t,lam))*(U.T@u0))@U.T
    moments_all=np.array([moments(w) for w in flow])
    C,Z,E,M3=moments_all.T
    def peak(a):return float(np.max(np.abs(a)))
    def err(a):return peak(a/a[0]-1)
    metrics=dict(n=n,edges=int(A.sum()//2),triangles=int(np.trace(A@A@A)//6),
        activeTriples=int(np.count_nonzero(T)//6),colors=len(set(c)),
        waveDrift=peak(prob.sum(axis=1)-1),heatDrift=peak(heat.sum(axis=1)-1),
        minHeat=float(heat.min()),heatContrastEnd=float(np.linalg.norm(heat[-1]-1/n)/np.linalg.norm(u0-1/n)),
        circulationDrift=peak(C-C[0]),enstrophyDrift=err(Z),energyDrift=err(E),
        M3initial=float(M3[0]),M3change=peak(M3-M3[0]),reverseError=peak(back-w0),
        maxFlowDifference=peak(flow-w0),speed0=peak(rhs(w0)),
        refinement=[peak(rough-fine),peak(fine-flow)])
    assert np.max(np.diff(np.linalg.norm(heat-1/n,axis=1)))<1e-12
    assert metrics['minHeat']>-1e-12
    assert max([metrics[k] for k in metrics if k.endswith(('Drift','Error'))])<1e-10
    assert (metrics['speed0']>1e-9)==bool(np.any(T))
    # Transport matrix and antisymmetric edge flux exactly represent the RHS.
    for w in flow[::10]:
        B=np.einsum('ijk,j->ik',T,inv@w)
        flux=B*(w[:,None]+w[None,:])
        assert peak(B+B.T)<1e-12 and peak(B.sum(axis=1))<1e-12
        assert peak(flux.sum(axis=1)-rhs(w))<1e-12
        if n>7:assert peak(B*(1-A))<1e-12
    return metrics,dict(t=t.tolist(),prob=prob.tolist(),heat=heat.tolist(),flow=flow.tolist(),
                        moments=moments_all.tolist(),source=[start,other])

def main():
    result={}
    rng=np.random.default_rng(26)
    for name,edges in make_graphs().items():
        A,L=graph(edges)
        T=bracket(A)
        for _ in range(100):
            p=rng.permutation(len(A))
            assert np.array_equal(bracket(A[np.ix_(p,p)]),T[np.ix_(p,p,p)])
        metrics,series=run(A,L,T)
        print(name,metrics,flush=True)
        result[name]=dict(edges=edges,metrics=metrics,series=series)
    (ROOT/'networks.json').write_text(json.dumps(result,allow_nan=False,separators=(',',':')))

if __name__=='__main__':main()
