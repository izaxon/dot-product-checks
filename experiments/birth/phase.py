"""Independent phase sweep. Measure energy on kx=0 for a periodic fluid."""
from audit import SpectralFlow,HERE,NU
from model import seeds,Terms
import numpy as np
import json

def derivative(name,phi):
    x=seeds(name,phi)
    t=Terms(np.array(list(x)),name=='wave',NU)
    key=(0,0) if name=='wave' else (0,2)
    return dict(zip(map(tuple,t.k),t.rhs(np.array(list(x.values()))))).get(key,0j)

def sample(phi):
    for name,c in [('wave',1j/np.sqrt(2)),('mirror',.448)]:
        assert abs(derivative(name,phi)-c*(1-np.exp(1j*phi)))<1e-14
    f=SpectralFlow(64,NU,[0.,0.])
    z=np.zeros((64,64),complex)
    for (x,y),a in seeds('mirror',phi).items():
        z[y,x]=a
        z[-y,-x]=a.conjugate()
    res=[]
    q=0.
    for j in range(1,301):
        z,q=f.rk4(z,q,.01)
        if j in [1,10,50,100,150,200,250,300]:
            res.append(float(.5*np.dot(f.inverse_k2[:,0],np.abs(z[:,0])**2)))
    return res

if __name__=='__main__':
    angles=np.arange(13)*np.pi/12
    power=np.array([sample(p) for p in angles])
    ratio=power/power[-1]
    expected=np.sin(angles/2)**2
    delta=ratio-expected[:,None]
    print('max deviation',abs(delta).max(0),'at pi/2',ratio[6],flush=True)
    data=dict(degrees=list(range(0,181,15)),times=[.01,.1,.5,1,1.5,2,2.5,3],fluid=ratio.tolist(),
              wave=expected.tolist(),raw=power.tolist())
    (HERE/'phase.json').write_text(json.dumps(data,indent=2,allow_nan=False),encoding='utf8')
