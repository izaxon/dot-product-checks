"""Fixed criteria for the independent seed series. Sample interval 0.5."""
from full import *

def longest(mask):
    starts=np.flatnonzero(mask & ~np.r_[False,mask[:-1]])
    stops=np.flatnonzero(mask & ~np.r_[mask[1:],False])
    return max(zip(starts,stops),key=lambda p:p[1]-p[0],default=(0,0))

def score(P):
    N=P.shape[-1]
    M=window(P)
    mass=M.max(axis=-1)
    center=M.argmax(axis=-1)
    movement=(np.diff(center)+N//2)%N-N//2
    x=np.r_[0,np.cumsum(movement)]
    a,b=longest(mass>=.5)
    # Report continuous excursions separately. No jump over two rungs in one step.
    mobile=False
    begin=0
    for j in range(len(P)):
        if mass[j]<.5:
            begin=j+1
            continue
        if j>0 and abs(movement[j-1])>2:begin=j
        if j-begin>=160 and np.ptp(x[begin:j+1])>=8:mobile=True
    return dict(duration=float((b-a)/2),hit=bool(b-a>=160),mobile=mobile,
                mean=float(mass[401:].mean()),peak=float(mass.max()),
                minEnd=float(mass[601:].min()))

def group(y):
    cases=[score(P) for P in y.transpose(1,0,2)]
    out=dict(count=len(cases),hit=sum(r['hit'] for r in cases),
             mobile=sum(r['mobile'] for r in cases),
             mean=float(np.median([r['mean'] for r in cases])),
             duration=float(np.median([r['duration'] for r in cases])))
    print(out,flush=True)
    return dict(summary=out,cases=cases)

def fixed(x):
    z=x[0]
    N=z.shape[-1]
    t=np.arange(801)*.5
    k=4*np.sin(np.pi*np.arange(N)/N)**2
    return abs(np.fft.ifft(np.exp(-1j*t[:,None,None]*k)*np.fft.fft(z),axis=-1))**2

def main():
    N=32
    seeds=list(range(100,132))
    x=start(N,seeds)
    result=dict(seeds=seeds,fixed=group(fixed(x)))
    for sub in (24,48,96):
        y=evolve(x,12,frames=800,sub=sub)
        P=abs(y[0])**2
        report=group(P)
        report.update(drift=float(np.ptp(H(y,12),axis=0).max()),normError=float(abs(P.sum(axis=-1)-1).max()))
        result['step'+str(sub)]=report
        del y
    u=expand(x)
    u[0][:,N:]*=np.exp(.01j*np.stack([np.random.default_rng(s+1000).normal(size=N) for s in seeds]))
    for sub in (24,48,96):
        y=evolve(u,12,frames=800,sub=sub,f=fullrhs)
        P=pairprob(y[0])
        report=group(P)
        report.update(drift=float(np.ptp(fullH(y,12),axis=0).max()),normError=float(abs(P.sum(axis=-1)-1).max()),
                      finalLeak=float(np.median(leakage(y[0][-1]))))
        result['perturbed'+str(sub)]=report
        del y
    (root/'survey.json').write_text(json.dumps(result,indent=1))
if __name__=='__main__':main()
