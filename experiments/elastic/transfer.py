"""27P. Paired, out-of-sample degree and amplitude transfer."""
from mixed import heterogeneous
from blind import decode,hits
from common import *

def pairs():
    for seed in range(280001,280013):
        for n in [256,1024,2048]:
            for norm in [False,True]:
                for h in ([.0025,.00125] if seed<=280003 else [.0025]):
                    yield n,seed,norm,h,f'pair_{n}_{seed}_{int(norm)}_{h}'

def run():
    jobs=[]
    for n,seed,norm,h,name in pairs():
        G,d=heterogeneous(n,seed,n//2)
        path=work/(name+'.in')
        with path.open('w') as f:
            print(n,file=f)
            for x in initial(seed,n,'sphere'):print(x.real,x.imag,file=f)
            print(int(norm),*d,file=f)
            for i,j in sorted(sorted(e) for e in G.edges):print(i,j,file=f)
        jobs.append((name,path.as_posix(),'+',h,192.5,385,0))
    launch('transfer',jobs,7,mixed=True)

def measure_case(n,seed,norm,h,name):
    f=np.fromfile(work/(name+'.bin'),dtype=[('z','<c16',(n,)),('q','<i4',(n,4))])
    r=np.loadtxt(work/(name+'.txt'))
    assert len(f)==len(r)==386
    G,d=heterogeneous(n,seed,n//2)
    Z=f['z'];Q=f['q']
    assert np.max(abs(initial(seed,n,'sphere')-Z[0]))<1e-12
    w=np.sqrt(3/d) if norm else np.ones(n)
    assert np.all((Q>=0).sum(axis=2)==d)
    x=Z*w
    Lz=w*(d*x-np.where(Q>=0,x[np.arange(len(f))[:,None,None],Q],0.).sum(axis=2))
    K=np.sum(abs(Lz)**2,axis=1)
    H=np.sum(Z.conj()*Lz,axis=1)
    assert np.min(np.diff(K))>-1e-6 and np.max(abs(H-H[0]))<1e-5
    assert np.max(abs((Z-Z[0])@(1/w)))<1e-6 and np.max(abs(np.sum(abs(Z)**2,axis=1)-1))<1e-5
    def links(frame):
        g=nx.from_edgelist((int(i),int(j)) for i in range(n) for j in Q[frame,i] if j>=0)
        assert all(len(g[i])==d[i] and set(g[i])==set(Q[frame,i][Q[frame,i]>=0]) for i in range(n))
        assert not nx.number_of_selfloops(g) and nx.is_connected(g)
        return edges(g)
    E0,E1,E2,E3=map(links,[0,193,384,385])
    assert E0==edges(G)
    a,axis=decode(Z[192],Z[193]);b,_=decode(Z[384],Z[385])
    k=int(a.sum());new=E2-E1
    right=hits(a,new) if new else 0
    return dict(n=n,seed=seed,normalized=int(norm),h=h,**invariant(r),axis=axis,
                score=hits(a,E1)/len(E1),late=hits(b,E3)/len(E3),start=hits(a,E0)/len(E0),
                random=2*k*(n-k)/(n*(n-1)),future=hits(a,E2)/len(E2),newCount=len(new),
                newRight=right,newScore=right/len(new) if new else '',violation=max(0.,-np.min(np.diff(K))))

if __name__=='__main__':
    if 'go' in sys.argv:run()
    rows=[measure_case(*x) for x in pairs()]
    save('transfer.csv',rows)
    for n in [256,1024,2048]:
        for norm in [0,1]:
            a=[x for x in rows if x['n']==n and x['normalized']==norm and x['h']==.0025]
            print(n,norm,*(sum(x[k]>=.95 for x in a) for k in ['score','late','future']),
                  *(round(float(np.median([x[k] for x in a])),5) for k in ['score','late','start','random','future','newCount']),
                  sum(x['newRight'] for x in a),sum(x['newCount'] for x in a))
