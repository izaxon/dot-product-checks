"""Analytic slope, indistinguishable controls, noise model and integration audit."""
from probe import np,json,root,build,rotate,step,ch,K,overlap,norm,accuracy
from threshold import separation

def read(name):return json.loads((root/(name+'.json')).read_text())
def close(a,b,tol):np.testing.assert_allclose(a,b,rtol=0,atol=tol)

def analytic():
    for zero in [True,False]:
        y=build(8 if zero else 5,.3,zero)
        sites=np.flatnonzero(y[0][0]==0)
        for theta in [1e-4,.02]:
            z=rotate(y,theta,sites)
            close(norm(z[0]),1,1e-14)
            close(rotate(z,-theta,sites)[0],y[0],1e-14)
            def J(dt):return overlap(step(ch.rhs,z,dt,1,K,1)).imag
            h=.00001
            predicted=(4*np.cos(theta) if zero else 1+np.cos(theta))*np.sin(theta)*np.tanh(.3)
            close((J(h)-J(-h))/(2*h),np.array([predicted,-predicted]),1e-10)

def check():
    analytic()
    fine=read('sweep80')|read('fit80')
    coarse=read('sweep40')|read('fit40')
    for key,r in fine.items():
        x=np.array(r['X'])
        j=np.array(r['J'])
        close(j[0],0,1e-13)
        close(x[0],fine[key[:2]+'bare']['X'][0],1e-13)
        if 'local' not in key:close(j,fine[key[:2]+'bare']['J'],1e-14)
        close(j,coarse[key]['J'],2e-11)
        close(x[:17],coarse[key]['X'][:17],2e-10)
        assert r['balance']<2e-11 and r['norm']<1e-12
        if key.endswith(('echo','local')):
            assert np.all(np.diff(np.ptp(j[:18],axis=1))>0)
            a=read('thresholds')[key]
            delta=separation(key[:2]=='32',a['angle'],key.endswith('local'),120)
            close(accuracy(delta,1e-6),.99,1e-7)
            assert a['fraction']<.007
    a=fine['32bare'];b=fine['32fit']
    assert np.max(a['peak'][11],axis=0)[0]*30<np.max(b['peak'][11],axis=0)[0]
    def offset(r):return np.max(abs(np.array(r['X'][11])-r['X'][0]))
    assert offset(a)>60*offset(b)
    assert offset(fine['30bare'])<offset(fine['30echo'])
    for n in ('32','30'):
        u=read('prediction80')[n]
        assert len(u['q'])==20 and len(u['knots'])==21
        assert np.min(abs(np.subtract.outer(u['q'],u['knots'])))>.0249
        for r,c in zip(u['rows'],read('prediction40')[n]['rows']):
            assert np.all(np.diff(r['response'])>0)
            close(r['xRMSE'],c['xRMSE'],2e-10)
            close(r['passiveRMSE'],np.sqrt(np.mean((np.array(u['target'])-u['passive'])**2)),1e-13)
            if r['sigma']==0:
                x=np.interp(r['signal'],r['response'],u['calibration'])
                close(r['xRMSE'],np.sqrt(np.mean((x-u['target'])**2)),1e-13)
        assert u['rows'][2]['xRMSE']>u['rows'][2]['passiveRMSE']
        assert u['rows'][4]['xRMSE']<.2*u['rows'][4]['passiveRMSE']
    print('PASS slopes, norm, energy accounting, thresholds, unseen deformations and convergence')

if __name__=='__main__':check()
