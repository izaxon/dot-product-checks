"""Smallest positive rotation reaching a given separation on the weak branch."""
from probe import np,json,root,build,step,rotate,overlap,ch,K,run,accuracy
from statistics import NormalDist

def separation(zero,theta,local,sub):
    base=build(8 if zero else 5,.3,zero)
    sites=np.flatnonzero(base[0][0]==0)
    y=rotate(base,theta,sites[:1] if local else sites)
    for _ in range(sub):y=step(ch.rhs,y,.1/sub,1,K,1)
    return float(np.ptp(overlap(y).imag))

def threshold(zero,local,sigma=1e-6,target=.99):
    gap=2*sigma*NormalDist().inv_cdf(target)
    lo,hi=0.,.001
    for _ in range(32):
        mid=(lo+hi)/2
        if separation(zero,mid,local,80)<gap:lo=mid
        else:hi=mid
    high=separation(zero,hi,local,160)
    assert abs(accuracy(high,sigma)-target)<1e-7
    r=run(zero,theta=np.array([0.,hi]),local=local,sub=80)
    x=np.array(r['X'])
    return dict(angle=hi,probability=accuracy(high,sigma),
                peakWave=float(np.max(r['peak'][1],axis=0)[0]),
                shift=float(abs(x[1]-x[0]).max()),fraction=float(abs(x[1]-x[0]).max()/np.ptp(x[0])))
if __name__=='__main__':
    out={n+mode:threshold(n=='32',mode=='local') for n in ('32','30') for mode in ('echo','local')}
    print(out)
    (root/'thresholds.json').write_text(json.dumps(out,allow_nan=False))
