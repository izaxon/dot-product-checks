"""27M post-hoc bounds on delayed neighbor mismatch and concentration."""
from delay import lab,idsM,ns
from packets import longest
from common import *

def measure_shift(z,u,Q):
    # Sum over both directions, including each end exactly once.
    return np.sum(abs(z[Q]-u[:,None])**2)/3

def checks(n,seed):
    dtype=np.dtype([('z','<c16',(n,)),('q','<i4',(n,3))])
    f=np.memmap(work/(lab(n,seed)+'.bin'),dtype=dtype,mode='r')
    power=abs(f['z'])**2
    best=np.partition(power,n-7,axis=1)[:,-7:].sum(axis=1)
    results=[]
    for t in (0,96,1536):
        z,Q=f[2*t]['z'],f[2*t]['q']
        graph=getG(Q)
        L=3*np.eye(n)-nx.to_numpy_array(graph,nodelist=list(range(n)))
        w,v=np.linalg.eigh(L)
        az=z[Q].mean(axis=1)
        V=3*np.sum(abs(z[Q]-az[:,None])**2)
        assert abs(V-(6*np.vdot(z,L@z).real-np.linalg.norm(L@z)**2))<1e-10
        optimal=v@(np.exp(-1j*np.pi*w/6)*(v.T@z))
        half=v@(np.exp(-1j*.5*w)*(v.T@z))
        ideal=measure_shift(z,optimal,Q)
        frozen=measure_shift(z,half,Q)
        live=measure_shift(z,f[2*t+1]['z'],Q)
        assert V/9-1e-10<=ideal<=2*V/9+1e-10
        assert abs(ideal-V/9-np.linalg.norm(optimal-az)**2)<1e-10
        assert abs(np.sqrt(frozen)-np.sqrt(ideal))<=(np.pi/6-.5)*np.linalg.norm(L@z)+1e-10
        results.append(dict(n=n,seed=seed,t=t,V=V,ideal=ideal,frozen=frozen,live=live,
                            errorLive=np.linalg.norm(half-f[2*t+1]['z'])))
    return dict(n=n,seed=seed,maxSeven=best.max(),longest=longest(best>=.5),maxNode=power.max()),results

if __name__=='__main__':
    concentration=[];tests=[]
    for n in ns:
        for seed in idsM:
            row,rows=checks(n,seed)
            tests+=rows;concentration.append(row)
        a=[x for x in concentration if x['n']==n]
        print(n,'max seven',max(x['maxSeven'] for x in a),'longest',max(x['longest'] for x in a))
        for t in [0,96,1536]:
            b=[x for x in tests if x['n']==n and x['t']==t]
            print(n,t,*[round(float(np.median([x[k] for x in b])),6) for k in ['V','ideal','frozen','live','errorLive']])
    save('lagcheck.csv',tests)
    save('seven.csv',concentration)
