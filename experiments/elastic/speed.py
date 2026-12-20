"""27I. Opposite local choices for the instantaneous squared wave speed."""
from measure import *
from packets import measure_one
ids=range(273001,273017)
hs=[.005,.0025]
def jobs(nlist=sizes,seeds=ids,through=False):
    for n in nlist:
        for seed in seeds:
            src=dump(f'speed{seed}_{n}',graph(seed,n),initial(seed,n))
            for m in ['-','+','U']:
                for h in hs:
                    prefix='focus' if through else 'speed'
                    name=f'{prefix}{n}_{seed}_{m}_{h}'
                    yield n,seed,(name,src,m,h,400 if through else 24,800 if through else 12,0)
def stats(z,Q):
    d=z[:,None]-z[Q];s=abs(d)**2
    w=weights(s)[0]
    A=(w*d).sum(axis=1)
    K=np.linalg.norm(A)**2
    rate=np.vdot(z,A)
    assert abs(rate.imag)<1e-10
    return K,1-abs(rate)**2/(K*np.linalg.norm(z)**2),rate.real
def process(jobs):
    out=[]
    for n,seed,job in jobs:
        name,src,m,h,T,N,log=job
        z,Q,r=data(name,n)
        if len(z)!=13:raise RuntimeError('incomplete '+name)
        arr=np.array([stats(x,adj) for x,adj in zip(z,Q)])
        ini=metric(Q[0]);last=[metric(q) for q in Q[-4:]]
        for k in (0,-1):
            G=getG(Q[k])
            assert abs(H(z[k],G)-H(z[0],getG(Q[0])))<1e-5
        K,f,w=arr[-4:].mean(axis=0)
        d=np.mean([v['distance'] for v in last]);b=np.mean([v['b3'] for v in last])
        out.append(dict(n=n,seed=seed,model=m,h=h,**invariant(r),K0=arr[0,0],K=K,f0=arr[0,1],fraction=f,
                        freq=w,d0=ini['distance'],distance=d,stretch=d/ini['distance'],volume=b/ini['b3'],
                        triangles=np.mean([v['triangles'] for v in last]),
                        kept=len(edges(getG(Q[-1]))&edges(getG(Q[0])))/(n*1.5)))
    save('speed.csv',out)
    summarize(out)
def summarize(out):
    for n in sizes:
        for h in hs:
            ref=[x for x in out if x['n']==n and x['model']=='U' and x['h']==h]
            for m in ['U','-','+']:
                a=[x for x in out if x['n']==n and x['model']==m and x['h']==h]
                print(n,h,m,*(round(float(np.median([r[k] for r in a])),5) for k in ['fraction','K','stretch','volume','triangles','kept','events']),
                       'geometry',sum(x['stretch']>=1.1 and x['volume']<=.9 for x in a),
                       'half',sum(x['fraction']<=r['fraction']/2 for x,r in zip(a,ref,strict=True)))
def packets():
    rows=[]
    for n,seed,job in jobs([32],through=True):
        rows.append(measure_one(seed,job))
    save('focus.csv',rows)
    for m in ['U','-','+']:
        for h in hs:
            a=[r for r in rows if r['model']==m and r['h']==h]
            print(m,h,'finished',sum(x['finished'] for x in a),'pass',sum(x['longest']>=161 for x in a),
                  *(round(float(max(x[k] for x in a)),5) for k in ['longest','anyRun','peak','anyPeak']))
if __name__=='__main__':
    if 'go' in sys.argv:
        launch('focus',[x[-1] for x in jobs([32],through=True)],10,500000)
        launch('speed',[x[-1] for x in jobs()],10,500000)
    if 'analyze' in sys.argv:packets();process(jobs())
