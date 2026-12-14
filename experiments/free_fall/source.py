"""Check the phase twins in a 3D geometry prepared by an actual isolated source."""
from orientation import *
from twins import equilibrate,interactions

def green(H,xy):
    # Dirichlet box on [-H,H]^3. All occupied sites lie on z=0.
    # Only odd transverse z modes are nonzero there; retain ALL y modes.
    k=np.arange(1,2*H)*np.pi/(2*H)
    lam=4*np.sin(k/2)**2
    gamma=2*np.arcsinh(np.sqrt(lam[:,None]+lam[None,::2])/2)
    pref=1/(2*K*np.sinh(gamma)*(-np.expm1(-4*H*gamma)))
    yy=np.unique(xy[:,1])
    S=np.sin((yy[:,None]+H)*k)/np.sqrt(H)
    yid=np.searchsorted(yy,xy[:,1])
    M=np.zeros((len(xy),len(xy)))
    cache={}
    for i,(xi,yi) in enumerate(xy):
        for j,(xj,yj) in enumerate(xy[:i+1]):
            l,r=sorted([xi,xj])
            if (l,r) not in cache:
                T=pref*np.exp(-gamma*(r-l))*(-np.expm1(-2*gamma*(H+l)))*(-np.expm1(-2*gamma*(H-r)))
                cache[l,r]=(S*T.mean(1))@S.T
            M[i,j]=M[j,i]=cache[l,r][yid[i],yid[j]]
    return M

def planar(H,d):
    y,x=np.indices((5,5))-2
    xy=np.concatenate((np.array([[-d//2,0]]),np.stack([d//2+x.ravel(),y.ravel()],axis=-1)))
    M=green(H,xy)
    # Independent axial kernel for all points at y=0.
    j=np.flatnonzero(xy[:,1]==0)
    err=abs(interactions(H,0,xy[j,0])-M[np.ix_(j,j)]).max()
    assert err<1e-11
    z=patterns()
    values=[]
    for present in (0,1):
        q=equilibrate(M,np.r_[present,(z[0]**2).ravel()])[1:].reshape(5,5)
        values.append((-2*z[:,:,1:]*z[:,:,:-1]*np.diff(np.tanh(q),axis=-1)).sum((1,2)))
    delta=values[1]-values[0]
    return dict(H=H,d=d,delta=delta.tolist(),ratio=float(delta[1]/delta[2]),kernelError=float(err))

def axial(H,d,width,intensity):
    p=np.hanning(width+2)[1:-1]
    p/=np.linalg.norm(p)
    M=interactions(H,0,np.r_[-d//2,d//2+np.arange(width)-width//2])
    def accel(src):
        q=equilibrate(M,np.r_[src,intensity*p*p])[1:]
        return float(-2*np.sum(p[1:]*p[:-1]*np.diff(np.tanh(q))))
    a=accel(1)-accel(0)
    return dict(H=H,d=d,width=width,intensity=intensity,acc=a,scaled=d*d*a)

if __name__=='__main__':
    planes=[planar(H,d) for H in (128,256,512) for d in (8,16,32,64)]
    for v in planes[-4:]:print(v['d'],np.array(v['delta']),v['ratio'])
    axialData=[axial(256,d,w,I) for d in (16,32,64) for w in (3,5,9) for I in (.0001,.25,1.,4.)]
    for v in axialData[-12:]:print(v['width'],v['intensity'],v['scaled'])
    (root/'source.json').write_text(json.dumps(dict(planar=planes,axial=axialData),indent=2,allow_nan=False))
