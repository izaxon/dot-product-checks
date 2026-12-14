"""Regression checks, plus independent 3D direct solve for the orientation pair."""
from source import *
def read(name):return json.loads((root/(name+'.json')).read_text())
def direct3(H,d):
    side=2*H-1
    o=H-1
    j=np.arange(1,2*H)
    S=np.sin(np.pi*j[:,None]*j/(2*H))/np.sqrt(H)
    e=4*K*np.sin(np.pi*j/(4*H))**2
    cost=e[:,None,None]+e[None,:,None]+e
    def dst(a):
        for i in range(3):a=np.swapaxes(np.swapaxes(a,i,2)@S,i,2)
        return a
    z=np.zeros((5,side,side,side))
    c=o+d//2
    z[:,o,o-2:o+3,c-2:c+3]=patterns()
    X=np.arange(side)-c
    def moment(present):
        P=z[0]**2
        P[o,o,o-d//2]=present
        q=np.zeros_like(P)
        for _ in range(150):
            t=dst(dst(G*P/np.cosh(q)**2)/cost)
            if np.max(abs(t-q))<1e-14:break
            q=(t+q)/2
        assert np.max(abs(t-q))<1e-13
        def H0(a):
            return sum(2*a-np.roll(a,1,i)-np.roll(a,-1,i) for i in (1,2,3))-np.tanh(q)*a
        # The packet has zero support at the box and separator, so no term of
        # the initial second moment derivative reaches either boundary.
        hz=H0(z)
        return -2*(X*(hz**2-z*H0(hz))).sum(axis=(1,2,3))
    return moment(1)-moment(0)
if __name__=='__main__':
    expected=np.array([5/3,1,5/3,-5/3,5/3])
    lo=read('orientation10')
    hi=read('orientation20')
    assert max(abs(np.array(hi['D'])-expected))<1e-13
    assert max(abs(np.array(hi['velocity'])))<1e-14
    assert max(abs(np.array(hi['kick'])-expected))<3e-7
    for i in (1,3):
        assert abs(hi['energy'][i]-hi['energy'][i+1])<1e-12
        assert np.array_equal(patterns()[i]**2,patterns()[i+1]**2)
    for k in ('live','held'):
        assert max(abs(np.array(hi[k]['measured'])-expected))<1.6e-7
        assert hi[k]['norm']<1e-9 and hi[k]['drift']<8e-9 and hi[k]['border']<1e-22
        assert np.abs(np.array(hi[k]['positions'])-lo[k]['positions']).max()<1e-7
    t=np.arange(31)*.1
    predicted=(1-np.cos(F*t[:,None]))/F*expected
    print('held field error',np.abs(predicted-hi['held']['positions']).max())
    assert np.abs(predicted-hi['held']['positions']).max()<1e-7
    for d in [8,16]:
        err=max(abs(direct3(16,d)-planar(16,d)['delta']))
        print('3D direct',d,err)
        assert err<1e-11
    p=read('profiles')
    for a,b in zip(p['48'],p['96']):
        assert a['seeds']==b['seeds'] and len(b['seeds'])==7
        assert max(abs(np.array(a['D'])-b['D']))<5e-7
        assert max(abs(np.array(b['D'])-b['measured']))<4e-7
        assert b['speed']<1e-12 and b['drift']<1e-9
    for row in read('source')['planar']:
        assert row['kernelError']<1e-12
        assert .53<row['ratio']<.57
    gaps=np.array([x['gap'] for x in read('refine')['gaussian']])
    print('gap ratios',gaps[-2]/gaps[-1])
    assert np.allclose(gaps[-2]/gaps[-1],[4,16],rtol=.01)
    print('PASS')
