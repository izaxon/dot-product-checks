"""Compare carrier phases, and verify the invariant-subspace reduction."""
from survey import *
def controls(sub):
    n=32
    seeds=list(range(100,132))
    u=expand(start(n,seeds*2,twist=np.repeat([0,8],32)))
    u[0][:,n:]*=-1
    # In-phase manifold. Remove the rotating frame shift for the zero mode.
    def f(x,*args):
        dz,q,p=fullrhs(x,*args)
        dz[:32]-=2j*x[0][:32]
        return dz,q,p
    y=evolve(u,12,frames=800,sub=sub,f=f)
    P=pairprob(y[0])
    E=fullH(y,12)
    out={}
    for name,i in [('same',0),('circulating',32)]:
        k=slice(i,i+32)
        d=group(P[:,k])
        d.update(drift=float(np.ptp(E[:,k],axis=0).max()),startEnergy=np.percentile(E[0,k],[0,50,100]).tolist())
        out[name]=d
    return out
if __name__=='__main__':
    x=start(32,[0,101,102])
    a=evolve(x,12,frames=160,sub=48)
    b=evolve(expand(x),12,frames=160,sub=48,f=fullrhs)
    diff=[float(abs(i-j).max()) for i,j in zip(expand(a),b)]
    print(diff,flush=True)
    assert max(diff)<1.e-7
    d=dict(error=diff,coarse=controls(48),fine=controls(96))
    (root/'control.json').write_text(json.dumps(d,indent=1))
