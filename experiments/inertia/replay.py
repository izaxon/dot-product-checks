"""Prospective test. Selection uses only history up to t=300.
Primary comparison: signed displacement response after 10 time units, k=.01,
live vs common unperturbed edge trajectory vs frozen. No post-selection.
"""
from response import *

def select(sub):
    seeds=np.arange(300,364)
    y=evolve(start(N,seeds),G,frames=600,sub=sub)
    P=abs(y[0][-41:])**2
    M=window(P).max(-1).min(0)
    R=abs(P[-1]@np.exp(1j*theta))
    mask=(M>=.5)&(R>=.35)
    return seeds[mask].tolist(),tuple(v[-1,mask] for v in y),M.tolist(),R.tolist()

def experiment(x,sub):
    z,q,p=x
    # Generator is the exact first variation of the circular center X.
    r=abs(abs(z)**2@np.exp(1j*theta))
    f=profile(z)/r[:,None]
    h=np.array([.005,.01,.02])
    k=np.r_[0,h,-h]
    n=len(z)
    def copies(v):return np.broadcast_to(v,(3,len(k),*v.shape)).copy()
    Z=copies(z)*np.exp(1j*k[:,None,None]*f)
    Q,R=copies(q),copies(p)
    R[2]=0
    x0=(Z,Q,R)
    # live, replay, frozen blocks. In replay all edge variables copy the
    # unperturbed live block at every RK stage. No interpolation or lag.
    def model(y,g,drag,freq):
        v,b,c=rhs(y,g,drag,freq)
        for t in (b,c):
            t[1]=t[0,0]
            t[2]=0
        return v,b,c
    y=evolve(x0,G,frames=80,dt=.25,sub=sub//2,f=model)
    P=abs(y[0])**2
    C=P@np.exp(1j*theta)
    A=np.unwrap(np.angle(C),axis=0)/a
    A-=A[:1].copy()
    M=window(P).max(-1)
    E=H(y,G)
    D=measure(x,k)[1]/r**2
    K=(E[0,0,1:4]+E[0,0,4:]-2*E[0,0,0])/h[:,None]**2
    err=abs(y[0][:,1,0]-y[0][:,0,0]).max()
    assert err<1e-11
    # For externally replayed edges work is exchanged with an external drive.
    result=dict(h=h.tolist(),slope=D.tolist(),curvature=K.tolist(),
       drift=float(np.ptp(E[:,[0,2]],axis=0).max()),norm=float(abs(P.sum(-1)-1).max()),
       replayError=float(err))
    for j,key in enumerate(('live','replay','frozen')):
        V=(A[1:,j,1:4]-A[1:,j,4:])/(2*h[None,:,None]*np.arange(1,len(A))[:,None,None]*.25)
        result[key]=dict(series=np.round(V[:,1],8).tolist(),
          response={str(t):V[t*4-1].tolist() for t in (1,5,10,20)},
          minM=M[:41,j,[2,5]].min(axis=(0,1)).tolist(),
          minR=abs(C[:41,j,[2,5]]).min(axis=(0,1)).tolist())
    return result

if __name__=='__main__':
    sub=int(sys.argv[1]) if len(sys.argv)>1 else 96
    seeds,x,m,r=select(sub)
    print(seeds,flush=True)
    data=dict(seeds=seeds,sub=sub,history=m,initialR=r,**experiment(x,sub))
    (root/f'replay{sub}.json').write_text(json.dumps(data,separators=(',',':'),allow_nan=False))
