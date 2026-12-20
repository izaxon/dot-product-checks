"""27L. The exact dot-product switching limit."""
from confirm import *
from blind import decode,hits,agree
def dotname(n,seed,m,h):return f'linear_{n}_{seed}_{m}_{h}'
def dotjobs():
    for n in ns:
        for seed in newids:
            src=dump('dot'+str(n)+'_'+str(seed),graph(seed,n),initial(seed,n))
            for m in ['-','+']+(['U'] if n<=128 else []):
                for h in ([.0025,.00125] if seed<=274003 and m!='U' else [.0025]):
                    yield n,seed,(dotname(n,seed,m,h),src,m,h,96,48,0)
def outside():
    for n in [128,512]:
        for seed in range(276001,276017):
            src=dump('outside'+str(n)+'_'+str(seed),graph(seed,n),initial(seed,n))
            yield n,seed,(dotname(n,seed,'+',.0025),src,'+',.0025,192,384,0)
def simulate():
    launch('linear',[j for n,s,j in list(dotjobs())+list(outside())],4,linear=True)
if __name__=='__main__' and 'go' in sys.argv:simulate()

def values(z,q):
    neigh=z[np.arange(len(z))[:,None,None],q]
    a=3*z-neigh.sum(axis=2)
    K=(abs(a)**2).sum(axis=1)
    H0=(z.conj()*a).sum(axis=1).real
    D=(abs(neigh-np.roll(neigh,1,axis=2))**2).sum(axis=(1,2))
    assert np.max(abs(D+K-6*H0))<1e-10
    return K,1-H0**2/((abs(z)**2).sum(axis=1)*K),H0
def analyze_case(n,seed,job):
    name,src,m,h,T,N,log=job
    z,q,r=data(name,n)
    info=invariant(r)
    assert len(z)==N+1
    G=getG(q[-1])
    K,spread,energy=values(z,q)
    assert max(abs(energy-energy[0]))<1e-5
    sign=1 if m=='+' else -1
    violation=max(0.,max(-sign*np.diff(K))) if m!='U' else 0
    assert violation<1e-6
    base=dict(n=n,seed=seed,model=m,h=h,**info,H=energy[0],K0=K[0],K=K[-1],
              violation=violation,first=int(r[4,1]),last=int(r[-1,1]-r[-5,1]),early=spread[9:13].mean(),
              late=spread[-4:].mean(),constant=abs(sum(z[0]))**2/n)
    if T==96:
        sp=spectrum(G,z[-1])
        return dict(**base,**sp,lowNonconstant=sp['veryLow']-base['constant'])
    pre,c=decode(z[192],z[193])
    late=edges(G);now=edges(getG(q[193]));future=late-now
    # Fixed independent permutation as an empirical check on the analytic null.
    shuffled=gen(seed,n,43).permutation(pre)
    return dict(n=n,seed=seed,**info,coherence=c,atRead=hits(pre,now)/len(now),
                prediction=hits(pre,late)/len(late),scoreNew=hits(pre,future)/len(future) if future else '',
                newLinks=len(future),newRight=hits(pre,future) if future else 0,
                permuted=hits(shuffled,late)/len(late),randomMean=2*pre.sum()*(n-pre.sum())/(n*(n-1)),
                exact=int(nx.is_bipartite(G)),violation=violation)
def main():
    out=[analyze_case(n,s,j) for n,s,j in dotjobs()]
    save('linear.csv',out)
    tests=[analyze_case(n,s,j) for n,s,j in outside()]
    save('outside.csv',tests)
    for n in ns:
        for m in ['-','+','U']:
            a=[r for r in out if r['model']==m and r['n']==n and r['h']==.0025]
            if not a:continue
            print(n,m,sum(x['bipartite'] for x in a),*(round(float(np.median([r[k] for r in a])),5) for k in
                ['early','late','deficit','veryHigh','topPower','lowNonconstant','K','last']))
    for n in [128,512]:
        a=[r for r in tests if r['n']==n]
        print('outside',n,sum(x['atRead']>=.95 for x in a),sum(x['prediction']>=.95 for x in a),
              *(round(float(np.median([r[k] for r in a])),5) for k in ['atRead','prediction','randomMean','permuted']),
              sum(x['newRight'] for x in a),sum(x['newLinks'] for x in a))
if __name__=='__main__' and 'go' not in sys.argv:main()
