"""FFT cross-check independent of the pairwise implementation.
The extra terms come from the four lines of F_3^2, less triple overcount at zero.
"""
from inverse import root
from probes import four,moments
import numpy as np
import runpy,json
Spectral=runpy.run_path(str(root.parent/'flow-structure-budget.py'))['SpectralFlow']

def evolve(n,steps,m,model,save=False):
    f=Spectral(n,0.,[0.,0.])
    L=[(f.kx%3==0)]+[((f.ky-a*f.kx)%3==0) for a in range(3)]
    both=L[0]&L[1]
    def rhs(z):
        d=f.nonlinear(z)
        if model=='mod3':
            for line in L:d+=f.nonlinear(z*line)
            d-=3*f.nonlinear(z*both)
        return d
    def phys(z):return np.fft.ifft2(z,norm='forward').real
    seeds=[four[0],four[2]] if m==2 else four[:m]
    z=f.initial(dict(modes=[(x,y,2.) for x,y in seeds]))
    derivative=float(3*np.mean(phys(z)**2*phys(rhs(z))))
    assert abs(derivative-float(moments({p:1 for p in seeds},model)))<1e-10
    E,Z=f.energy(z),f.enstrophy(z)
    dt=.1/steps
    trace=[];frames=[];drift=0.
    for j in range(steps+1):
        if j%(steps//20)==0:
            w=phys(z)
            trace.append(float(np.mean(w**3)))
            if save:frames.append(np.round(w[::n//48,::n//48],4).tolist())
        drift=max(drift,abs(f.energy(z)/E-1),abs(f.enstrophy(z)/Z-1))
        if j==steps:break
        k=rhs(z);a=rhs(z+dt*k/2);b=rhs(z+dt*a/2);c=rhs(z+dt*b)
        z+=dt/6*(k+2*a+2*b+c)
    return dict(model=model,n=n,steps=steps,m=m,derivative=derivative,trace=trace,drift=drift,frames=frames)

if __name__=='__main__':
    records=[]
    for m in [2,3,4]:
        for model in ['euler','mod3']:
            r=[]
            for n,steps in [(48,40),(96,40),(96,80)]:
                t=evolve(n,steps,m,model,n==96 and steps==80)
                r.append(t)
                print(m,model,n,steps,'end',t['trace'][-1],'drift',t['drift'],flush=True)
            a,b,c=[np.array(t['trace']) for t in r]
            diffs=[float(np.max(np.abs(b-a))),float(np.max(np.abs(b-c)))]
            assert max(diffs)<1e-4 and r[-1]['drift']<1e-7
            records.append(dict(runs=r,resolution=diffs[0],time=diffs[1]))
    (root/'replay.json').write_text(json.dumps(records,separators=(',',':'),allow_nan=False))

