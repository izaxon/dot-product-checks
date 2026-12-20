"""Compute distances on every snapshot. Rows are targets, packed columns are sources."""
from free import *
def metric(adj):
    n=len(adj)
    words=(n+63)//64
    seen=np.zeros((n,words),dtype=np.uint64)
    index=np.arange(n)
    seen[index,index//64]=np.uint64(1)<<(index%64).astype(np.uint64)
    total=0;balls={};count=n
    a,b,c=np.array(adj,dtype=int).T
    for radius in range(1,n):
        seen|=seen[a]|seen[b]|seen[c]
        new=int(np.bitwise_count(seen).sum())
        total+=radius*(new-count);count=new
        if radius in [1,2,3,4,6,8,12,16,24,32,48,64]:balls[radius]=new/n
        if new==n*n:break
    assert count==n*n and balls[1]==4
    local=(adj[adj]==np.roll(adj,1,axis=1)[:,:,None]).any(axis=2)
    tri=int(local.sum())//3
    return dict(distance=total/(n*(n-1)),diameter=radius,triangles=tri,
                **{'b'+str(k):balls.get(k,n) for k in [2,3,4,6,8,12,16,24,32,48,64]})
def inspect_series(name,n,skip=1):
    z,adj,r=data(name,n)
    checks=invariant(r)
    G=getG(adj[0]);start=edges(G)
    H0=H(z[0],G)
    assert abs(np.linalg.norm(z[0])-1)<1e-10
    rows=[]
    for frame in range(0,len(z),skip):
        g=getG(adj[frame])
        m=metric(adj[frame])
        assert m['triangles']==sum(nx.triangles(g).values())//3
        assert abs(H(z[frame],g)-H0)<1e-5*max(1,H0)
        rows.append(dict(frame=frame,changes=int(r[frame,1]),kept=len(start&edges(g))/len(start),
                         maxNode=max(abs(z[frame])**2),**m))
    return rows,checks

def measure(models=('U','S','R','sphere'),label='free',ns=sizes,ids=seeds,hs=(.005,.0025)):
    result=[];snap=[]
    for n in ns:
        for seed in ids:
            for choice in models:
                mode='sphere' if choice=='sphere' else 'equal'
                model='U' if mode=='sphere' else choice
                for h in hs:
                    name=tag(n,seed,model,h,mode)
                    meta=dict(n=n,seed=seed,model=choice,h=h)
                    rows,checks=inspect_series(name,n)
                    last={k:float(np.mean([r[k] for r in rows[-4:]])) for k in
                          ['kept','maxNode','distance','diameter','triangles','b3','b6','b12']}
                    d=last['distance']/rows[0]['distance']
                    b=last['b3']/rows[0]['b3']
                    result.append(dict(**meta,**checks,d0=rows[0]['distance'],b0=rows[0]['b3'],
                          **last,stretch=d,volume=b,ok=int(d>=1.1 and b<=.9)))
                    for r in rows:snap.append(dict(**meta,**r))
        print('checked',n,flush=True)
    save(label+'.csv',result)
    save(work/(label+'_snapshots.csv'),snap)
def summary(label='free'):
    rs=read(label+'.csv')
    for h in sorted(set(r['h'] for r in rs)):
        for mode in sorted(set(r['model'] for r in rs)):
            groups=sorted(set(int(r['n']) for r in rs))
            for n in groups:
                a=[r for r in rs if r['model']==mode and int(r['n'])==n and r['h']==h]
                if not a:continue
                med=lambda k:float(np.median([float(x[k]) for x in a]))
                scale=np.log2(med('distance')/med('d0'))
                print(h,n,mode,sum(int(r['ok']) for r in a),*(f'{med(k):.4g}' for k in ['d0','distance','stretch','volume','triangles','kept','events']),
                        f'delta {scale-old:.4f}' if n!=groups[0] else '')
                old=scale
    print('maxima',*[max(float(x[k]) for x in rs) for k in ['errH','errM','errSum','jump','slopeDiff','ties','events']])
if __name__=='__main__':
    if 'summary' not in sys.argv:measure()
    summary()
