"""Audit model reduction, blocked paths, variability, convergence and static fits."""
from channel import *
import model
from twins import matrices,interactions
def read(name):return json.loads((root/(name+'.json')).read_text())
def main():
    rng=np.random.default_rng(16)
    z=rng.normal(size=16)+1j*rng.normal(size=16)
    q,p,u,v=rng.normal(size=(4,16))
    old=z[None,:],np.r_[q,u],np.r_[p,v]
    state=z,q,p,u,v
    a,b,c=model.rhs(old)
    new=rhs(state,np.ones(16),0,1)
    for x,y in zip(new,(a[0],b[:16],c[:16],b[16:],c[16:])):
        np.testing.assert_allclose(x,y,atol=2e-14)
    assert abs(model.energy(*old)-energy(state,np.ones(16),0,1))<1e-10
    k=rng.random(16)*4
    wall=np.ones(16)
    wall[[0,8]]=0
    delta=rhs(state,wall,k,1)
    def H(t):return energy(tuple(x+t*y for x,y in zip(state,delta)),wall,k,1)
    assert abs(H(1e-6)-H(-1e-6))<1e-8
    for p in read('pulse')['24']:
        assert abs(p['speed']-p['prediction'])<.005 and p['drift']<3e-7 and p['error']<5e-6
    f,c,w,off,free=[read('channel-'+s) for s in ('24-192-1-0','12-192-1-0','12-384-1-0','12-192-1-1','24-192-0-0')]
    assert f['drift']<4e-9 and f['normError']<2e-10 and f['symmetry']<1e-12
    assert min(min(a['m7']) for a in f['cases'])>.68
    assert min(max(a['tv']) for a in f['cases'])>.025
    assert np.all(np.diff([a['arrival'][2] for a in f['cases']])>0)
    for a,b,h,d in zip(f['cases'],c['cases'],w['cases'],off['cases']):
        for key in ('tv','shift','pulse','core'):
            assert max(abs(np.array(d[key])))<1e-14
            assert max(abs(np.array(a[key])-b[key]))<1e-6
            assert max(abs(np.array(b[key])-h[key]))<1e-6
    assert free['cases'][4]['m7'][-1]<.5
    R=read('range')
    assert max(R['denseError'])<1e-12
    for case in R['tests']:
        if case['mu']==0:
            assert abs(case['fit'][1]['exponent']-(case['dim']-1))<.01
        else:assert case['fit'][2]['exponent']>15
    for mu in (0,1):
        m=matrices(3,30,mu,10)
        np.testing.assert_allclose(m,interactions(30,mu,np.array([0,10,11])),atol=1e-13)
    for data in read('receiver'):
        if data['dim']==3 and data['mu']==0:assert abs(data['fit'][0]['exponent']-2)<.01
    for data in read('twins'):
        if data['H']>=256 and data['mu']==0:
            assert abs(data['fit'][1]['exponent']-2)<.01
            assert min(data['delta'])>0
    for data in read('direct'):assert data['err']<2e-6 and data['residual']<1e-13
    print('PASS: reduction, energy, free pulse, closed paths, time/size checks, steady and released probes')
if __name__=='__main__':main()
