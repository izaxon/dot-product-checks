"""Uniform time-dependent phase on ALL links, including the closing bond."""
from form import np,sys,json,Path,root,ch,step,window,G,K,F

def right(x):return np.roll(x,-1,-1)
def left(x):return np.roll(x,1,-1)
def norm(z):return (abs(z)**2).sum(-1)
def weight(u):return 1-.5*np.tanh(u)

def phase(t,f):return np.exp(1j*t*f)
def current(z,u,U):
    return 2*weight(u)*(z.conj()*U*right(z)).imag

def evolution(y,U):
    z,q,p,u,v=y
    b=np.tanh(u)
    g=np.tanh(q)
    d=z-U*right(z)
    a=(1-.5*b)*d
    return (-1j*(a-left(U.conj()*a)-g*z),2*p,
            2*(G*(1-g*g)*abs(z)**2-q-K*ch.div(ch.diff(q))),
            2*v,2*(.25*G*(1-b*b)*abs(d)**2-u))

def energy(y,U):
    z,q,p,u,v=y
    return ((2-np.tanh(q))*abs(z)**2+weight(u)*abs(z-U*right(z))**2+
            (p*p+q*q+K*ch.diff(q)**2+2*(u*u+v*v))/(2*G)).sum(-1)

def advance(state,f,cut=False,offset=0.):
    z,q,p,u,v,t,X=state
    U=phase(t,f)*np.exp(1j*offset)
    if cut: # Independent gauge check, phase concentrated on the closing link.
        j=np.arange(z.shape[-1])
        U=U**(len(j)*(j==len(j)-1))
    dz,*other=evolution(state[:5],U)
    if cut:dz+=1j*f*j*z
    return (dz,*other,1.,current(z,u,U).sum(-1))

def parts(y):
    z,_,_,u,_=y
    m=norm(z)
    R=(z.conj()*right(z)).real
    B=abs(z)*abs(right(z))
    amp=norm(ch.diff(abs(z)))/m
    angle=2*(B-R).sum(-1)/m
    net=(np.tanh(u)*R).sum(-1)/m
    D=2*(weight(u)*R).sum(-1)/m
    return np.stack([D,amp,angle,net])

def zero_flow(y):
    # Rotate the common link phase, leaving all five fields unchanged.
    z,q,p,u,v=y
    overlap=2*(weight(u)*z.conj()*right(z)).sum(-1)/norm(z)
    offset=-np.angle(overlap)[:,None]
    f=np.array([F,-F])[:,None,None]
    state=tuple(np.stack([a,a]) for a in y)+(0.,np.zeros((2,len(z))))
    def speed(h):
        Z,_,_,U,_,t,_=step(advance,state,h,f,False,offset)
        return current(Z,U,np.exp(1j*(t*f+offset))).sum(-1)/norm(z)
    def slope(h):
        a,b=(speed(h)-speed(-h))/(2*h)
        return (a-b)/(2*F)
    return dict(flow=overlap.imag.tolist(),offset=offset[:,0].tolist(),
                radius=abs(overlap).tolist(),zeroResidual=abs(speed(0)).max(),
                zeroResponse=((4*slope(.0001)-slope(.0002))/3).tolist())

def measure(y,sub):
    f=np.array([F,-F,F/2,-F/2,0.])[:,None,None]
    m=norm(y[0])
    state=tuple(np.stack([a]*len(f)) for a in y)+(0.,np.zeros((len(f),len(m))))
    H0=energy(y,1)
    def paired(x):return (x[::2][:2]-x[1::2])/2
    def speed(h):
        z,q,p,u,v,t,X=step(advance,state,h,f)
        return paired(current(z,u,phase(t,f)).sum(-1)/m)
    def accel(dt):return (speed(dt)-speed(-dt))/(2*dt*f[:4:2,0,:])
    a=accel(.0002)
    a=(4*accel(.0001)-a)/3
    work=drift=0.
    dt=.5/sub
    trace=[]
    compact=[]
    resting=[]
    for i in range(20*sub+1):
        if i:state=step(advance,state,dt,f)
        if i%(sub//2):continue
        z,q,p,u,v,t,X=state
        drift=max(drift,abs(norm(z)-m).max())
        work=max(work,abs(energy(state[:5],phase(t,f))-H0-f[...,0]*X).max())
        trace.append(paired(X)/m)
        compact.append(window(abs(z[:2])**2).max(-1).min(0)/m)
        resting.append(parts(tuple(r[-1] for r in state[:5]))[0])
    return dict(measured=a.tolist(),trace=np.array(trace).tolist(),compact=np.array(compact).tolist(),
                resting=np.array(resting).tolist(),work=work,drift=drift)

def run(sub,folder):
    sources=[]
    selection=[]
    for first in range(400,720,64):
        with np.load(folder/f'formed-{first}-{sub}.npz') as raw:
            sources.append(dict(raw))
            if first>400:
                selection.append(dict(first=first,low=raw['low'].tolist(),r=raw['r'].tolist()))
    def stack(key):return np.concatenate([r[key] for r in sources])
    y=tuple(stack(key) for key in 'zqpuv')
    D=parts(y)
    out=dict(sub=sub,seeds=stack('seeds').tolist(),selection=selection,field=F,
             formationDrift=max(float(d['drift']) for d in sources),
             parts=D.tolist(),**zero_flow(y),**measure(y,sub))
    print(sub,out['seeds'],out['work'],out['drift'],abs(out['measured']-D[0]).max())
    (root/f'run{sub}.json').write_text(json.dumps(out,allow_nan=False,separators=(',',':')))

if __name__=='__main__':run(int(sys.argv[1]),Path(sys.argv[2]))
