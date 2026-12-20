"""26G. Match H and real/imaginary parts of the sum before launching dynamics."""
from ablation import analyze
from measure import *
def condition(theta,edges,target):
    z=np.exp(1j*theta)/8
    i,j=edges
    s=abs(z[i]-z[j])**2
    w,q=weights(s)
    r=np.array([z.sum().real,z.sum().imag,(w*s+q*q/24).sum()-target])
    flux=2*w*(z[i]*z[j].conj()).imag
    J=np.stack([-z.imag,z.real,np.bincount(i,flux,64)-np.bincount(j,flux,64)])
    return r,J
def fit(theta,edges,target):
    for it in range(500):
        r,J=condition(theta,edges,target)
        if max(abs(r))<1e-11:return theta,it
        d=np.linalg.lstsq(J,-r,rcond=None)[0]
        d/=max(1,max(abs(d))/.3)
        for k in range(18):
            y=theta+d/2**k
            rr,_=condition(y,edges,target)
            if rr@rr<r@r:
                theta=y;break
        else:break
    return None,it
def prepare():
    data=json.loads((here/'abgraphs.json').read_text())
    out=[];log=[]
    for g in data:
        if g['mode']!='iid':continue
        seed=g['seed']
        ref=next(x for x in data if x['kind']=='double' and x['mode']=='ordered' and x['seed']==seed)
        target=condition(np.array(ref['theta']),np.array(ref['edges']).T,0)[0][2]
        edges=np.array(g['edges']).T
        rng=np.random.default_rng(seed+600000)
        for attempt in range(32):
            start=np.array(g['theta']) if not attempt else rng.uniform(0,2*np.pi,64)
            found,it=fit(start,edges,target)
            if found is not None:break
        row=dict(seed=seed,kind=g['kind'],attempts=attempt+1,iterations=it,target=target,success=int(found is not None),
                 maxError='',oppositeResidual='')
        if found is not None:
            err=max(abs(condition(found,edges,target)[0]))
            assert err<1e-9
            row['maxError']=err
            z=np.exp(1j*found)/8
            if g['kind']=='double':row['oppositeResidual']=np.linalg.norm(z[:32]+z[32:])
            out.append(dict(g,theta=found.tolist(),mode='matched'))
        log.append(row)
        print(row,flush=True)
    save('fit.csv',log)
    (here/'matchgraphs.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    with (here/'matchjobs.txt').open('w') as f:
        for i,g in enumerate(out):
            print(i,128,*g['theta'],*(v for e in g['edges'] for v in e),file=f)
if __name__=='__main__':
    if 'prepare' in sys.argv:prepare()
    else:analyze(True)
