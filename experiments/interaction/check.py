"""Cross-check against the unreduced graph, resolution and numerical controls."""
from model import *
import full
def read(name):return json.loads((root/(name+'.json')).read_text())
def expansion():
    rng=np.random.default_rng(42)
    n=48
    z=rng.normal(size=(1,2,n))+1j*rng.normal(size=(1,2,n))
    z/=np.linalg.norm(z,axis=-1,keepdims=True)
    q,p=rng.normal(size=(2,1,2*n))
    dz,b,c=rhs((z,q,p))
    forces=[]
    for j in range(2):
        u=full.expand((z[:,j],q,p))
        # Add each wave source, counting the restoring term exactly once.
        d,B,C=full.fullrhs(u,G)
        expected=full.expand((dz[:,j],b,c))
        np.testing.assert_allclose(d,expected[0],atol=1e-14)
        np.testing.assert_allclose(B,expected[1],atol=1e-14)
        forces.append(C)
    np.testing.assert_allclose(sum(forces)+2*u[1],expected[2],atol=1e-14)
def err(a,b):return float(abs(np.array(a)-np.array(b)).max())
def main():
    expansion()
    lo,hi,big=[read('pairs'+s) for s in ('96-24','96-48','192-24')]
    for kind in ('flat','relaxed'):
        d=hi[kind]
        assert d['norm']<1e-8 and d['drift']<2e-9 and d['solo']<1e-12 and d['reflection']<1e-11
        if kind=='relaxed':
            assert d['change']<1e-9
            assert np.all(np.diff(d['U'][:7])>0) and max(d['U'])<1e-12
        else:
            assert max(abs(np.array(d['U'])))<1e-12
        cases=d['cases']
        print(kind,'max change X',max(err(i['x'],j['x']) for i,j in zip(cases,lo[kind]['cases'])))
        print('max change flow at T=10 doubling size',max(abs(i['flow'][40]-j['flow'][40]) for i,j in zip(cases,big[kind]['cases']) if i['d']<=24))
        assert np.allclose([c['x'][40] for c in cases],[c['x'][40] for c in lo[kind]['cases']],atol=1e-6)
    d=hi['flat']['cases']
    assert d[0]['d']==8 and d[2]['d']==10
    assert np.isclose(2*d[2]['x'][80],3.37,atol=.002)
    assert min(d[2]['m7'][:81])>.749
    assert min(np.diff([k['onset'][1] for k in d]))>0
    assert max(abs(np.array(d[-1]['x'])))<1e-10
    for sub in (24,48):
        phase=read('phase'+str(sub))
        assert phase['cutError']<1e-12
        assert phase['label']['phaseError']<1e-11 and phase['reconstructionError']<1e-10
        assert phase['wave']['mid'][40][0][0]>.48 and phase['wave']['mid'][40][0][-1]<.014
        native=read('native'+str(2*sub))
        assert native['replayError']<1e-12 and native['normError']<1e-8
        assert err(np.array(native['direct'])+native['net'],native['live'])<1e-12
        assert min(native['tv'][80])>.075 and max(native['tv'][80])>.40
    a,b=read('native48'),read('native96')
    print('native max TV change',err(a['tv'],b['tv']),'net',err(a['net'],b['net']))
    assert err(a['tv'],b['tv'])<.002
    print('PASS')
if __name__=='__main__':main()
