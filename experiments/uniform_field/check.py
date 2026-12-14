"""Verify the stored experiments and test the driven equations independently."""
from run import np,json,root,ch,advance,evolution,step,current,parts,K,F,norm,energy

def load(sub):return json.loads((root/f'run{sub}.json').read_text())
def close(a,b,tol):np.testing.assert_allclose(a,b,rtol=0,atol=tol)
def cv(x):return np.std(x)/np.mean(x)*100

def equations():
    rng=np.random.default_rng(59)
    for n in (11,32):
        def sample():return rng.normal(size=(3,n))*.2
        y=(sample()+1j*sample(),sample(),sample(),sample(),sample())
        for a,b in zip(evolution(y,np.array(1.)),ch.rhs(y,1,K,1)):close(a,b,1e-14)
        close(energy(y,1),ch.energy(y,1,K,1),1e-13)
        z,q,p,u,v=y
        D=parts(y)[0]
        J=current(z,u,1).sum(-1)/norm(z)
        for k in (-1.4,.123,2.7):
            U=np.exp(1j*k)
            dz=evolution(y,U)[0]
            I=current(z,u,U)
            close(2*(z.conj()*dz).real,np.roll(I,1,-1)-I,1e-14)
            close(I.sum(-1)/norm(z),J*np.cos(k)+D*np.sin(k),1e-14)
        # Rephase sites to put all link phase on one bond plus a linear potential.
        a=b=(*y,0.,np.zeros(3))
        for _ in range(320):
            a=step(advance,a,.00125,F)
            b=step(advance,b,.00125,F,True)
        close(b[0],a[0]*np.exp(1j*F*a[5]*np.arange(n)),1e-10)
        for x,r in zip(a[1:],b[1:]):close(x,r,1e-10)

def check():
    equations()
    fine,coarse=load(96),load(48)
    old=json.loads((root.parent/'energy_center/ring96.json').read_text())
    assert fine['seeds']==coarse['seeds']
    assert fine['seeds'][:7]==old['seeds']
    prior=old['full']
    close(cv(np.array(prior['response'][0])/prior['gradient']),3.851,.001)
    for r in (fine,coarse):
        assert [s['first'] for s in r['selection']]==[464,528,592,656]
        selected=[]
        for s in r['selection']:
            assert len(s['low'])==len(s['r'])==64
            selected.extend(s['first']+j for j,(m,v) in enumerate(zip(s['low'],s['r'])) if m>=.5 and v>=.35)
        assert selected==r['seeds'][7:] and len(selected)==23
        D,A,B,C=np.array(r['parts'])
        close(2-A-B-C,D,2e-14)
        for a in r['measured']:close(a,D,1e-9)
        close(np.hypot(D,r['flow']),r['radius'],2e-14)
        close(r['zeroResponse'],r['radius'],1e-9)
        assert r['zeroResidual']<1e-14
    close(fine['measured'],coarse['measured'],1e-6)
    close(fine['trace'],coarse['trace'],3e-7)
    assert fine['work']<1e-10 and fine['drift']<1e-11 and fine['formationDrift']<1.1e-9
    x=np.array(fine['measured'][0])
    close([cv(x[:7]),cv(x[7:]),cv(x)],[1.4233,1.4951,1.4844],.0001)
    close(cv(fine['zeroResponse']),1.4844,.0001)
    X=np.array(fine['trace'])
    close(X[12,0],2*X[12,1],.000028)
    close(cv(X[12,0]),1.7556,.0001)
    assert (np.min(fine['compact'][:13],axis=0)>=.5).sum()==22
    print('PASS selection, gauge, continuity, energy balance, response, zero-flow and convergence')
if __name__=='__main__':check()
