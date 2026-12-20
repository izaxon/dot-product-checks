"""27J: new graph and phase seeds. Jobs can be analyzed one size at a time."""
from speed import *
from null import draw,apply
import random
newids=range(274001,274013)
ns=[64,128,256,512,1024]
def title(n,seed,m,h=.0025):
    return f'confirm{n}_{seed}_{m}_{h}'
def setup():
    tasks=[]
    for n in ns:
        for seed in newids:
            src=dump('new'+str(n)+'_'+str(seed),graph(seed,n),initial(seed,n))
            for m in ['-','+','U']:
                tasks.append((title(n,seed,m),src,m,.0025,96,48,0))
    launch('confirm',tasks,12)
if __name__=='__main__' and 'go' in sys.argv:setup()

def spectrum(G,z):
    n=len(z)
    i,j=eij(G)
    L=3*np.eye(n)-nx.to_numpy_array(G,nodelist=list(range(n)))
    e,V=np.linalg.eigh(L)
    p=abs(V.T@z)**2
    p/=p.sum()
    top=e>e[-1]-1e-9
    v=V[:,-1]
    d=(e*p).sum()
    assert abs(np.linalg.norm(L@v-e[-1]*v))<1e-10
    assert abs(6-e[-1]-np.sum((v[i]+v[j])**2))<1e-10
    assert (abs(6-e[-1])<1e-10)==nx.is_bipartite(G)
    return dict(gap=e[1],deficit=max(0.,6-e[-1]),bipartite=int(nx.is_bipartite(G)),multiplicity=top.sum(),
                participation=1/(n*np.sum(v**4)),opposite=np.mean(v[i]*v[j]<0),zeroMin=np.min(abs(v)),
                veryLow=p[e<.3].sum(),veryHigh=p[e>5.7].sum(),topPower=p[top].sum(),
                spectralMean=d,spectralSd=np.sqrt(p@((e-d)**2)),linearDisp=1-d*d/(p@(e*e)))
def candidate(Q,rng):
    # All allowed local replacements without a motif gate. Each witness counted once.
    for _ in range(128):
        b=rng.randrange(len(Q));c=rng.choice(sorted(Q[b]))
        if b>=c:continue
        a=rng.choice(sorted(Q[b]-{c}));d=rng.choice(sorted(Q[c]-{b}))
        if a==d or a in Q[c] or d in Q[b] or (a in Q[d] and min(a,d)<b):continue
        return a,b,c,d
    from cycles import allpaths
    return rng.choice(allpaths(nx.from_dict_of_lists(dict(enumerate(Q)))))
def control(G,seed,count):
    rng=random.Random(27400000*len(G)+seed)
    Q=[set(G[x]) for x in range(len(G))]
    for _ in range(count):apply(Q,candidate(Q,rng))
    return getG(np.array([sorted(x) for x in Q]))
def analyze(n,seed,m,h=.0025):
    z,Q,r=data(title(n,seed,m,h),n)
    assert len(z)==49 and np.max(abs(z[0]-initial(seed,n)))<1e-12
    G=getG(Q[0]);G1=getG(Q[-1]);assert edges(G)==edges(graph(seed,n))
    assert abs(H(z[0],G)-H(z[-1],G1))<1e-5
    info=invariant(r)
    first,early,late=[np.mean([stats(z[k],Q[k]) for k in indices],axis=0)
                      for indices in [[0],range(9,13),range(45,49)]]
    spec=spectrum(G1,z[-1])
    meta=dict(n=n,seed=seed,model=m,h=h,**info,firstChanges=int(r[4,1]),lastChanges=int(r[-1,1]-r[-5,1]),
                 spread0=first[1],early=early[1],late=late[1],K0=first[0],Klate=late[0],
                 **spec)
    if m=='+':
        s=spectrum(G,z[0])
        null=control(G,seed,info['events'])
        e=np.linalg.eigvalsh(3*np.eye(n)-nx.to_numpy_array(null,nodelist=list(range(n))))
        meta.update(originalDeficit=s['deficit'],originalHigh=s['veryHigh'],
                    originalLow=s['veryLow'],randomDeficit=6-e[-1],originalSd=s['spectralSd'])
    else:meta.update(originalDeficit='',originalHigh='',originalLow='',randomDeficit='',originalSd='')
    return meta
def report(rows):
    for n in sorted(set(r['n'] for r in rows)):
        groups=[[r for r in rows if r['model']==m and r['n']==n] for m in ['-','+','U']]
        L,P,U=groups
        assert [x['seed'] for x in P]==[x['seed'] for x in L]==[x['seed'] for x in U]
        for a in groups:
            print(n,a[0]['model'],*(round(float(np.median([r[k] for r in a])),5) for k in
             ['early','late','spectralSd','deficit','participation','opposite','veryLow','veryHigh','topPower','firstChanges','lastChanges']))
        tests=lambda m,c:sum(bool(c(x,u)) for x,u in zip(m,U))
        print('pass',n,tests(L,lambda x,u:x['early']<=u['early']*.5 and x['late']<=u['late']*.5),
              tests(P,lambda x,u:x['deficit']<=.5*min(u['deficit'],x['originalDeficit'])),
              tests(P,lambda x,u:x['veryHigh']>=max(.15,2*u['veryHigh'])),
              tests(P,lambda x,u:x['deficit']<=.5*x['randomDeficit']),
              'bipartite',sum(int(r['bipartite']) for r in P),'old/null',
              *(round(float(np.median([r[k] for r in P])),5) for k in ['originalDeficit','randomDeficit','originalHigh']))
def process(sizes,ids=newids,h=.0025):
    rows=[analyze(n,seed,m,h) for n in sizes for seed in ids for m in ['-','+','U']]
    report(rows);return rows
if __name__=='__main__' and 'go' not in sys.argv:
    if len(sys.argv)>1:process([int(x) for x in sys.argv[1:]])
    else:save('confirm.csv',process(ns))
