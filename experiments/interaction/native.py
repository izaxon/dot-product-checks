"""Intervene on A in the original single-field model. Track a passive component B.
Also compare total density under live vs exactly replayed geometry for the same input.
"""
from model import *
import ladder
from double import two

def run(sub):
    seeds=[204,205,211]
    n=64
    Y=ladder.evolve(ladder.start(n,seeds),24,frames=600,sub=sub)
    z,q,p=[a[-1] for a in Y]
    m,ab=two(abs(z)**2)
    assert np.all(m>=.25)
    print(sub,ab,m,flush=True)
    # Test both directions. Convention: pick positive direction A->B if along <=32.
    z,q,p=[np.repeat(a,2,axis=0) for a in (z,q,p)]
    c=np.vstack([ab,ab[:,::-1]]).reshape(2,3,2).transpose(1,0,2).reshape(6,2)
    def delta(j):return (np.arange(n)-j[:,None]+32)%64-32
    u,v=map(delta,c.T)
    A,B=abs(u)<=3,abs(v)<=3
    assert not np.any(A&B)
    # Each run has identical wave amplitudes at t=300. The phase changes only on A.
    wave=np.stack([z,z*np.exp(.3j*A*u),z*np.exp(.3j*A*u)])
    tag=np.broadcast_to(z*B,wave.shape).copy()
    def solve(x,g,drag,freq):
        wave,tag,q,p=x
        dz,b,d=ladder.rhs((wave,q,p),g,drag,freq)
        dt=ladder.rhs((tag,q,p),g,drag,freq)[0]
        # Third arm replays q,p of the unperturbed wave at every substep.
        for r in (b,d):r[2]=r[0]
        return dz,dt,b,d
    x=(wave,tag,*[np.broadcast_to(k,(3,)+k.shape).copy() for k in (q,p)])
    W,T,Q,R=ladder.evolve(x,24,frames=80,dt=.25,sub=sub//2,f=solve)
    P=abs(T)**2
    P/=P.sum(axis=-1,keepdims=True)
    tv=.5*abs(P[:,1]-P[:,2]).sum(-1)
    # Region is selected once, before the intervention.
    def local(value):return (value*B).sum(axis=-1)
    O=abs(W)**2
    live=local(O[:,1])-local(O[:,0])
    direct=local(O[:,2])-local(O[:,0])
    net=local(O[:,1])-local(O[:,2])
    wdiff=np.max(abs(np.tanh(Q[:,1,:,:n])-np.tanh(Q[:,2,:,:n]))*B,axis=-1)*.5
    drift=np.ptp(ladder.H((W[:,:2],Q[:,:2],R[:,:2]),24),axis=0).max()
    err=abs(T[:,2]-T[:,0]).max()
    assert err<1e-12
    out=dict(seeds=np.repeat(seeds,2).tolist(),ab=c.tolist(),massB=local(abs(z)**2).tolist(),
        drift=float(drift),replayError=float(err),normError=float(abs(O.sum(-1)-1).max()))
    for key,value in dict(tv=tv,net=net,direct=direct,live=live,weight=wdiff).items():
        out[key]=value.tolist()
        print(key,np.round(value[[20,40,60,80]],6),flush=True)
    return out
if __name__=='__main__':
    sub=int(sys.argv[1])
    (root/f'native{sub}.json').write_text(json.dumps(run(sub),separators=(',',':'),allow_nan=False))
