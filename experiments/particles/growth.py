"""Linear test of the spatially uniform periodic state, with no damping."""
from ladder import *

def orbit(t,g,N=32,dt=.002):
    # q and p common to all rungs. Each matrix propagates (u,v,dq,dp).
    ell=4*np.sin(np.pi*np.arange(1,N//2+1)/N)**2
    c=g/N
    def linear(x):
        q,p,M=x
        f=np.tanh(q)
        s=1-f*f
        R=np.zeros_like(M)
        R[:,0,1]=ell
        R[:,1,0]=-ell
        R[:,1,2]=s
        R[:,2,3]=2.
        R[:,3,0]=4*c*s
        R[:,3,2]=-2*(1+2*c*s*f)
        return 2*p,2*(c*s-q),R@M
    x=(0.,0.,np.tile(np.eye(4),(N//2,1,1)))
    i=0
    while i*dt<10:
        y=step(linear,x,dt)
        if x[1]<0<=y[1]:
            lo=0.
            hi=dt
            for _ in range(40):
                mid=.5*(lo+hi)
                if step(linear,x,mid)[1]<0:lo=mid
                else:hi=mid
            Q,P,W=step(linear,x,hi)
            assert abs(Q)+abs(P)<1e-8
            T=i*dt+hi
            growth=np.log(np.max(abs(np.linalg.eigvals(W)),axis=1))/T
            return T,W,growth
        i+=1
        x=y
    raise RuntimeError()

def check():
    N=32
    g=12
    T,W,G=orbit(None,g,N)
    other=orbit(None,g,N,.001)
    assert np.max(abs(G-other[2]))<1e-6
    m=int(np.argmax(G))+1
    # Compare one and several periods against infinitesimal phase perturbations.
    a=1e-7
    z,q,p=start(N,[0,0],noise=0.)
    z[1]*=np.exp(1j*a*np.cos(2*np.pi*m*np.arange(N)/N))
    y=evolve((z,q,p),g,frames=8,dt=T,sub=500)
    v=y[0][:,1]/y[0][:,0]-1
    def amplitude(b):return np.fft.fft(b,axis=1)[:,m].real*2/(a*N)
    measured=np.stack([amplitude(v.real),amplitude(v.imag),
                       amplitude(y[1][:,1,:N]),amplitude(y[2][:,1,:N])],axis=1)
    target=np.array([np.linalg.matrix_power(W[m-1],i)[:,1] for i in range(len(v))])
    errors=np.linalg.norm(target-measured,axis=1)/np.linalg.norm(target,axis=1)
    print('period',T,'exponents',G,'fastest',m,'errors',errors,flush=True)
    assert max(errors)<1.e-4
    # Independent random phase test, holding the ladder and coupling fixed.
    seeds=np.arange(100,132)
    x=start(N,seeds,noise=1e-7)
    Y=evolve(x,g,frames=8,dt=T,sub=400)
    P=abs(Y[0])**2
    power=abs(np.fft.fft(P,axis=2)[:,:,1:N//2+1])**2
    median=np.median(power[-1],axis=0)
    print('median mode',np.argmax(median)+1,'winners',np.bincount(np.argmax(power[-1],axis=1)+1))
    # Exactly uniform solution and a noisy realization, fixed versus active.
    x=start(N,[0],noise=0)
    U=evolve(x,g,frames=200,dt=.1,sub=8)
    err=float(np.max(abs(abs(U[0])**2-1/N)))
    assert err<1e-10
    result=dict(period=T,rates=G.tolist(),mode=m,linearCheck=errors.tolist(),
                uniformDrift=err,medianPower=median.tolist(),
                winners=(1+np.argmax(power[-1],axis=1)).tolist())
    (root/'growth.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':check()
