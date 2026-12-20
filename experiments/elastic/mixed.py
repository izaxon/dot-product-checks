"""27N. Wave-driven dot-product switches on regular and irregular graphs."""
from blind import *
def heterogeneous(n,seed,m):
    rng=gen(seed,n,11+m)
    degrees=rng.permutation([2]*m+[4]*m+[3]*(n-2*m))
    stubs=np.repeat(np.arange(n),degrees)
    while True:
        ed=rng.permutation(stubs).reshape(-1,2)
        if (ed[:,0]==ed[:,1]).any():continue
        G=nx.from_edgelist(ed.tolist())
        if G.size()==3*n//2 and nx.is_connected(G):return G,degrees
def trials():
    for n in [128,512]:
        for seed in range(279001,279017):
            for m in [0,n//8,n//2]:
                for norm in ([False,True] if m else [False]):
                    for h in ([.0025,.00125] if seed<=279004 else [.0025]):
                        yield n,seed,m,norm,h,f'ir{n}_{seed}_{m}_{int(norm)}_{h}'
def start():
    jobs=[]
    for n,seed,m,norm,h,name in trials():
        G,d=heterogeneous(n,seed,m)
        path=work/(name+'.in')
        with path.open('w') as f:
            print(n,file=f)
            for x in initial(seed,n):print(x.real,x.imag,file=f)
            print(int(norm),*d,file=f)
            for i,j in sorted(sorted(e) for e in G.edges):print(i,j,file=f)
        jobs.append((name,path.as_posix(),'+',h,96.5,193,0))
    launch('irregular',jobs,6,mixed=True)
def check_case(n,seed,m,normalized,h,name):
    f=np.fromfile(work/(name+'.bin'),dtype=[('z','<c16',(n,)),('q','<i4',(n,4))])
    r=np.loadtxt(work/(name+'.txt'))
    assert len(f)==len(r)==194
    a,axis=decode(f['z'][-2],f['z'][-1])
    startG,d=heterogeneous(n,seed,m)
    assert np.max(abs(initial(seed,n)-f['z'][0]))<1e-12
    w=np.sqrt(3/d)
    def get(row):
        g=nx.from_edgelist((int(i),int(j)) for i in range(n) for j in row['q'][i] if j>=0)
        assert all(len(g[i])==d[i] for i in range(n)) and nx.is_connected(g)
        B=nx.to_numpy_array(g,nodelist=list(range(n)))
        L=np.diag(d)-B
        N=(w[:,None]*L)*w
        return g,N if normalized else L,N
    g0,L0,_=get(f[0]);assert edges(startG)==edges(g0)
    z0=f['z'][0];z=f['z'][-1]
    G,L,N=get(f[-1])
    key=np.sqrt(d/3) if normalized else np.ones(n)
    assert abs(key@(z-z0))<1e-6
    assert abs(np.vdot(z0,L0@z0)-np.vdot(z,L@z))<1e-5
    e,V=np.linalg.eigh(L);v=V[:,-1]
    lam=e[-1] if normalized else np.linalg.eigvalsh(N)[-1]
    # Check every reported step using vectorized incident sums.
    Q=f['q'];Z=f['z']
    x=Z*w if normalized else Z
    Ax=d*x-np.where(Q>=0,x[np.arange(len(f))[:,None,None],Q],0.).sum(axis=2)
    if normalized:Ax*=w
    K=np.sum(abs(Ax)**2,axis=1)
    assert np.min(np.diff(K))>-1e-6
    topPower=np.sum(abs(V[:,e>e[-1]-1e-9].T@z)**2)
    return dict(n=n,seed=seed,degreeTwo=m,normalized=int(normalized),h=h,**invariant(r),axis=axis,
                score=hits(a,edges(G))/G.size(),exact=int(nx.is_bipartite(G)),gap=max(0.,6-lam),
                highest=e[-1],multiplicity=sum(e>e[-1]-1e-9),participation=1/(n*np.sum(v**4)),
                topPower=topPower,violation=max(0.,-np.min(np.diff(K))))
def analyze_mixed():
    rows=[check_case(*args) for args in trials()]
    save('mixed.csv',rows)
    for n in [128,512]:
        for m in [0,n//8,n//2]:
            for norm in [False,True]:
                cases=[x for x in rows if x['n']==n and x['degreeTwo']==m and x['normalized']==norm and x['h']==.0025]
                if not cases:continue
                print(n,m,norm,sum(x['score']>=.95 for x in cases),sum(x['exact'] for x in cases),
                      *(round(float(np.median([r[k] for r in cases])),5) for k in ['score','gap','highest','participation','topPower']))
if __name__=='__main__':
    if 'go' in sys.argv:start()
    if 'analyze' in sys.argv:analyze_mixed()
