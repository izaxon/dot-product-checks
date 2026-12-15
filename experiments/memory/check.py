"""Audit disjoint splits, frozen decisions, integration and hidden-mode example."""
from forecast import np,json,root,errors,methods,noise,F
from blind import build,probe,step,advance
def read(name):return json.loads((root/(name+'.json')).read_text())
def close(a,b,tol):np.testing.assert_allclose(a,b,rtol=0,atol=tol)

def stats(r,k=0):
    e=errors(r,k)
    return 100*(1-e['DJ']/e['DJ0'])

def audit():
    a,b=read('forecast96'),read('replica96')
    ref=read('../uniform_field/run96')
    assert a['seeds']==ref['seeds']
    assert a['seeds'][:20]==b['seeds'][:20]
    assert set(a['seeds']).isdisjoint(b['seeds'][20:])
    assert len(b['low'])==len(b['r'])==256
    assert b['seeds'][20:]==[720+i for i,(l,r) in enumerate(zip(b['low'],b['r'])) if l>=.5 and r>=.35]
    close(a['mean'],b['mean'],1e-14)
    close(a['truth'][5],np.array(ref['trace'])[4,0,20:],1e-12)
    assert a['roundtrip']<3e-9
    for name,r in [('forecast',a),('replica',b)]:
        c=read(name+'48')
        assert r['seeds']==c['seeds']
        assert r['work']<1e-10 and r['drift']<1e-11
        close(r['truth'],c['truth'],1e-5)
        for k,sigma in enumerate(noise):
            assert r['scores'][k]['sigma']==sigma
            for key,(_,lengths) in methods.items():
                models=r['scores'][k]['models'][key]
                assert len(models)==10
                for j,v in enumerate(models):
                    assert len(v['prediction'])==len(r['seeds'])-20
                    assert v['points'] in lengths and v['variance']>=0
                    refit=a['scores'][k]['models'][key][j]
                    for prop in ['points','penalty','validationRMSE','variance']:
                        close(v[prop],refit[prop],1e-13)
            assert np.isfinite(stats(r,k)).all()
    assert len(b['seeds'])==51
    close(stats(a)[4:6],[82.27,85.90],.02)
    close(stats(b)[4:6],[91.53,87.41],.03)
    print('PASS splits, validation choices, convergence and held-out predictions')

def hidden():
    for key,n,zero in [('main',5,False),('zero',8,True)]:
        r=read('blind')[key]
        close(r['energy'][0],r['energy'][1],1e-14)
        assert r['passive']<1e-12 and r['work']<1e-9 and r['drift']<1e-11
        close(probe(100,n,zero=zero)['trace'],r['trace'],1e-8)
        y=build(n,zero=zero)
        state=(*y,0.,np.zeros(2))
        series=[]
        for i in range(1,81):
            state=step(advance,state,.00025,np.array(F))
            if i%40==0:
                x=state[6]
                series.append((x[0]-x[1])/(F*state[5]**4))
        close((4*series[0]-series[1])/3,np.tanh(.3)*(1+zero)/3,1e-6)
    x,y=read('blind')['zero']['trace'][20]
    assert x>0>y
    print('PASS identical passive signals, fourth-order coefficient and opposite driven responses')
if __name__=='__main__':audit();hidden()
