"""Cross-check the measured phase effect, the exact coefficient and online audit."""
from audit import reference,HERE,cases
from exact import verify
from phase import derivative
from model import seeds,Terms
import numpy as np
import json

def checks():
    data=json.loads((HERE/'results.json').read_text())
    sweep=json.loads((HERE/'phase.json').read_text())
    assert len(data)==len(cases)
    for row,(name,phi) in zip(data,cases):
        assert name==row['name'] and phi==row['phase']
        r=row['runs']['online']
        assert r['end']==r['start']+r['born']-r['removed']
        assert r['maxBalance']<1e-8 and r['refinement']<1e-8
        assert max(r[k] for k in ['maxField','maxPower','maxDiss','heatError'])<.001
        if name in ['wave','mirror'] and not phi:assert r['axisMax']<1e-24
        if name=='shell':assert r['peak']==2
    # Compare full local derivative (incl. outside the current support) to FFT on random data.
    from audit import SpectralFlow,NU
    rng=np.random.default_rng(998)
    f=SpectralFlow(64,NU,[0.,0.])
    k=np.array([(x,y) for x in range(-4,5) for y in range(0,5) if y or x>0])
    z=rng.normal(size=len(k))+1j*rng.normal(size=len(k))
    def grid(k,z):
        a=np.zeros((64,64),complex)
        a[k[:,1],k[:,0]]=z
        a[-k[:,1],-k[:,0]]=z.conj()
        return a
    t=Terms(k,False,NU)
    assert np.max(abs(grid(t.k,t.rhs(z))-f.rhs(grid(k,z))))<1e-12
    # More accurate time and space resolution for the late reversal.
    checks={}
    for deg in [90,105,180]:
        p=np.deg2rad(deg)
        trajectory=reference('mirror',p,96)
        values=[]
        yy=np.fft.fftfreq(96)*96
        for i,(z,q) in enumerate(trajectory):
            if i in [2,10,20,600]:
                values.append(float(.5*np.sum(abs(z[:,0])**2/np.maximum(1,yy*yy))))
        checks[deg]=values
        assert abs(values[-1]/sweep['raw'][deg//15][-1]-1)<1e-5
    ratio=np.array(checks[90])/checks[180]
    c=float(verify())
    measured=(ratio[1]-.5)/.05**4
    assert abs(measured/c-1)<.03 and ratio[-1]>1.3
    assert checks[105][-1]>checks[90][-1]
    result=dict(times=[.01,.05,.1,3],energy=checks,ratio=ratio.tolist(),coefficient=c,estimate=measured)
    print(result)
    (HERE/'validation.json').write_text(json.dumps(result,indent=2,allow_nan=False),encoding='utf8')
if __name__=='__main__':checks()
