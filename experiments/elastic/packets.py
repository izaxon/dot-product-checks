"""27G. Compare local and unrestricted concentrations on the changing graph."""
from free import *
def jobs27():
    for seed in seeds:
        src=dump('packet'+str(seed),graph(seed,32),initial(seed,32))
        for m in ['R','U','T','S']:
            for h in [.005,.0025]:
                yield seed,(f'pack{seed}_{m}_{h}',src,m,h,400,800,0)
def longest(b):
    pos=np.where(~np.r_[False,b,False])[0]
    return int(np.max(np.diff(pos))-1)
def measure_one(seed,job):
    name,src,m,h,T,N,log=job
    z,Q,r=data(name,32)
    assert len(z)==801 or m=='S'
    obs=abs(z)**2
    best=np.sort(obs,axis=1)[:,-7:].sum(axis=1)
    # All cubic radius-one balls have four sites. Grow a breadth-first shell at a time.
    root=np.broadcast_to(np.arange(32)[None,:,None],(len(z),32,1))
    first=np.concatenate([root,Q],axis=2)
    mask=np.zeros((len(z),32,32),bool)
    np.put_along_axis(mask,first,True,axis=-1)
    done=np.zeros((len(z),32),bool)
    signal=np.zeros((len(z),32))
    while not done.all():
        area=mask|mask[np.arange(len(z))[:,None,None],Q].any(axis=2)
        assert np.all(done|(area.sum(axis=2)>mask.sum(axis=2)))
        good=~done&(area.sum(axis=2)>=7)
        left=7-mask.sum(axis=2)
        shell=np.where(area&~mask,obs[:,None,:],0.)
        extra=np.sort(shell,axis=2)[:,:,::-1][:,:,:3].cumsum(axis=2)
        t,u=np.where(good)
        signal[t,u]=(obs[t]*mask[t,u]).sum(axis=1)+extra[t,u,left[t,u]-1]
        mask=area;done|=good
    local=signal.max(axis=1)
    assert np.all(local<=best+1e-12)
    if len(z)<801:
        end,count,err=np.loadtxt(work/(name+'.limit'))
        assert count==500000 and err<1e-9
    else:end=T;count=int(r[-1,1])
    return dict(seed=seed,model=m,h=h,finished=int(len(z)==801),end=end,total=int(count),
                peak=local.max(),longest=longest(local>=.5),fraction=(local>=.5).mean(),
                anyPeak=best.max(),anyRun=longest(best>=.5),**invariant(r))
def summary():
    rows=[measure_one(*p) for p in jobs27()]
    save('packets.csv',rows)
    for h in [.005,.0025]:
        for m in 'RUTS':
            a=[r for r in rows if r['model']==m and r['h']==h]
            b=[r for r in a if r['finished']]
            print(h,m,len(b),'any positive',sum(x['longest']>=161 for x in a), 'max over observed',max(x['longest'] for x in a),max(x['anyRun'] for x in a),
                 'complete',[(k,max(x[k] for x in b)) for k in ['peak','longest','anyRun']] if b else '-')
if __name__=='__main__':
    if 'read' not in sys.argv:launch('packets',[x for _,x in jobs27()],10,500000)
    summary()
