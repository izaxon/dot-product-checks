"""Regression checks against packet selection, analytical identities and measured controls."""
from response import *
def read(name):return json.loads((root/(name+'.json')).read_text())
def metric(d,k,t=10):return np.array(d[k]['response'][str(t)])
for sub in (48,96):
    s=str(sub)
    d=read('replay'+s)
    early=read('response'+s)
    for profile_name in ('primary','alternate'):
        a0=early[profile_name]
        assert a0['drift']<2e-8 and a0['norm']<1e-8
        assert np.allclose(np.array(a0['J1'])[:,0],a0['D'],rtol=1e-5)
    assert d['seeds']==[300+j for j,(m,r) in enumerate(zip(d['history'],d['initialR'])) if m>=.5 and r>=.35]
    assert len(d['seeds'])==29 and d['replayError']<1e-12
    assert d['drift']<6e-9 and d['norm']<1e-8
    assert np.max(abs(np.array(d['curvature'][1])/d['slope']-1))<5.5e-5
    arms=['live','replay','frozen']
    for k in arms:
        if k!='live':assert np.all(metric(d,'live')>metric(d,k))
        assert np.allclose(d[k]['series'][39],metric(d,k)[1],atol=1e-8)
    for mode in ('gain','drive'):
        u=read(mode+s)
        assert u['seeds']==d['seeds'] and u['velocityError']<.00011
        for i,k in ((0,'replay'),(-1,'live')):
            assert np.allclose(u['center'][i],metric(d,k)[1],rtol=1e-10)
        for k in ('center','flux'):
            v=np.array(u[k])
            assert (v[-1]>v[0]).all()
            assert np.allclose(np.array(u['fluxSeries'][-1])/10,u['flux'],atol=1e-9)
            assert np.all(np.diff(v,axis=0)>0,axis=0).sum()==(29 if mode=='drive' else 13)
    if sub==48:
        low=d
        continue
    assert low['seeds']==d['seeds']
    assert max(abs(metric(d,k)[1]-metric(low,k)[1]).max()*.2 for k in arms)<.0068
    assert np.allclose([np.median(metric(d,k)[1])*.2 for k in arms],[.692,-.173,.123],atol=.0005)
    assert (np.min([d[k]['minM'] for k in arms],axis=0)>=.5).sum()==26
    assert d['norm']<2.7e-10 and d['drift']<1.6e-10
    print('PASS: selected cohorts, energy, velocity, replay, gains, resolution and report numbers')
