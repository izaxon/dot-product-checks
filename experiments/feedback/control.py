"""Equal constant-mode control, tested over every eligible remote site."""
from model import *

def main():
    g=4
    geo=json.loads((prior/'geometry.json').read_text())
    Dg=np.array(geo['distances'])
    center=6
    ring=geo['links'][center]
    ids=[center]+ring
    cases=[]
    data=[]
    for far in np.where(Dg[center]>=3)[0]:
        for phase in ('A','B'):
            x=np.zeros(n,complex)
            x[ids+[far]]=1/np.sqrt(8)
            x[[center,far] if phase=='A' else [ring[0],ring[3]]]*=-1
            cases.append(x)
            data.append(dict(far=int(far),phase=phase))
    z=np.array(cases)
    v=(z,np.zeros((len(z),m)),np.zeros((len(z),m)))
    E=energy(v,g)[0]
    assert np.max(abs(abs(z[::2])**2-abs(z[1::2])**2))==0
    assert np.max(abs(z.sum(axis=1)-4/np.sqrt(8)))<1e-14
    assert np.max(abs(E[::2]-E[1::2]))<1e-13
    assert np.max(abs((z.conj()*rhs(v,g)[0]).real))==0
    X=integrate(v,g,frames=100,sub=10,spacing=.01)
    K=np.rad2deg(curvature(weight(X[1]))[:,:,center])
    for j,d in enumerate(data):
        d.update(energy=float(E[j]),at025=float(K[25,j]),at05=float(K[50,j]),at1=float(K[100,j]))
        print(d)
    assert np.min(K[25,::2])>0 and np.max(K[25,1::2])<0
    (root/'control.json').write_text(json.dumps(data,indent=2))

if __name__=='__main__':main()
