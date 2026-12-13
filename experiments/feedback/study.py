"""Main three strengths, a global-clock control, all-node sweep and echo."""
from model import *
def split(y,g,dt):
    # Second order reversible composition. Harmonic half step, exact wave
    # subflow and its impulse on oscillator momentum, harmonic half step.
    z,q,p=y
    q,p=release(q,p,dt/2)
    ell,U=np.linalg.eigh((D.T*weight(q))@D)
    c=U.T@z
    gap=(ell[:,None]-ell[None,:])*dt/2
    J=(c[:,None]*c.conj()[None,:]*np.exp(-1j*gap)*np.sinc(gap/np.pi)).real*dt
    B=D@U
    p=p+omega*g*a*(1-np.tanh(q)**2)*((B@J)*B).sum(axis=1)
    z=U@(np.exp(-1j*dt*ell)*c)
    q,p=release(q,p,dt/2)
    return z,q,p

def check_echo(g=4,sub=4):
    b=1/(2-2**(1/3))
    def advance(y):
        path=[y]
        for j in range(160):
            for _ in range(sub):
                for coef in (b,1-2*b,b):y=split(y,g,.05*coef/sub)
            path.append(y)
        return tuple(np.stack(col) for col in zip(*path))
    x0=tuple(t[0] for t in init([0]))
    x=advance(x0)
    z,q,p=[t[-1] for t in x]
    full=advance((z.conj(),q,-p))
    wave=advance((z.conj(),q,p))
    E,B=energy(x,g)
    ret=abs(full[0][:,0])**2
    only=abs(wave[0][:,0])**2
    err=max(np.max(abs(traj[-1]-start)) for traj,start in zip(full,x0))
    assert err<1e-9
    return x,dict(full=ret.tolist(),only=only.tolist(),err=float(err),
                  relativeDrift=float(max(abs(E+B-E[0]))/E[0]))

def peak(x):return float(np.max(abs(x)))
def values(x):return np.round(x,9).tolist()
def main():
    t=np.arange(161)*.05
    runs=[]
    for g in [0,1,4,12]:
        start=init([0])
        x=integrate(start,g,sub=40)
        coarse=integrate(start,g,sub=20)
        z,q,p=x
        w=weight(q)
        lengths=w**(-.5)
        K=curvature(w)
        K0=K[0]
        A=analyze(x,g,t)
        E,S=energy(x,g)
        error=peak(E+S-E[0])/float(E[0,0])
        assert error<1e-7
        diag=dict(maxTV=peak(A['TV']),avgTV=float(A['TV'][1:].mean()),
            maxUniform=peak(A['meanTV']),maxTransfer=peak(A['transfer']),
            normError=peak(np.sum(abs(z)**2,axis=-1)-1),energyError=error,
            constantMode=peak(z.sum(axis=-1)-1),maxEdgeShare=peak(S)/float(E[0,0]),
            minLength=float(lengths.min()),maxLength=float(lengths.max()),
            maxAngleChange=peak(K-K0)*180/np.pi,curvatureError=peak(K.sum(axis=-1)-4*np.pi),
            endpoint=float(abs(z[-1,0,0])**2),
            changeOnRefinement=peak(abs(z)**2-abs(coarse[0])**2))
        if g==0:assert diag['maxTV']<1e-7
        if g==4:
            split_run,echo=check_echo(g)
            diag['splitDifference']=max(peak(y[:,0]-r) for y,r in zip(x,split_run))
            # Independent RK4 check of the imperfect echo after phase conjugation.
            back=integrate((z[-1].conj(),q[-1],p[-1]),g,sub=40)
            diag['echoDifference']=peak(abs(back[0][:,0,0])**2-echo['only'])
            assert max(diag['echoDifference'],diag['splitDifference'])<1e-5
            print('echo',echo['full'][-1],echo['only'][-1],echo['err'],echo['relativeDrift'])
        print(g,diag,flush=True)
        runs.append(dict(g=g,diagnostics=diag,
                         **{k:values(v[:,0]) for k,v in A.items()},
                         edgeShare=values(S[:,0]/E[0,0]),K=values(np.rad2deg(K[:,0])),
                         w=values(w[:,0])))
    # Same protocol at all 29 launch nodes. Fixed, dimensionless parameters.
    sweep=[]
    for g in [1,4,12]:
        x=integrate(init(range(n)),g,sub=20)
        A=analyze(x,g,t)
        S=energy(x,g)
        prob=A['prob']
        static=A['static']
        hold=lambda v:v[1:,np.arange(n),np.arange(n)].mean(axis=0)
        delta=hold(prob)-hold(static)
        peakTv=A['TV'].max(axis=0)
        print('sweep',g,'TV',np.percentile(peakTv,[0,50,100]),'more at source',sum(delta>0),'return range',min(delta),max(delta),'drift',peak((S[0]+S[1])/S[0][0]-1),flush=True)
        sweep.append(dict(g=g,peakTV=peakTv.tolist(),deltaReturn=delta.tolist(),drift=peak((S[0]+S[1])/S[0][0]-1)))
    (root/'study.json').write_text(json.dumps(dict(runs=runs,echo=echo,sweep=sweep),
                                            separators=(',',':'),allow_nan=False))
if __name__=='__main__':main()
