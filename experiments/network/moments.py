"""An alternative quartic system using discrete gradients on overlapping five-sets."""
from model import np,graph,colors,ROOT,json
from collections import Counter
from itertools import combinations_with_replacement
from census import rank

def no_quadratic(n):
    # Coefficients of sum(x_i F_i) and sum(x_i^2 F_i).
    cols=[{tuple(sorted([i,a,b])):1,tuple(sorted([i,i,a,b])):1}
          for i in range(n) for a,b in combinations_with_replacement(range(n),2)]
    assert rank(cols)==len(cols)
    return len(cols)

def groups(A):
    c=colors(A)
    assert len(set(c))==len(A)
    out=set()
    for i in range(len(A)):
        adj=sorted(np.flatnonzero(A[i]),key=c.__getitem__)
        if len(adj)>=4:out.add(tuple(sorted([i]+adj[:4],key=c.__getitem__)))
    return np.array(sorted(out,key=lambda t:[c[i] for i in t]))

def test():
    case=json.loads((ROOT/'networks.json').read_text())['shell']
    A,L=graph(case['edges'])
    n=len(L)
    P=np.linalg.inv(L+1/n)-1/n
    G=groups(A)
    rng=np.random.default_rng(907)
    for _ in range(100):
        p=rng.permutation(n)
        assert np.array_equal(p[groups(A[np.ix_(p,p)])],G)
    first=np.array(case['series']['flow'][0])
    def rhs(x,y):
        mid=(x+y)/2
        cube=(x*x+x*y+y*y)/3
        cols=np.stack([np.ones(n),P@mid,mid,cube],axis=1)[G]
        # Cofactors of an extra column, using batched 4x4 determinants.
        sub=cols[:,np.array([[j for j in range(5) if j!=i] for i in range(5)])]
        local=np.linalg.det(sub)*np.array([1,-1,1,-1,1])
        return np.bincount(G.ravel(),local.ravel(),minlength=n)
    speed=np.max(abs(rhs(first,first)))
    assert speed>1e-6
    def step(x,h):
        y=x
        for _ in range(60):
            z=x+h*rhs(x,y)
            if np.max(abs(z-y))<2e-15:return z
            y=z
        raise RuntimeError('iteration failed')
    def evolve(k):
        x=first
        saved=[x]
        for j in range(120):
            for _ in range(k):x=step(x,.1/k)
            saved.append(x)
        return np.array(saved)
    coarse=evolve(2)
    w=evolve(4)
    back=w[-1]
    for _ in range(480):back=step(back,-.025)
    m=np.array([[x.sum(),x@x/2,x@P@x/2,np.mean(x**3)] for x in w])
    drift=np.max(abs(m-m[0]),axis=0)
    error=np.max(abs(back-first))
    assert np.max(drift)<1e-10 and error<1e-10 and np.max(abs(w-first))>.01
    report=dict(numberOfGroups=len(G),speed0=float(speed),maxFlowDifference=float(np.max(abs(w-first))),
                absoluteDrift=drift.tolist(),reverseError=float(error),refinement=float(np.max(abs(w-coarse))),
                ranks={n:no_quadratic(n) for n in range(2,13)})
    print(report)
    (ROOT/'quartic.json').write_text(json.dumps(dict(metrics=report,groups=G.tolist(),
        flow=w.tolist(),moments=m.tolist()),separators=(',',':'),allow_nan=False))

if __name__=='__main__':test()
