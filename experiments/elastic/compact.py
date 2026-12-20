"""27H. Pair modes, passive projections and active single-site probes."""
from free import *
def pairs(G):
    return sorted((i,j) for i,j in sorted(edges(G)) if set(G[i])-{j}==set(G[j])-{i})
def ret(G):
    A=nx.to_numpy_array(G,nodelist=list(range(len(G))))
    e,V=np.linalg.eigh(np.diag(A.sum(axis=0))-A)
    v=V**2
    projections=[]
    for tol in (1e-7,1e-9,1e-11):
        bins=np.r_[0,np.flatnonzero(np.diff(e)>tol)+1]
        projections.append((np.add.reduceat(v,bins,axis=1)**2).sum(axis=1))
    assert np.max(np.ptp(projections,axis=0))<1e-8
    return projections[1]
def select(seed):
    n=64
    z,q,r=data(tag(n,seed,'T',.0025,'equal'),n)
    G=getG(q[-1])
    pp=pairs(G)
    ends=sorted(x for p in pp for x in p)
    ordinary=[(i,j) for i,j in sorted(edges(G)) if i not in ends and j not in ends]
    return G,z[-1],pp,ends,ordinary
def passive():
    rows=[]
    for n in sizes:
        for seed in seeds:
            z,q,r=data(tag(n,seed,'T',.0025,'equal'),n)
            G=getG(q[-1]);pp=pairs(G)
            rng=gen(seed,n,55)
            start=pairs(getG(q[0]))
            base=dict(n=n,seed=seed,initial=len(start),pairs=len(pp))
            if not pp:
                rows.append(dict(**base,average='',peak='',total='',shuffled='',shufflePeak='',rank=''));continue
            u,v=np.array(pp).T
            x=np.stack([z[-1]]+[rng.permutation(z[-1]) for _ in range(256)])
            projected=abs(x[:,u]-x[:,v])**2/2
            assert np.max(projected.sum(axis=1))<=1+1e-6
            ave=projected.mean(axis=1)
            rows.append(dict(**base,average=ave[0],peak=projected[0].max(),total=projected[0].sum(),
                    shuffled=ave[1:].mean(),shufflePeak=projected[1:].max(axis=1).mean(),
                    rank=int((ave[1:]>=ave[0]).sum())+1))
    save('passive.csv',rows)
    rows=[]
    for seed in seeds:
        G,_,pp,ends,ordinary=select(seed)
        r=ret(G)
        other=sorted(set(G)-set(ends))
        if ends:assert r[ends].min()>=.25-1e-10
        rows.append(dict(seed=seed,pairs=len(pp),returnAll=r.mean(),floor=len(ends)/256,
                returnTwin=r[ends].mean() if ends else '',returnRest=r[other].mean() if other else '',
                firstTwin=r[pp[0][0]] if pp else '',firstOther=r[ordinary[0][0]] if ordinary else ''))
    save('return.csv',rows)
def jobs27():
    for seed in seeds:
        G,z,pp,ends,normal=select(seed)
        for label,options in [('twin',pp),('other',normal)]:
            if not options:continue
            u,v=options[0]
            x=np.exp(2j*np.pi*gen(seed,64,66).random(64))*np.sqrt(.0001/63)
            x[u]=np.sqrt(.9999)
            name=f'active{seed}_{label}'
            src=dump(name,G,x)
            for m in 'RTU':
                for h in [.005,.0025]:
                    yield seed,label,u,v,(f'{name}_{m}_{h}',src,m,h,80,160,0)
def analyze():
    rows=[]
    for seed,label,u,v,job in jobs27():
        name,src,m,h,T,N,log=job
        z,Q,r=data(name,64)
        assert len(z)==161
        P=abs(z)**2
        amount=P[:,u]+P[:,v]
        anti=abs(z[:,u]-z[:,v])**2/2
        ok=[];dist=[]
        for t,q in enumerate(Q):
            ok.append(set(q[u])|{u}==set(q[v])|{v})
            d=np.full(64,64);d[u]=0
            for _ in range(64):
                x=np.minimum(d,1+d[q].min(axis=1))
                if (d==x).all():break
                d=x
            assert max(d)<64
            dist.append(P[t]@d)
        assert ok[0]==(label=='twin')
        run=int(np.cumprod(ok).sum())
        rows.append(dict(seed=seed,label=label,u=u,v=v,model=m,h=h,remain=min(amount),
                         keep25=int(min(amount)>=.25),keep50=int(min(amount)>=.5),
                         meanPair=amount.mean(),meanAnti=anti.mean(),minAnti=anti.min(),meanDistance=np.mean(dist),
                         finalDistance=dist[-1],sameFraction=np.mean(ok),sameRun=run,**invariant(r)))
    save('active.csv',rows)
    for h in [.005,.0025]:
        for label in ('twin','other'):
            for m in 'RTU':
                a=[r for r in rows if r['label']==label and r['model']==m and r['h']==h]
                print(h,label,m,len(a),sum(x['keep25'] for x in a),sum(x['keep50'] for x in a),
                      *(round(float(np.median([r[k] for r in a])),5) for k in ['remain','meanPair','meanAnti','meanDistance','sameRun','events']))
if __name__=='__main__':
    passive()
    if 'read' not in sys.argv:launch('compact',[x[-1] for x in jobs27()],8)
    analyze()
