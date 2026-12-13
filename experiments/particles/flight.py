"""One exploratory run, resolution check, and branching tests after formation."""
from full import *
from survey import fixed,score
def path(P):
    N=P.shape[-1]
    circular=P@np.exp(2j*np.pi*np.arange(N)/N)
    return np.unwrap(np.angle(circular))*N/(2*np.pi),abs(circular)
def describe(P):
    pos,mag=path(P)
    m=window(P).max(axis=-1)
    dif=int(np.rint(pos[-1]-pos[0]))
    aligned=np.roll(P[0],dif)
    return dict(minMass=float(m.min()),avgMass=float(m.mean()),maxMass=float(m.max()),
                delta=float(pos[-1]-pos[0]),minMod=float(mag.min()),
                endpointOverlap=float(np.sqrt(P[-1]*aligned).sum()),
                first=float(m[0]),last=float(m[-1]))
def save(x):
    z,q,p=x
    P=abs(z)**2
    pos,mag=path(P)
    return dict(P=np.round(P,9).tolist(),rungs=np.round(1-.5*np.tanh(q[:,:32]),8).tolist(),
                mass=window(P).max(axis=-1).tolist(),eff=(1/(P**2).sum(axis=-1)).tolist(),
                pos=pos.tolist(),mag=mag.tolist())

def flight(sub=96):
    x=start(32,[0])
    y=evolve(x,12,frames=800,sub=sub)
    z,q,p=state=[v[:,0] for v in y]
    P=abs(z)**2
    d=describe(P[600:])
    k=np.argmax(abs(P-np.roll(P,1,axis=-1)))
    d.update(energy=float(np.ptp(H(state,12))),norm=float(max(abs(P.sum(axis=1)-1))),score=score(P))
    print(sub,d,flush=True)
    return state,d

def branches(x,sub):
    z,q,p=[a[600] for a in x]
    zz=np.tile(z,(6,1))
    # Rephase only the wave in two runs after formation.
    zz[4]*=np.exp(2j*np.pi*np.arange(32)/32)
    zz[5]*=np.exp(-2j*np.pi*np.arange(32)/32)
    Q=np.array([q,q,0*q,0*q,q,q])
    R=np.array([p,0*p,0*p,0*p,p,p])
    def branch_rhs(x,g,drag,freq):
        v=rhs(x,g,drag,freq)
        for t in v[1:]:t[1:3]=0
        return v
    y=evolve((zz,Q,R),12,frames=200,sub=sub,f=branch_rhs)
    out={}
    for i,name in enumerate(['live','frozen','flat','restart','plus','minus']):
        s=[col[:,i] for col in y]
        P=abs(s[0])**2
        report=describe(P)
        print(name,report,flush=True)
        out[name]=dict(**save(s),diag=report)
    return out

if __name__=='__main__':
    y,d=flight(96)
    lower,c=flight(48)
    b=branches(y,96)
    dyn=save(y)
    assert np.max(abs(np.array(dyn['P'])[600:]-np.array(b['live']['P'])))<1e-8
    stat=fixed(start(32,[0]))[:,0]
    ctrl=abs(y[0])**2
    diag=dict(high=d,low=c,maxProbDiff=float(np.max(abs(ctrl-abs(lower[0])**2))),
              maxMassDiff=float(np.max(abs(window(ctrl).max(axis=1)-window(abs(lower[0])**2).max(axis=1)))))
    print('check',diag['maxProbDiff'],diag['maxMassDiff'])
    out=dict(diag=diag,dynamic=dyn,branch=b,static=np.round(stat,9).tolist())
    (root/'flight.json').write_text(json.dumps(out,separators=(',',':'),allow_nan=False))
