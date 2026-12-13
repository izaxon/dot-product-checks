"""A small global error can hide complete loss of a weak channel."""
from audit import reference,HERE
from model import run
import numpy as np
import json

def power(name):
    delta=1e-5
    probe=.05
    wave=name=='wave'
    rows=[run(name,phi,eps=tol) for phi,tol in [(delta,1e-5),(delta,1e-6),(probe,1e-6),(-probe,1e-6)]]
    vals=[]
    k=np.fft.fftfreq(96)*96
    weights=np.ones(96) if wave else .5/np.maximum(k*k,1)
    def line(sample):
        keys,z=sample[:2]
        out=np.zeros(96,complex)
        for (x,y),a in zip(keys,z):
            if x:continue
            assert abs(y)<48
            out[y]=a
            if not wave:out[-y]=a.conjugate()
        return out
    for (z,_),a,b,p,m in zip(reference(name,delta,96),*rows,strict=True):
        tangent=delta*(line(p)-line(m))/(2*probe)
        def norm(v):return float(np.dot(weights,abs(v)**2))
        vals.append([norm(z[:,0]),norm(line(a)),norm(line(b)),norm(tangent),norm(z[:,0]-tangent)])
    ref,direct,tight,est,res=np.max(vals,axis=0)
    assert direct==tight==0 and ref>0 and res/ref<.01
    return dict(phase=delta,probe=probe,referencePeak=ref,onlinePeak=direct,tightPeak=tight,
                estimatePeak=est,relativePeakError=abs(est/ref-1),maxNormErrorOverPeak=np.sqrt(res/ref))
if __name__=='__main__':
    data={name:power(name) for name in ['mirror','wave']}
    print(data)
    (HERE/'weak.json').write_text(json.dumps(data,indent=2,allow_nan=False),encoding='utf8')
