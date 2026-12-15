"""Test initial matching, exact series, numerical controls and 30 paired starts."""
from pairs import root,prior,np,json,F,simulate,wave
from series import coefficients,s

def read(sub):return json.loads((root/f'pairs{sub}.json').read_text())
def close(actual,expected,tol):np.testing.assert_allclose(actual,expected,rtol=0,atol=tol)
def gap(x):return np.array(x)[:,0]-np.array(x)[:,1]
def diff(x):return np.array(x[0])-x[1]
def percent(r):
    x=np.array(r['response'])
    return 100*gap(x[1:])/abs(x[1:]).mean(1)

def check():
    fine,coarse=read(40),read(20)
    old=json.loads((prior/'run96.json').read_text())
    assert fine['seeds']==old['seeds']==coarse['seeds']
    t=np.array(fine['flat']['times'])
    for name in ['flat','fixed','bent','uOnly','qOnly','p','v']:
        r=fine[name]
        for k in ['D','J','H']:close(diff(r[k]),0,1e-14)
        assert r['norm']<2e-11 and r['work']<1e-10
        assert r['fieldCheck']<2.4e-7
        known=name in ('p','v')
        close(r['response'],coarse[name]['response'],6e-8 if known else 6e-11)
        close(r['free'],coarse[name]['free'],1.6e-6 if known else 1e-12)
        if known:
            close(r['D'][0],old['parts'][0],2e-14)
            close(r['J'][0],old['flow'],2e-14)
        else:
            close(r['D'],2/np.sqrt(3),1e-14)
            close(r['J'],0,1e-14)
            close(r['free'],0,1e-12)
            if name!='fixed':
                close(r['crossing'],coarse[name]['crossing'],1e-6)
                assert 0<r['crossing']<1.1
    fixed=np.array(fine['fixed']['response'])[:,:,0]
    exact=4*np.sin(F*t/2)**2/(F*np.sqrt(3))
    close(fixed[:,0],exact,2e-12)
    close(fixed[:,0],fixed[:,1],1e-13)
    close(fine['flat']['crossing'],.208737,1e-6)
    close(percent(fine['flat'])[[12,32],0],[14.3373,19.3966],.0001)
    f,q,u,x=coefficients()
    assert x[0]==x[2]==0 and s.simplify(x[1]-f/s.sqrt(3))==0
    assert s.simplify(2*x[4]/f-(352*q+(55*s.sqrt(3)-84)*u)/6480)==0
    for name,Q,U in [('flat',12,12),('qOnly',12,0),('uOnly',0,12)]:
        k=float(s.simplify(2*x[4]/f).subs({q:Q,u:U}))
        r=simulate(wave(False),160,mode=name,duration=.1)
        a=gap(r['response'])[1:3,0]/(F*t[1:3]**5)
        close((4*a[0]-a[1])/3,k,1e-5)
    close(diff(fine['bent']['Ddot']),11/27,1e-14)
    close(gap(fine['bent']['response'])[1,0]/(F*.01**3),11/81,1e-6)
    for name in ('v','p'):
        r=fine[name]
        if name=='p':
            close(diff(r['Ddot']),0,1e-14)
            close(diff(r['Jdot']),0,1e-14)
            odd=np.array(r['Lreal'])/8
            free=np.array(r['Limag'])/6
        else:
            odd=diff(r['Ddot'])/3
            free=diff(r['Jdot'])/2
        for key,power,expected in [('response',3,F*odd),('free',2,free)]:
            observed=gap(r[key])
            estimates=observed[1:3]/t[1:3,None]**(power+int(name=='p'))
            close(2*estimates[0]-estimates[1],expected,.0002*max(abs(expected)))
            delta=abs(observed[13]-gap(coarse[name][key])[13])
            assert (abs(observed[13])>100*delta).all()
    print('PASS matched moments, exact coefficients, flow, work, convergence and 60 reversals')

if __name__=='__main__':check()
