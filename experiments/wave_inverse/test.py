"""Evaluate the frozen answer. Only this stage compares to the original graph."""
from emit import get_graph,instrument
from blind import ROOT,decode,edges,schedule,json,np
import networkx as nx

def learn_short(P):
    n=P.shape[1]
    t=.5/n
    i,j=np.triu_indices(n,1)
    A=np.zeros((n,n),int)
    A[i,j]=A[j,i]=P[i,j]>t*t/4
    return A

def early(A):
    n=len(A)
    t=.5/n
    lam,V=np.linalg.eigh(np.diag(A.sum(axis=1))-A)
    P=abs((V*np.exp(-1j*t*lam))@V.T)**2
    P/=P.sum(axis=1,keepdims=True)
    mask=np.triu(np.ones_like(A),1)>0
    direct=(A==1)&mask
    far=(A==0)&mask
    assert np.array_equal(learn_short(P[:-1]),A)
    return P[:-1],float(P[direct].min()/t**2),float(P[far].max(initial=0.)/t**2)

def assess(A):
    summary=[]
    for digits in [16,14,13,12,11,10,9,8,7,6]:
        with np.load(ROOT/'trace.npz') as data:
            P=data['P'].round(digits)
        try:
            G,d=decode(P,0)
            count=int(abs(A-G).sum()//2)
            result=dict(digits=digits,errors=count,residual=d['rounding'])
        except (ValueError,np.linalg.LinAlgError) as err:
            result=dict(digits=digits,errors=None,reason=str(err))
        print(result,flush=True)
        summary.append(result)
    return summary

def trials(A):
    rng=np.random.default_rng(108)
    P,lo,hi=early(A)
    tests=[]
    for N in [10000,30000,100000,300000]:
        errors=[np.sum(abs(learn_short(rng.multinomial(N,P)/N)-A))//2 for _ in range(250)]
        tests.append(dict(shots=N,perfect=int(np.sum(np.array(errors)==0)),
                          meanErrors=float(np.mean(errors)),maxErrors=int(max(errors))))
    print(tests,flush=True)
    return dict(minEdge=lo,maxOther=hi,trials=tests)

def atlas():
    lo=10
    hi=0
    counts=[]
    for g in nx.graph_atlas_g():
        if len(g)<4 or not nx.is_connected(g):continue
        A=nx.to_numpy_array(g,dtype=int)
        _,a,b=early(A)
        counts.append(len(A))
        lo=min(lo,a)
        hi=max(hi,b)
    assert len(counts)==992
    return dict(passed=len(counts),minEdge=lo,maxOther=hi)

def blindspots():
    n=7
    star=np.zeros((n,n),int)
    star[0,1:]=1
    star[1:,0]=1
    full=np.ones((n,n),int)-np.eye(n,dtype=int)
    t=np.linspace(0,5,251)
    a=instrument(star,t,0)
    b=instrument(full,t,0)
    err=float(np.max(abs(a-b)))
    assert err<1.e-12
    return dict(star=edges(star),full=edges(full),times=t.tolist(),prob=a.tolist(),error=err)

def compare(A):
    G=nx.from_numpy_array(A)
    geom=json.loads((ROOT/'geometry.json').read_text())
    reference=json.loads((ROOT.parent/'network'/'networks.json').read_text())['shell']['series']
    predict=json.loads((ROOT/'predicted.json').read_text())
    D=np.array(geom['distances'])
    d=np.array([[nx.shortest_path_length(G,i,j) for j in G] for i in G])
    assert np.array_equal(d,D)
    assert {tuple(sorted(t)) for t in geom['faces']}=={tuple(sorted(t)) for t in nx.enumerate_all_cliques(G) if len(t)==3}
    errs={k:float(np.max(abs(np.array(reference[k])-predict[k]))) for k in ('prob','heat','flow')}
    assert max(errs.values())<1.e-10
    print(errs)
    return dict(pairsByDistance=np.bincount(d[np.triu_indices(len(A),1)]).tolist(),predictionError=errs)

if __name__=='__main__':
    A=get_graph()
    answer=json.loads((ROOT/'answer.json').read_text())
    assert answer['edges']==edges(A)
    results=dict(geometry=compare(A),correctEdges=len(edges(A)),rounding=assess(A),short=trials(A),
                 atlas=atlas(),hidden=blindspots())
    (ROOT/'tests.json').write_text(json.dumps(results,separators=(',',':'),allow_nan=False))
