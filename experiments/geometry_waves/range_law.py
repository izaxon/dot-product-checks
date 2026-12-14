"""Static Green function of the same elastic operator on a grounded cubic box.
Distance read off *after* solving the local equations. No imposed radial ansatz.
"""
from channel import *
def axis(dim,H,mu,r):
    # DST on transverse dimensions. Even modes vanish at the source.
    eig=4*np.sin(np.arange(1,2*H,2)*np.pi/(4*H))**2
    v=np.array([mu**2/K])
    for _ in range(dim-1):v=(v[:,None]+eig).ravel()
    if v.max()==0:return (H-r)/(2*K)
    a=2*np.arcsinh(np.sqrt(v)/2)
    pref=1/(2*K*np.sinh(a)*(1+np.exp(-2*H*a)))
    return np.array([np.mean(pref*np.exp(-j*a)*(-np.expm1(-2*(H-j)*a))) for j in r])

def dense(dim,H,mu):
    m=2*H-1
    t=2*np.eye(m)-np.eye(m,k=1)-np.eye(m,k=-1)
    L=np.zeros((1,1))
    for _ in range(dim):L=np.kron(L,np.eye(m))+np.kron(np.eye(len(L)),t)
    source=np.zeros(len(L))
    source[len(L)//2]=1
    field=np.linalg.solve(mu**2*np.eye(len(L))+K*L,source)
    return field[len(L)//2:len(L)//2+H]

def fitted(r,values,lo,hi):
    m=(r>=lo)&(r<=hi)
    x,y=np.log(r[m]),np.log(values[m])
    b,a=np.polyfit(x,y,1)
    return dict(exponent=float(-b),relative=float(abs(np.exp(a+b*x-y)-1).max()))

def measure(dim,H,mu):
    r=np.arange(82)
    u=axis(dim,H,mu,r)
    radius=r[:-1]+.5
    gradient=-np.diff(u)
    assert np.all(gradient>0)
    # A probe on a two-site chain with zero initial phase bias, held point load eta.
    eta=.001
    delta=np.tanh(eta*u[:-1])-np.tanh(eta*u[1:])
    # Independent finite-time solution of the two-site wave equation at T=.5
    # (diagonalizing a real symmetric 2x2 matrix per observation).
    mats=np.tile([[1.,-1.],[-1.,1.]],(len(delta),1,1))
    mats[:,0,0]-=np.tanh(eta*u[:-1])
    mats[:,1,1]-=np.tanh(eta*u[1:])
    e,V=np.linalg.eigh(mats)
    Z=V@(np.exp(-.5j*e)[:,:,None]*(V.swapaxes(1,2)@np.ones((2,1))/np.sqrt(2)))
    inward=(abs(Z[:,0,0])**2-abs(Z[:,1,0])**2)/2
    # Only use a resolved range above roundoff for finite-time tests.
    m=delta>1e-10
    check=delta/(4+delta**2)*(1-np.cos(np.sqrt(4+delta**2)*.5))
    assert np.max(abs(check-inward))<2e-15
    fit=[fitted(radius,gradient,i,j) for i,j in [(4,12),(8,32),(16,64)]]
    probe=None if mu else fitted(radius,inward,8,32)
    print(dim,H,mu,'slopes',np.round([a['exponent'] for a in fit],6),
          'probe',probe,'ratio',gradient[32]/gradient[8],flush=True)
    return dict(H=H,dim=dim,mu=mu,q=u.tolist(),gradient=gradient.tolist(),
         acceleration=delta.tolist(),probeSignal=np.where(m,inward,0).tolist(),
         fit=fit,probe=probe)

if __name__=='__main__':
    errors=[float(abs(axis(d,4,mu,np.arange(4))-dense(d,4,mu)).max())
            for d in (1,2,3) for mu in (0,1)]
    assert max(errors)<1e-12
    data=[measure(d,H,mu) for H in (256,512,1024) for d in (1,2,3) for mu in (0,1)]
    (root/'range.json').write_text(json.dumps(dict(denseError=errors,tests=data),allow_nan=False,separators=(',',':')))
