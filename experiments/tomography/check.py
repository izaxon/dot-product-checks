"""Audit noiseless decoding, finite-time readings, the analytic derivative and reconstruction."""
from ring import np,json,root,state,rotate,step,ch,K,overlap
from dense import H,L
from codes import design
from edges import maps
from sparse import cdf

def read(name):return json.loads((root/(name+'.json')).read_text())
def close(a,b,tol):np.testing.assert_allclose(a,b,rtol=0,atol=tol)

def slope():
    rng=np.random.default_rng(814)
    q=rng.uniform(-.45,.45,(16,32))
    close(H.T@H,16*np.eye(16),1e-14)
    assert np.linalg.matrix_rank(L)==31
    for side in [0,1]:
        sites=np.arange(side,32,2)
        r=.01
        y=rotate(state(q,side),H*r,sites)
        def J(t):return overlap(step(ch.rhs,y,t,1,K,1)).imag
        h=1e-5
        pred=4*np.sin(r)*np.cos(r)*np.mean(H*(np.tanh(q)@L)[:,sites],axis=1)
        close((J(h)-J(-h))/(2*h),pred,1e-10)

def sparse():
    A,M,S,plans=design()
    assert len(A)==480 and len(M)==32768
    assert 2*2*28>3**4  # after two zero outcomes, four remaining measurements cannot suffice
    fine=read('sparse20')
    coarse=read('sparse10')
    for key,paths in plans.items():
        r=fine['methods'][key]
        prefixes={}
        totals=[]
        for j,(obs,base) in enumerate(zip(r['data'],coarse['methods'][key]['data'])):
            assert obs['path']==paths[j]
            close(obs['J'],base['J'],2e-12)
            left=np.arange(480);prefix=()
            probability=1.
            for code,s,v in zip(obs['path'],obs['symbols'],obs['J']):
                assert len(left)>1 and prefixes.setdefault(prefix,code)==code
                h=fine['threshold']
                assert int(v>h)-int(v< -h)==s
                left=left[S[left,code]==s+1]
                prefix+=s,
                probability*=cdf((s*v-h)/1e-6) if s else cdf((h-v)/1e-6)-cdf((-h-v)/1e-6)
            assert left.tolist()==[j]
            totals.append(probability)
        close(np.mean(totals),r['success'][1]['mean'],1e-12)
        assert max(map(len,paths))==(7 if key=='adaptive' else 8)
        close(np.mean(list(map(len,paths))),r['average'],1e-12)
    assert fine['energy']<1e-10 and fine['norm']<1e-11

def dense():
    a=read('offset20-2301');b=read('offset10-2301')
    q=maps(2301,96);est=np.array(a['estimate'])
    close(q,a['true'],1e-14)
    close(est,b['estimate'],1e-8)
    close(np.sqrt(np.mean((est-q)**2)),a['errors'][-1],1e-14)
    close(np.quantile(abs(est-q),.95),a['p95'],1e-14)
    assert a['errors'][-1]<.013 and a['energy']<2e-9 and a['norm']<2e-10
    e=read('edges20')[2]
    close(e['assumeZero'],a['before'],1e-12)
    assert e['anchor']<read('dense20')['measurements'][2]['anchor']/10
    for x,y in zip(read('bias20'),read('bias10')):
        close(x['estimate'],y['estimate'],1e-8)
        assert x['final']<x['early']
    for name,r in read('disturb20').items():
        close(r['maximum'],read('disturb10')[name]['maximum'],1e-10)
        close(r['maximum'][0][2],np.sin(.001)**2,1e-14)

if __name__=='__main__':
    slope();sparse();dense()
    print('PASS initial slopes, 960 paths, probabilities, 96 reconstructions, offsets and disturbance')
