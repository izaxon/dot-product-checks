"""27E. Size-dependent horizons and count-matched topology controls."""
from null import *
ns=[64,128,256,512]
ids=range(271001,271009)
def name27(n,seed):return f'long{n}_{seed}'
def prepare():
    jobs=[]
    for n in ns:
        for seed in ids:
            name=name27(n,seed)
            src=dump(name,graph(seed,n),initial(seed,n))
            jobs.append((name,src,'T',.0025,n,16,False))
    launch('scale',jobs,8)
if __name__=='__main__' and 'go' in sys.argv:prepare()

def spectral(G):
    A=nx.to_numpy_array(G,nodelist=list(range(len(G))))
    e,V=np.linalg.eigh(np.diag(A.sum(axis=0))-A)
    d=nx.floyd_warshall_numpy(G,nodelist=list(range(len(G))))
    results=dict(gap=e[1])
    for t in (2,4,8):
        p=abs((V*np.exp(-1j*t*e))@V.T)**2
        assert np.max(abs(p.sum(axis=1)-1))<2e-11
        results['hops'+str(t)]=(p*d).sum()/len(G)
        results['p'+str(t)]=p.trace()/len(G)
    return results

def compare(n,seed):
    name=name27(n,seed)
    z,adj,r=data(name,n)
    Q=[set(map(int,x)) for x in adj[0]]
    actual=0;rows=[]
    rng=random.Random(9000000*n+seed)
    w0=spectral(getG(adj[0]))
    H0=H(z[0],getG(adj[0]))
    for frame in range(17):
        while actual<round(r[frame,1]):
            p=draw(Q,False,rng)
            if not p:break
            apply(Q,p);actual+=1
        net=np.array([sorted(x) for x in Q])
        A=getG(net);W=getG(adj[frame])
        m=metric(net);w=metric(adj[frame])
        assert abs(H(z[frame],W)-H0)<1e-5*max(1,H0)
        assert w['triangles']==sum(nx.triangles(W).values())//3
        assert w['triangles']>=rows[-1]['Wtriangles'] if frame else True
        item=dict(frame=frame,n=n,seed=seed,changes=int(r[frame,1]),randomChanges=actual)
        for label,g,v in [('W',W,w),('C',A,m)]:
            v['twins']=twins(g)
            v['bare']=n-3*v['triangles']+2*v['twins']
            assert v['bare']==sum(t==0 for t in nx.triangles(g).values())
            item.update({label+k:x for k,x in v.items()})
        rows.append(item)
    avg={k:float(np.mean([r0[k] for r0 in rows[-4:]])) for k in rows[0] if k[0] in 'WC'}
    scores={}
    for label,metric0 in [('initial',w0),('wave',spectral(W)),('null',spectral(A))]:
        scores.update({label+k:x for k,x in metric0.items()})
    return dict(n=n,seed=seed,**invariant(r),randomChanges=actual,d0=rows[0]['Wdistance'],b0=rows[0]['Wb3'],
         **avg,stretch=avg['Wdistance']/rows[0]['Wdistance'],volume=avg['Wb3']/rows[0]['Wb3'],
         ratio=avg['Wdistance']/avg['Cdistance'],**scores),rows
def analyze():
    from concurrent.futures import ProcessPoolExecutor
    out=[];whole=[]
    with ProcessPoolExecutor(5) as pool:
        jobs=[pool.submit(compare,n,seed) for n in ns for seed in ids]
        for j in jobs:
            a,r=j.result()
            out.append(a);whole+=r
            if len(out)%8==0:print('checked',len(out),flush=True)
    save('scale.csv',out)
    save(work/'scale_snapshots.csv',whole)
    for n in ns:
        a=[r for r in out if r['n']==n]
        print(n,sum(x['stretch']>=1.1 and x['volume']<=.9 for x in a),sum(x['ratio']>=1.1 for x in a),
              *(round(float(np.median([r[k] for r in a])),5) for k in ['d0','Wdistance','Cdistance','volume',
                  'Wtriangles','Wtwins','Wbare','initialhops8','wavehops8','nullhops8','initialp8','wavep8','nullp8']))
if __name__=='__main__' and 'go' not in sys.argv:analyze()
