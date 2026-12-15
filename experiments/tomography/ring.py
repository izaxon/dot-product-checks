"""One independently initialized 32-site ring per probe pattern."""
from pathlib import Path
import numpy as np
import sys,json
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'weak_probe'))
from probe import rotate,step,overlap,norm,energy,K,ch

T=.05
ANGLE=.001
SIGMA=1e-6
def state(q,offset=1):
    # offset is parity of the 16 initially empty sites.
    z=np.tile([1.,0.,-1.,0.],8).astype(complex)/4
    if offset==0:z=np.roll(z,-1)
    return np.broadcast_to(z,q.shape),q,0*q,0*q,0*q

def batch(q,masks,sub,offset=1,angle=ANGLE):
    sites=np.arange(offset,32,2)
    y=rotate(state(q,offset),angle*masks,sites)
    h0=energy(y,1)
    for _ in range(sub):
        y=step(ch.rhs,y,T/sub,1,K,1)
    return overlap(y).imag,abs(energy(y,1)-h0).max(),abs(norm(y[0])-1).max()

def readout(q,masks,sub,offset=1,angle=ANGLE):
    assert q.shape==(len(masks),32)
    result=[];drift=mass=0.
    for i in range(0,len(q),192):
        j,e,m=batch(q[i:i+192],masks[i:i+192],sub,offset,angle)
        result.append(j)
        drift=max(drift,e);mass=max(mass,m)
    return np.concatenate(result),drift,mass

def hidden(Q):
    q=np.zeros((len(Q),32))
    q[:,1::2]=Q
    return q

def save(name,data):
    (root/(name+'.json')).write_text(json.dumps(data,allow_nan=False,separators=(',',':')))
