"""Probe whole circulating packets with a static potential, using integrated flux."""
from restore import np,sys,json,root,ch,step,window,K,G,F

def right(a):return np.roll(a,-1,-1)
def incoming(J):return np.roll(J,1,-1)-J
def rate(y,V):
    dz,*other=ch.rhs(y,1,K,1)
    return (dz+1j*V*y[0],*other)

def densities(y,V):
    z,q,p,u,v=y
    P=abs(z)**2
    site=(2-np.tanh(q)-V)*P+(q*q+p*p)/(2*G)
    bond=(1-.5*np.tanh(u))*abs(ch.diff(z))**2+(u*u+v*v)/G+K/(2*G)*ch.diff(q)**2
    return np.stack([P,site+(bond+np.roll(bond,1,-1))/2])

def flux(y,dy):
    z,q,p,u,v=y
    w=1-.5*np.tanh(u)
    dz=dy[0]-2j*z
    dq=dy[1]
    J=2*w*(z.conj()*right(z)).imag
    wave=w*(ch.diff(z).conj()*(dz+right(dz))).real
    net=K/(2*G)*ch.diff(q)*(dq+right(dq))
    return np.stack([J,wave+net])

def transport(state,V,mass):
    y=state[:5]
    dy=rate(y,V)
    return (*dy,flux(y,dy).sum(-1)/mass)

def residual(y,V):
    dy=rate(y,V)
    h=1e-6
    def rho(dt):return densities(tuple(a+dt*b for a,b in zip(y,dy)),V)
    return abs((rho(h)-rho(-h))/(2*h)-incoming(flux(y,dy))).max()

def run(data,sub,field):
    y=tuple(np.stack([data[k]]*2) for k in 'zqpuv')
    k=2*np.pi/32
    shape=np.sin(k*np.arange(-16,16))/k
    V=np.array([1.,-1.])[:,None,None]*field*shape
    m=densities(y,V).sum(-1)
    np.testing.assert_allclose(m[1],ch.energy(y,1,K,1)-(V*abs(y[0])**2).sum(-1))
    v0=flux(y,rate(y,V)).sum(-1)/m
    def odd(a):return (a[:,0]-a[:,1])/2
    def speed(h):
        r=step(rate,y,h,V)
        return flux(r,rate(r,V)).sum(-1)/m
    def accel(h):return odd(speed(h)-speed(-h))/(2*h*field)
    a=accel(.0001)
    err=abs(a-accel(.00005)).max()
    state=(*y,0*m)
    drift=balance=0.
    trace=[]
    compact=[]
    for i in range(6*sub+1):
        if i:state=step(transport,state,.5/sub,V,m)
        if i%(sub//2):continue
        y=state[:5]
        drift=max(drift,abs(densities(y,V).sum(-1)-m).max())
        balance=max(balance,residual(y,V))
        compact.append(window(abs(y[0])**2).max(-1))
        trace.append(odd(state[5]-(i*.5/sub)*v0))
    z,q,p,u,v=(data[key] for key in 'zqpuv')
    gradient=abs(z)**2 @ np.cos(k*np.arange(-16,16))
    bonds=2*(1-.5*np.tanh(u))*(z.conj()*right(z)).real
    prediction=bonds @ (right(shape)-shape)
    return dict(gradient=gradient.tolist(),prediction=prediction.tolist(),response=a.tolist(),derivativeError=err,trace=np.array(trace).tolist(),
                compact=np.array(compact).tolist(),drift=drift,balance=balance,
                velocity=v0.tolist(),energy=m[1].tolist())

if __name__=='__main__':
    sub=int(sys.argv[1])
    with np.load(sys.argv[2]) as d:
        result=dict(seeds=d['seeds'].tolist(),profileError=float(d['error']),
                    formationDrift=float(d['drift']),full=run(d,sub,F),half=run(d,sub,F/2))
    (root/f'ring{sub}.json').write_text(json.dumps(result,allow_nan=False))
    r=result['full']
    print(sub,np.round(r['response'],4),r['balance'],r['drift'],r['derivativeError'])
    print('t3',np.round(r['trace'][-1],5),'M7',np.min(r['compact'],axis=(0,1)))
