"""Equal freely released packets along an axis of a 3D box.
No link between wave halves. Compute acceleration at release, not equilibrium motion.
"""
from receiver import *

def interactions(H,mu,sites):
    # For q=0 at the box boundary x=+/-H, use transverse modes and image terms.
    eig=4*np.sin(np.arange(1,2*H,2)*np.pi/(4*H))**2
    v=mu**2/K+(eig[:,None]+eig).ravel()
    a=2*np.arcsinh(np.sqrt(v)/2)
    pref=1/(2*K*np.sinh(a)*(-np.expm1(-4*H*a)))
    i,j=np.meshgrid(sites,sites)
    D=abs(i-j)
    S=abs(i+j)
    # e^(-aD) - e^(-a(2H-S)) - e^(-a(2H+S)) + e^(-a(4H-D))
    lut={int(k):float(np.mean(pref*np.exp(-a*k))) for k in np.unique(np.stack((D,2*H-S,2*H+S,4*H-D)))}
    get=np.vectorize(lut.__getitem__)
    return get(D)-get(2*H-S)-get(2*H+S)+get(4*H-D)

def equilibrate(M,P):
    q=np.zeros(len(P))
    for _ in range(50):
        b=G*P/np.cosh(q)**2
        residual=q-M@b
        if abs(residual).max()<2e-14:return q
        q-=np.linalg.solve(np.eye(len(q))+M*(2*b*np.tanh(q)),residual)
    raise RuntimeError()

def trial(H,mu,width):
    v=np.hanning(width+2)[1:-1]
    v/=np.linalg.norm(v)
    distances=np.arange(8,66,2)
    sites=np.arange(-35,36)
    U=interactions(H,mu,sites)
    output=[]
    for d in distances:
        a=d//2+np.arange(width)-width//2
        i=np.r_[-a,a]+35
        M=U[np.ix_(i,i)]
        acc=[]
        for present in (0,1):
            q=equilibrate(M,np.r_[present*v*v,v*v])
            # Difference between accelerations due to the rung potential.
            # Other terms cancel by symmetry or subtraction.
            acc.append(float(-2*np.sum(v[1:]*v[:-1]*np.diff(np.tanh(q[width:])))))
        output.append(acc)
    values=np.array(output)
    delta=values[:,1]-values[:,0]
    fit=None if mu else [fitted(distances,delta,l,h) for l,h in [(8,32),(16,64)]]
    print(H,mu,width,delta[[0,4,12,28]],fit,flush=True)
    return dict(H=H,mu=mu,width=width,d=distances.tolist(),alone=values[:,0].tolist(),
            both=values[:,1].tolist(),delta=delta.tolist(),fit=fit)
if __name__=='__main__':
    data=[trial(h,mu,w) for h in (128,256,512) for mu,w in ((0,3),(0,5),(1,5))]
    (root/'twins.json').write_text(json.dumps(data,separators=(',',':'),allow_nan=False))
