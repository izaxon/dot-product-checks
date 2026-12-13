"""Generate all trajectories before inspecting dense reference data."""
from pathlib import Path
import numpy as np
import runpy,json,time
from model import seeds,weights,run

HERE=Path(__file__).resolve().parent
SpectralFlow=runpy.run_path(str(HERE.parent/'flow-structure-budget.py'))['SpectralFlow']
NU=.03
cases=[('pair',0.),('odd',0.),('mirror',0.),('mirror',.001),('mirror',np.pi),('shell',0.),('wave',0.),('wave',.001),('wave',np.pi)]
policies={'online':dict(eps=1e-5),'one':dict(eps=1e-5,depth=1),
          'keep':dict(eps=1e-5,prune=False),'tight':dict(eps=1e-6)}

def reference(name,phase,n):
    z=np.zeros((n,n),complex)
    for (x,y),a in seeds(name,phase).items():
        z[y,x]=a
        if name!='wave':z[-y,-x]=a.conjugate()
    if name=='wave':
        c=2*np.cos(2*np.pi*np.fft.fftfreq(n))
        omega=c[:,None]+c[None,:]
        start=np.fft.fft2(z)
        for i in range(601):
            yield np.fft.ifft2(start*np.exp(.005j*i*omega)),0.
    else:
        f=SpectralFlow(n,NU,[0.,0.])
        q=0.
        for i in range(601):
            yield z,q
            if i<600:z,q=f.rk4(z,q,.005)

def compare(name,phase,paths):
    wave=name=='wave'
    n=96
    y,x=np.meshgrid(np.fft.fftfreq(n)*n,np.fft.fftfreq(n)*n,indexing='ij')
    w=np.ones((n,n)) if wave else .5/np.maximum(x*x+y*y,1)
    def norm(a):return float((w*abs(a)**2).sum())
    def stripe(a):return float((w[:,0]*abs(a[:,0])**2).sum())
    def final(a,i):
        k,z,q,d,_,_,_=a[i]
        assert np.max(np.abs(k))<n//2
        u=np.zeros((n,n),complex)
        u[k[:,1],k[:,0]]=z
        if not wave:u[-k[:,1],-k[:,0]]=z.conj()
        return u,q,d
    results={}
    for key,path in paths.items():
        results[key]=dict(start=len(path[0][0]),peak=max(p[-1] for p in path),end=len(path[-1][0]),
             born=sum(p[4] for p in path),removed=sum(p[5] for p in path),mean=float(np.mean([p[-1] for p in path[1:]])),
             maxField=0.,maxPower=0.,maxDiss=0.,heatError=0.,maxBalance=0.,axisMax=0.,axisRef=0.,
             drop=0.,refinement=0.,samples=[])
    for i,((ref,heat),(aux,_)) in enumerate(zip(reference(name,phase,n),reference(name,phase,128),strict=True)):
        if not i:e0=norm(ref)
        e=norm(ref)
        # Compare over the larger support, including its high-frequency tail.
        if not i:
            l=np.arange(128);l[l>=64]-=128
            inv=np.ones_like(aux.real) if wave else .5/np.maximum(1,l[None,:]**2+l[:,None]**2)
            loc=np.round(np.fft.fftfreq(n)*n).astype(int)
        dif=aux.copy()
        dif[np.ix_(loc,loc)]-=ref
        gap=float(np.sqrt((inv*abs(dif)**2).sum()/e))
        for key,path in paths.items():
            r=results[key]
            a,q,d=final(path,i)
            energy=norm(a)
            field=np.sqrt(norm(a-ref)/e)
            r['maxField']=max(r['maxField'],field)
            r['refinement']=max(r['refinement'],gap)
            r['maxPower']=max(r['maxPower'],abs(energy/e-1))
            r['maxBalance']=max(r['maxBalance'],abs(energy+d+q-e0)/e0)
            r['axisMax']=max(r['axisMax'],stripe(a)/e0)
            r['axisRef']=max(r['axisRef'],stripe(ref)/e0)
            if not wave:
                r['maxDiss']=max(r['maxDiss'],abs((abs(a)**2).sum()/(abs(ref)**2).sum()-1))
                if i==600:r['heatError']=abs(q/heat-1)
            if i==600:r['drop']=d/e0
            if i%10==0:
                k,z=path[i][:2]
                row=dict(t=i/200,count=len(k),err=field,axis=stripe(a)/e0,reference=stripe(ref)/e0,
                         energy=energy/e0,heat=q/e0,drop=d/e0)
                if key=='online':
                    row['points']=[[int(x),int(y),round(float(np.log10(max(s,1e-16))),4)]
                       for (x,y),s in zip(k,abs(z)*np.sqrt(weights(k,wave)/e0))]
                r['samples'].append(row)
    return results

if __name__=='__main__':
    data=[]
    for name,phase in cases:
        started=time.perf_counter()
        paths={s:list(run(name,phase,**opts)) for s,opts in policies.items()}
        reports=compare(name,phase,paths)
        for s,r in reports.items():
            print(name,round(phase,3),s,r['peak'],r['end'],r['removed'],*(format(r[key],'.4g') for key in
              ['maxField','maxDiss','maxBalance','axisMax','axisRef','refinement']),flush=True)
        data.append(dict(name=name,phase=phase,runs=reports))
        (HERE/'results.json').write_text(json.dumps(data,allow_nan=False,separators=(',',':')),encoding='utf8')
