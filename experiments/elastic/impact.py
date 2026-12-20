"""27O: change only two values while conserving M, S and the exact D energy."""
from delay import lab,idsM
from linear import values
from common import *
def energy(z,G):
    i,j=eij(G)
    return (abs(z[i]-z[j])**2).sum()
def disturb(G,z,seed,t):
    n=len(z);i,j=eij(G)
    Q=np.array([sorted(G[v]) for v in range(n)])
    A=z[Q].sum(axis=1)
    p=z[i]-z[j]
    u=A[i]-A[j]+p
    # Reflect the difference across the local exterior sum.
    mirror=(u/np.where(abs(u)>0,abs(u),1))**2*p.conj()
    delta=(mirror-p)/2
    distance=abs(delta)*np.sqrt(2*n)
    valid=(abs(u)>1e-12)&(distance>1e-7)
    options=np.where(valid&(distance>=.25)&(distance<=.5))[0]
    assert valid.any()
    key=gen(seed,n,333+t).choice(options) if len(options) else np.argmin(np.where(valid,abs(distance-.375),np.inf))
    b,c=i[key],j[key]
    y=z.copy();y[b]+=delta[key];y[c]-=delta[key]
    check=max(abs(energy(z,G)-energy(y,G)),abs(sum(z)-sum(y)),abs(np.linalg.norm(z)-np.linalg.norm(y)))
    assert check<1e-12
    return y,int(b),int(c),len(options),check
def specs():
    for n in [128,512,1024]:
        dtype=np.dtype([('z','<c16',(n,)),('q','<i4',(n,3))])
        for seed in idsM:
            f=np.memmap(work/(lab(n,seed)+'.bin'),dtype=dtype,mode='r')
            for t in (0,96):
                z=f[2*t]['z'].copy();G=getG(f[2*t]['q'])
                y,b,c,opts,err=disturb(G,z,seed,t)
                prefix=f'impact_{n}_{seed}_{t}_'
                for h in ([.0025,.00125] if seed<=277003 else [.0025]):
                    yield n,seed,t,h,prefix+str(h),z,y,G,b,c,opts,err,f[2*(t+96)]
def simulate():
    tasks=[]
    for n,seed,t,h,name,z,y,G,*_ in specs():
        for label,x in [('a',z),('b',y)]:
            src=dump(name+label,G,x)
            tasks.append((name+label,src,'+',h,96,192,0))
    launch('impact',tasks,8,linear=True)
def analyze():
    rows=[]
    for n,seed,t,h,name,z,y,G,b,c,opts,err,reference in specs():
        x,q,r=data(name+'a',n);v,p,s=data(name+'b',n)
        assert np.array_equal(x[0],z) and np.array_equal(v[0],y)
        invariant(r);invariant(s)
        different=(np.sort(q,axis=2)!=np.sort(p,axis=2)).any(axis=(1,2))
        d0=np.linalg.norm(x[0]-v[0])
        distance=np.linalg.norm(x-v,axis=1)
        dist=nx.multi_source_dijkstra_path_length(G,[b,c],weight=None)
        far=np.array([dist[k]>=3 for k in range(n)])
        changed=len(edges(getG(q[-1]))-edges(getG(p[-1])))/G.size()
        total=abs(x[-1]-v[-1])**2
        # The equality of the starting invariants does not force closeness of the two states.
        rows.append(dict(n=n,seed=seed,t=t,h=h,b=b,c=c,options=opts,matchError=err,scaled=d0*np.sqrt(n),
                gain=distance[-1]/d0,peak=max(distance)/d0,first=np.argmax(different)/2 if any(different) else '',
                changed=changed,tv=abs(abs(x[-1])**2-abs(v[-1])**2).sum()/2,
                farDifference=total[far].sum(),farShare=total[far].sum()/total.sum(),
                restartError=np.linalg.norm(reference['z']-x[-1]),
                restartEdges=len(edges(getG(reference['q']))-edges(getG(q[-1]))),
                errH=max(max(r[:,3]),max(s[:,3])),errM=max(max(r[:,4]),max(s[:,4])),
                errSum=max(max(r[:,5]),max(s[:,5])),jump=max(max(r[:,6]),max(s[:,6]))))
    save('impact.csv',rows)
    for n in (128,512,1024):
        for t in (0,96):
            a=[r for r in rows if r['n']==n and r['t']==t and r['h']==.0025]
            print(n,t,sum(x['gain']>=2 and x['changed']>=.1 for x in a),sum(x['options']==0 for x in a),
                 *(round(float(np.median([r[k] for r in a])),5) for k in ['gain','changed','tv','farShare']),
                 max(x['restartEdges'] for x in a),max(x['restartError'] for x in a))
if __name__=='__main__':
    if 'go' in sys.argv:simulate()
    if 'analyze' in sys.argv:analyze()
