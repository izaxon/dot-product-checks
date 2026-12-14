"""Paired releases with identical densities, energies, currents and initial position."""
from prepare import *
from channel import G
F=.015
labels=['plain','edgeX','edgeY','altX','altY']
def patterns():
    z=np.array([1.,3.,4.,3.,1.])/6
    base=np.outer(z,z)
    edge=np.array([-1,1,1,1,-1.])
    alt=np.array([1,-1,1,-1,1.])
    return np.stack([base,base*edge,base*edge[:,None],base*alt,base*alt[:,None]])
def forward(z,axis):return z-np.roll(z,-1,axis)
def adj(z,axis):return z-np.roll(z,1,axis)
def edges(z):return np.stack([forward(z,-1),forward(z,-2)])
def divergence(u):return adj(u[0],-1)+adj(u[1],-2)

def model(state,mobile):
    z,q,p,u,v=state
    dz=edges(z)
    b=np.tanh(u)
    f=np.tanh(q)
    wave=-1j*(divergence((1-.5*b)*dz)-f*z)
    if not mobile:return wave,0*q,0*p,0*u,0*v
    return wave,2*p,2*(G*(1-f*f)*abs(z)**2-K*divergence(edges(q))),2*v,2*(.25*G*(1-b*b)*abs(dz)**2-u)
def H(state):
    z,q,p,u,v=state
    return (((2-np.tanh(q))*abs(z)**2+(p*p+K*(edges(q)**2).sum(0))/(2*G)).sum((-2,-1))+
            ((1-.5*np.tanh(u))*abs(edges(z))**2+(u*u+v*v)/G).sum((0,-2,-1)))

def simulate(sub,n=49,scale=1.):
    # The field is linear in the central square, continued periodically away from it.
    c=n//2
    x=np.arange(n)-c
    z=np.zeros((2,5,n,n),complex)
    z[:,:,c-2:c+3,c-2:c+3]=patterns()
    X=np.sign(x)*np.minimum(abs(x),c-abs(x))
    q=np.arctanh(np.ones_like(z.real)*F*scale*np.array([1,-1])[:,None,None,None]*X)
    u=edges(q)*0
    start=z,q,0*q,u,0*u
    bond=(z.conj()*np.roll(z,-1,-1)).sum((-1,-2))
    h=.001
    def kick(k):
        w=z*np.exp(1j*x*k)
        return 2*(w.conj()*np.roll(w,-1,-1)).imag.sum((-2,-1))
    E0=H(start)
    out=dict(D=(2*bond[0].real).tolist(),velocity=kick(0)[0].tolist(),
             kick=((kick(h)-kick(-h))/(2*h))[0].tolist(),energy=E0[0].tolist())
    for mobile,name in [(True,'live'),(False,'held')]:
        y=start
        drift=norm=border=0.
        total=30*sub
        positions=[]
        early=[]
        for i in range(total+1):
            if i:y=step(model,y,.1/sub,mobile)
            if i in (1,2) or i%sub==0:
                P=abs(y[0])**2
                norm=max(norm,abs(P.sum((-2,-1))-1).max())
                drift=max(drift,abs(H(y)-E0).max())
                border=max(border,P[...,0].max(),P[...,-1].max())
                shift=.5*((P[0]-P[1])*x).sum((-2,-1))
                if i in (1,2):early.append(2*shift/(i*.1/sub)**2/(F*scale))
                if i%sub==0:positions.append(shift)
        estimates=(4*early[0]-early[1])/3
        out[name]=dict(measured=estimates.tolist(),positions=np.array(positions).tolist(),
                       drift=float(drift),norm=float(norm),border=float(border))
        print(sub,name,'measured',estimates.round(8),'shift t=1,2,3',np.array(positions)[10::10].round(5),'drift',drift,'norm',norm,'border',border,flush=True)
    return out
if __name__=='__main__':
    sub=int(sys.argv[1])
    data=simulate(sub)
    (root/f'orientation{sub}.json').write_text(json.dumps(data,separators=(',',':'),allow_nan=False))
