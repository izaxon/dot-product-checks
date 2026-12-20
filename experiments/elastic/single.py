"""28A. Causal response to one isolated exchange at equal energy."""
from mixed import heterogeneous
from freeze import half_step
from blind import decode
from common import *
def trials():
    for seed in range(281001,281013):
        for n in (256,512,1024):
            for h in ([.0025,.00125] if seed<=281003 else [.0025]):
                yield n,seed,h,f'single{n}_{seed}_{h}'

def run():
    jobs=[]
    for n,seed,h,name in trials():
        G,d=heterogeneous(n,seed,n//2)
        path=work/(name+'.in')
        with path.open('w') as f:
            print(n,file=f)
            for x in initial(seed,n,'sphere'):print(x.real,x.imag,file=f)
            print(1,*d,file=f)
            for i,j in sorted(sorted(e) for e in G.edges):print(i,j,file=f)
        jobs.append((name,path.as_posix(),'+',h,160,320,1))
    launch('single',jobs,8,mixed=True)

if __name__=='__main__' and 'go' in sys.argv:run()

def adjacency(x,Q,w):
    i=np.arange(len(Q))[:,None,None]
    return w*np.where(Q>=0,(w*x)[i,Q],0.).sum(axis=2)

def transport(z,Q,w,t):
    # Taylor expansion of exp(i W B W t) on the last fixed graph before each event.
    assert np.min(t)>=0 and np.max(t)<=.5+1e-10
    term=z.copy();x=term.copy()
    for k in range(1,23):
        term=(1j*t[:,None]/k)*adjacency(term,Q,w)
        x+=term
    out=x*np.exp(-3j*t[:,None])
    assert np.max(abs(np.linalg.norm(out,axis=1)-np.linalg.norm(z,axis=1)))<1e-12
    return out

def study(n,seed,h,name):
    f=np.memmap(work/(name+'.bin'),dtype=[('z','<c16',(n,)),('q','<i4',(n,4))],mode='r')
    records=np.loadtxt(work/(name+'.txt'))
    ev=eventlog(name)
    info=invariant(records)
    assert len(records)==len(f)==321 and len(ev)==info['events']
    assert np.max(abs(f[0]['z']-initial(seed,n,'sphere')))<1e-12
    ks=np.where(np.diff(records[:,1])>0)[0]
    ks=ks[ks>=193]
    row=dict(n=n,seed=seed,h=h,**info,observed=len(ks),available=int(records[-1,1]-records[193,1]))
    assert len(ks)>0,'No selected events. Record this as missing before reporting.'
    events=ev[records[ks,1].astype(int)]
    Q=f[ks]['q'].copy()
    w=np.sqrt(3/(Q>=0).sum(axis=2))
    t=events[:,0]-ks*.5
    x=transport(f[ks]['z'],Q,w,t)
    R=Q.copy()
    a,b,c,d=events[:,1:5].astype(int).T
    r=np.arange(len(Q))
    for node,old,new in [(a,b,c),(b,a,d),(c,d,a),(d,c,b)]:
        previous=Q[r,node]
        assert (np.sum(previous==old[:,None],axis=1)==1).all()
        assert not (previous==new[:,None]).any()
        R[r,node]=np.where(previous==old[:,None],new[:,None],previous)
    single=(np.diff(records[:,1])[ks]==1)
    assert np.array_equal(np.sort(R[single],axis=2),np.sort(f[ks[single]+1]['q'],axis=2))
    old=3*x-adjacency(x,Q,w);new=3*x-adjacency(x,R,w)
    gap=np.max(abs(np.sum(x.conj()*(old-new),axis=1)))
    gain=np.sum(abs(new)**2-abs(old)**2,axis=1)
    assert gap<1e-8
    # A five-cycle with four degree-two nodes gives exact indifference at equal H.
    neutral=(gain<1e-10)
    for idx in np.where(neutral)[0]:
        path=events[idx,1:5].astype(int)
        assert np.all((Q[idx,path]>=0).sum(axis=1)==2)
        assert len(set(Q[idx,path[0]])&set(Q[idx,path[3]])-{-1})==1
    assert np.min(gain)>-1e-10
    fixed=half_step(x,Q,w)
    switched=half_step(x,R,w)
    if n==256 and seed==281001:
        for q,u in [(Q,fixed),(R,switched)]:
            B=np.zeros((n,n))
            for j,neighbors in enumerate(q[0]):B[j,neighbors[neighbors>=0]]=1
            L=3*np.eye(n)-w[0,:,None]*B*w[0]
            vals,V=np.linalg.eigh(L)
            assert np.linalg.norm(u[0]-V@(np.exp(-.5j*vals)*(V.T@x[0])))<1e-12
    def score(y,pairs):
        s=np.array([decode(z,u)[0] for z,u in zip(x,y)])
        return sum(int((s[r,i]!=s[r,j]).sum()) for i,j in pairs)/(2*len(s))
    added=[(a,c),(b,d)];removed=[(a,b),(c,d)]
    live=score(switched,added);base=score(fixed,added)
    past=score(fixed,removed);lost=score(switched,removed)
    return dict(**row,one=int(single.sum()),neutral=int(neutral.sum()),error=gap,minGain=np.min(gain),
                addNew=live,addOld=base,delta=live-base,removeOld=past,removeNew=lost,
                reverse=past-lost,waveDistance=np.median(np.linalg.norm(switched-fixed,axis=1)))

if __name__=='__main__' and 'go' not in sys.argv:
    rows=[study(*args) for args in trials()]
    save('single.csv',rows)
    for h in (.0025,.00125):
        for n in (256,512,1024):
            a=[r for r in rows if r['n']==n and r['h']==h]
            print(n,h,len(a),sum(r['observed'] for r in a),sum(r['available'] for r in a),
                  sum(r['delta']>=.1-1e-14 for r in a),sum(r['reverse']>0 for r in a),
                  *(round(float(np.median([r[k] for r in a])),5) for k in ['addNew','addOld','delta','removeOld','removeNew','reverse']),
                  min(r['delta'] for r in a),max(r['error'] for r in a))
