"""An invariant family invisible to passive D,J observations."""
from observe import np,step,advance,energy,norm,overlap,F,root,json

def build(repeats=5,amplitude=.3,zero=False):
    pattern=[1.,0.,-1.,0.] if zero else [1.,1.,0.,-1.,-1.,0.]
    z=np.tile(pattern,repeats).astype(complex)
    z/=np.linalg.norm(z)
    z=np.stack([z,z])
    q=amplitude*(abs(z)==0)*np.array([1.,-1.])[:,None]
    return z,q,0*q,0*q,0*q

def probe(sub=100,repeats=5,amplitude=.3,field=F,zero=False):
    y=build(repeats,amplitude,zero)
    m=norm(y[0]);H=energy(y,1)
    f=np.array([field,-field,0.])[:,None,None]
    state=tuple(np.stack([a]*3) for a in y)+(0.,np.zeros((3,2)))
    passive=work=drift=0.
    trace=[]
    for i in range(6*sub+1):
        if i:state=step(advance,state,.5/sub,f)
        if i%(sub//10):continue
        C=overlap(state[:5])
        t,x=state[5:]
        passive=max(passive,abs(C[2]-int(not zero)).max())
        drift=max(drift,abs(norm(state[0])-m).max())
        work=max(work,abs(energy(state[:5],np.exp(1j*f*t))-H-f[...,0]*x).max())
        trace.append(((x[0]-x[1])/(2*m)).tolist())
    return dict(N=y[0].shape[-1],amplitude=amplitude,field=field,energy=H.tolist(),trace=trace,
                passive=passive,work=work,drift=drift)

if __name__=='__main__':
    alt=probe(200,8,zero=True)
    r=probe(200)
    print(r['passive'],r['work'],r['drift'],r['energy'])
    x=np.array(r['trace'])
    for i in (1,2,5,10,20,40,60):
        print(i*.05,x[i],np.diff(x[i])/x[i].mean(),np.diff(x[i])/(F*(i*.05)**4))
    (root/'blind.json').write_text(json.dumps(dict(main=r,zero=alt),allow_nan=False))
