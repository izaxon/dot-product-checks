"""Two normalized sources with nonlinear static backreaction and a released two-site probe."""
from range_law import *

def matrices(dim,H,mu,r):
    # G(i,j) for the three occupied sites (0,r,r+1). Both sources feel the boundary.
    x=np.array([0,r,r+1])
    i=np.minimum.outer(x,x)
    j=np.maximum.outer(x,x)
    if dim==1 and not mu:return (H+i)*(H-j)/(2*K*H)
    eig=4*np.sin(np.arange(1,2*H,2)*np.pi/(4*H))**2
    v=np.array([mu**2/K])
    for _ in range(dim-1):v=(v[:,None]+eig).ravel()
    a=2*np.arcsinh(np.sqrt(v)/2)
    pref=1/(2*K*np.sinh(a)*(-np.expm1(-4*H*a)))
    def at(m,n):
        return np.mean(pref*np.exp(-a*(n-m))*(-np.expm1(-2*a*(H+m)))*(-np.expm1(-2*a*(H-n))))
    return np.array([
        [at(i[p,q],j[p,q]) for p in range(3)] for q in range(3)])

def static(U,source):
    # Solve q=Gmatrix @ (g P sech^2(q)); all three unknowns are scalar deformations.
    q=np.zeros(3)
    for iteration in range(80):
        b=G*np.array([source,.5,.5])/np.cosh(q)**2
        F=q-U@b
        if max(abs(F))<2e-13:return q
        J=np.eye(3)+U*(2*b*np.tanh(q))
        update=np.linalg.solve(J,F)
        q-=update/max(1,np.max(abs(update)))
    raise RuntimeError('stationary residual too large')

def trial(dim,H,mu):
    arr=[]
    for r in range(4,65):
        M=matrices(dim,H,mu,r)
        row=[]
        for src in (0,1):
            q=static(M,src)
            row.append(float(np.tanh(q[1])-np.tanh(q[2])))
        arr.append(row)
    u=np.array(arr)
    R=np.arange(4,65)+.5
    response=u[:,1]-u[:,0]
    fit=None if mu else [fitted(R,response,lo,hi) for lo,hi in [(8,32),(16,64)]]
    print('receiver',dim,H,mu,np.round(response[[4,12,28]],12),fit,flush=True)
    return dict(dim=dim,H=H,mu=mu,alone=u[:,0].tolist(),both=u[:,1].tolist(),
                response=response.tolist(),fit=fit)
if __name__=='__main__':
    data=[trial(d,H,mu) for H in (128,256,512) for d in (1,2,3) for mu in (0,1)]
    (root/'receiver.json').write_text(json.dumps(data,separators=(',',':'),allow_nan=False))
