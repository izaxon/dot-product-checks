"""Cross-check center motion using integrated bond current and a feedback gain sweep."""
from replay import *
from ladder import step

def sweep(x,sub,drive=False):
    z,q,p=x
    r=abs(abs(z)**2@np.exp(1j*theta))
    f=profile(z)/r[:,None]
    h=.01
    gain=np.linspace(0,1,5)
    def copies(v):return np.broadcast_to(v,(len(gain),3,*v.shape)).copy()
    Z=copies(z)*np.exp(1j*np.array([0,h,-h])[:,None,None]*f)
    Q,R=copies(q),copies(p)
    def model(y,g,drag,freq):
        v,b,c=rhs(y,g,drag,freq)
        # Interpolate accelerations of the unperturbed and perturbed edge states.
        if drive:
            # Mix only the wave source. Retain the local oscillator and stiffness.
            ref=rhs((y[0][-1,0],y[1],y[2]),g,drag,freq)[2]
        else:
            ref=c[-1,0]
        c=gain[:,None,None,None]*c+(1-gain[:,None,None,None])*ref
        return v,b,c
    def current(z,q):
        return 2*((1-.5*np.tanh(q[...,N:]))*z.conj()*np.roll(z,-1,axis=-1)).imag.sum(-1)
    def position(z,axis=None):
        phi=np.angle(abs(z)**2@np.exp(1j*theta))
        return (np.unwrap(phi,axis=axis) if axis is not None else phi)/a
    def sym(v):return (v[:,1]-v[:,2])/(2*h)
    dz=rhs((Z,Q,R),G)[0]
    velocity=(2*(Z.conj()*dz).real@np.exp(1j*theta)/(abs(Z)**2@np.exp(1j*theta))).imag/a
    D=measure(x,np.array([0.]))[1]/r**2
    velocityError=float(abs(sym(velocity)[0]/D-1).max())
    # Integrate current as another RK4 component.
    def augmented(y,*args):
        return (*model(y[:3],*args),current(y[0],y[1]))
    t=(Z,Q,R,np.zeros(Z.shape[:-1]))
    samples=[]
    for j in range(40):
        for i in range(sub//2):t=step(augmented,t,.5/sub,G,0.,2.)
        samples.append((position(t[0]),sym(t[-1])))
    phi=np.stack([m[0] for m in samples])
    X=np.unwrap(np.concatenate((position(Z)[None],phi))*a,axis=0)/a
    center=sym(X[-1]-X[0])/10
    flux=samples[-1][1]/10
    return dict(gain=gain.tolist(),center=center.tolist(),flux=flux.tolist(),velocityError=velocityError,
                fluxSeries=np.round([m[1] for m in samples],9).tolist())
if __name__=='__main__':
    sub=int(sys.argv[1]) if len(sys.argv)>1 else 96
    seeds,x,_,_=select(sub)
    drive=len(sys.argv)>2 and sys.argv[2]=='drive'
    name='drive' if drive else 'gain'
    d=dict(seeds=seeds,**sweep(x,sub,drive))
    for k in ('center','flux'):
        values=np.array(d[k])
        print(k,np.median(values,axis=1),sum(values[-1]>values[0]),sum(np.all(np.diff(values,axis=0)>0,axis=0)))
    print('velocityError',d['velocityError'])
    (root/f'{name}{sub}.json').write_text(json.dumps(d,separators=(',',':'),allow_nan=False))
