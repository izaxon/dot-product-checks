"""Independent continuity, threshold, convergence and report checks."""
from twins import release,paired,density,total,predict
from restore import np,root,previous,json,o,K,G,F,step

def read(name):return json.loads((root/(name+'.json')).read_text())
def close(a,b,tol):np.testing.assert_allclose(a,b,rtol=0,atol=tol)

def local_balance():
    rng=np.random.default_rng(42)
    def r(*shape):return rng.normal(size=(*shape,11,11))*.2
    z,q,p,u,v=y=r()+1j*r(),r(),r(),r(2),r(2)
    dy=o.model(y,True)
    h=1e-6
    def energy(dt):return density(tuple(a+dt*b for a,b in zip(y,dy)))[1]
    dz=dy[0]-2j*z
    def both(a):return 2*a-o.edges(a)
    J=(1-.5*np.tanh(u))*(o.edges(z).conj()*both(dz)).real+K/(2*G)*o.edges(q)*both(dy[1])
    close((energy(h)-energy(-h))/(2*h),-o.divergence(J),1e-9)

def thresholds():
    x,y=release(25,F)
    a,b=predict(y,F)
    close(a[:2],[41/18,97/18],1e-12)
    C=-b[0]/K
    close(b,-K*C,1e-12)
    close(-predict(release(25,1e-5)[1],1e-5)[1]/K,4,1e-8)
    for j,k in enumerate(a[:2]/C):
        for delta in [-.001,.001]:
            o.K=k+delta
            def moment(y):
                m=total(paired(density(y)[1])*x)
                return m[j]-m[-1]
            dt=.002
            m0=moment(y)
            first=step(o.model,y,dt,True)
            second=step(o.model,first,dt,True)
            measured=(4*(moment(first)-m0)-(moment(second)-m0)/4)*2/(3*dt**2*F)
            close(measured,-C*delta,2e-6)
            print('K',round(o.K,6),'moment response',round(measured,7))
    o.K=K

def cv(a):return np.std(a,axis=-1)/np.mean(a,axis=-1)
def check():
    local_balance()
    thresholds()
    fine,coarse=read('twins20'),read('twins10')
    for key,v in fine.items():
        o.K=int(key)
        x,y=release(v['n'],v['field'])
        a,b=predict(y,F)
        e=np.array(v['energy'])
        close(v['wave'],a,1e-11)
        close(v['net'],b,1e-11)
        close(v['response'],[[1,5/3,-5/3,5/3],(a+b)/e,(a+b)/(e+v['background'])],3e-7)
        close(v['trace'],coarse[key]['trace'],1e-6)
        assert v['drift']<8e-9 and v['norm']<1e-8 and v['edge']<1e-20
    o.K=K
    old=json.loads((previous/'orientation20.json').read_text())
    close(np.array(fine['4']['trace'])[:,0],np.array(old['live']['positions'])[:,1:],1e-12)
    slow,fast=read('ring96'),read('ring48')
    assert slow['seeds']==fast['seeds']==[403,423,430,436,451,453,455]
    assert slow['formationDrift']<1e-9 and slow['profileError']<1e-8
    for name in ['full','half']:
        r=slow[name]
        assert r['balance']<3e-10 and r['drift']<1e-10 and r['derivativeError']<1e-8
        close(r['response'][0],r['prediction'],1e-8)
        close(r['response'],fast[name]['response'],2e-6)
        close(r['trace'],fast[name]['trace'],2e-7)
    r=slow['full']
    close(r['response'],slow['half']['response'],.00013)
    close(r['trace'],2*np.array(slow['half']['trace']),.000021)
    close(cv(r['response']),[.169,.188],.0005)
    close(cv(np.array(r['response'])/r['gradient']),[.0385,.101],.0001)
    assert (np.min(r['compact'],axis=(0,1))>=.5).sum()==5
    print('PASS')
if __name__=='__main__':check()
