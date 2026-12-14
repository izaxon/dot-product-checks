"""Sample spontaneous packets before applying a common test field."""
import sys,json
import numpy as np
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'geometry_waves'))
from channel import step,rhs,window,energy,K
from ladder import start
def generate(sub):
    n=32
    seeds=np.arange(400,464)
    z=start(n,seeds)[0]
    state=(z,)+tuple(np.zeros(z.shape) for _ in range(4))
    hist=[]
    drift=0.
    E=energy(state,1,K,1)
    for t in range(600):
        for j in range(sub):state=step(rhs,state,.5/sub,1,K,1)
        if t>=559:hist.append(abs(state[0])**2)
        drift=max(drift,abs(energy(state,1,K,1)-E).max())
    Y=np.array(hist)
    M=window(Y)
    low=M.max(-1).min(0)
    r=abs(Y[-1]@np.exp(2j*np.pi*np.arange(n)/n))
    chosen=np.flatnonzero((low>=.5)&(r>=.35))
    record=[]
    for j in chosen:
        center=M[-1,j].argmax()
        a=state[0][j]
        # Map the full profile to a long line, cutting the ring opposite the peak.
        vals=a[(center+np.arange(-16,16))%n]
        record.append(dict(seed=int(seeds[j]),center=int(center),real=vals.real.tolist(),imag=vals.imag.tolist()))
    print(sub,'>=.5',sum(low>=.5),'chosen',seeds[chosen],'low',np.percentile(low,[0,25,50,75,100]),'drift',drift)
    return dict(sub=sub,drift=float(drift),low=low.tolist(),r=r.tolist(),profiles=record)
if __name__=='__main__':
    sub=int(sys.argv[1])
    (root/f'starts{sub}.json').write_text(json.dumps(generate(sub),separators=(',',':'),allow_nan=False))
