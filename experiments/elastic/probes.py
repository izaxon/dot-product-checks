"""27C. Alternate phase streams and infinitesimal readout with frozen adjacency."""
from free import *
def distances(G):
    return nx.floyd_warshall_numpy(G,nodelist=list(range(len(G))))
def probe(G):
    A=nx.to_numpy_array(G,nodelist=list(range(len(G))))
    e,V=np.linalg.eigh(np.diag(A.sum(axis=0))-A)
    U=(V*np.exp(-2j*e))@V.T
    p=abs(U)**2
    assert np.max(abs(p.sum(axis=0)-1))<2e-12
    return p,U
def tv(p,q):return abs(p-q).sum()/(2*len(p))
def alt(n,seed,m):return tag(n,seed,m,.0025,'alternate')
def setup(models=('U','S','R'),label='probes'):
    jobs=[]
    for n in [64,128]:
        for seed in seeds:
            src=dump(f'alt{n}_{seed}',graph(seed,n),initial(seed,n,'alternate'))
            for model in models:jobs.append((alt(n,seed,model),src,model,.0025,24,12,0))
    launch(label,jobs)
def readouts(models=('U','S','R'),label='probes'):
    out=[]
    for n in [64,128]:
        for seed in seeds:
            start=graph(seed,n);p,_=probe(start)
            for m in models:
                A=tag(n,seed,m,.0025,'equal');B=alt(n,seed,m)
                za,aa,ra=data(A,n)
                zb,bb,rb=data(B,n)
                assert len(za)==len(zb)==13
                assert edges(getG(aa[0]))==edges(start)==edges(getG(bb[0]))
                GA=getG(aa[-1]);GB=getG(bb[-1])
                pa,_=probe(GA);pb,_=probe(GB)
                out.append(dict(n=n,seed=seed,model=m,different=len(edges(GA)-edges(GB))/len(edges(GA)),
                       responseInitial=tv(pa,p),responseOther=tv(pa,pb),returnStart=p.trace()/n,
                       returnA=pa.trace()/n,hopsStart=(p*distances(start)).sum()/n,hopsA=(pa*distances(GA)).sum()/n,
                       **invariant(rb)))
    save(label+'.csv',out)
    for m in models:
        for n in [64,128]:
            a=[r for r in out if r['model']==m and r['n']==n]
            print(n,m,sum(x['different']>.5 for x in a),*[round(float(np.median([r[k] for r in a])),5) for k in list(out[0])[3:10]])
def finite():
    G=graph(270001,32);_,U=probe(G)
    rows=[]
    for h in [.1,.01,.001,.0001]:
        z=np.zeros(32,complex);z[0]=h
        for i in range(1000):z=step(z,.002,lambda x:rhs(x,G))
        rows.append(dict(amplitude=h,relativeError=np.linalg.norm(z/h-U[:,0])))
    print(rows)
    assert rows[-1]['relativeError']<1e-6
    save('finite.csv',rows)
if __name__=='__main__':
    if 'read' not in sys.argv:setup()
    finite();readouts()
