"""Online moving Galerkin support. No FFT, fixed spatial box or spectral cutoff here."""
import numpy as np

def seeds(name, phase=0.):
    if name=='wave':
        return {(-1,0):1/np.sqrt(2),(1,0):-np.exp(1j*phase)/np.sqrt(2)}
    if name=='mirror':
        return {(1,0):-.8j,(1,2):-.35j,(-1,2):.35j*np.exp(1j*phase)}
    if name=='pair':
        return {(1,0):.8,(1,2):.7}
    if name=='odd':
        return {(1,0):.8*np.exp(.23j),(1,2):.7*np.exp(-.71j),(0,3):.06*np.exp(1.19j)}
    if name=='shell':
        return {(1,2):.7,(-1,2):.4j}
    raise ValueError(name)

def weights(k,wave):
    return np.ones(len(k)) if wave else 1./np.sum(k*k,axis=1)

def reduce(z,index,n):
    return np.bincount(index,z.real,minlength=n)+1j*np.bincount(index,z.imag,minlength=n)

class Terms:
    """All nonzero channels from the current set, summed before thresholding.
    Build a transient kernel per interval. Mirrored signs represent conjugates.
    """
    def __init__(self,k,wave,nu,restricted=False):
        self.k=k
        n=len(k)
        self.n=n
        self.wave=wave
        if wave:
            i=np.repeat(np.arange(n),4)
            dest=k[i]+np.tile([[1,0],[-1,0],[0,1],[0,-1]],(n,1))
        else:
            src=np.vstack((k,-k))
            i,j=np.triu_indices(2*n,1)
            u,v=src.T
            w=weights(src,False)
            cross=u[i]*v[j]-v[i]*u[j]
            coeff=cross*(w[j]-w[i])
            dest=src[i]+src[j]
            valid=(coeff!=0)&((dest[:,1]>0)|((dest[:,1]==0)&(dest[:,0]>0)))
            i,j,coeff,dest=i[valid],j[valid],coeff[valid],dest[valid]
            self.damp=-nu*np.sum(k*k,axis=1)
        # Collision-free temporary lookup. Pitch calculated from this actual frontier.
        a=np.vstack((k,dest))
        pitch=int(np.ptp(a[:,0]))+1
        if int(np.max(np.abs(a)))*(pitch+1)>=2**62: raise OverflowError()
        keys=a[:,0]+a[:,1]*pitch
        order=np.argsort(keys[:n])
        pos=np.searchsorted(keys[:n],keys[n:],sorter=order).clip(max=n-1)
        idx=order[pos]
        known=keys[idx]==keys[n:]
        if restricted:
            idx=idx[known]
            i=i[known]
            if not wave: j,coeff=j[known],coeff[known]
        else:
            _,first,labels=np.unique(keys[n:][~known],return_index=True,return_inverse=True)
            self.k=np.vstack((k,dest[~known][first]))
            idx[~known]=n+labels
        self.i,self.idx=i,idx
        if not wave: self.j,self.coeff=j,coeff

    def rhs(self,z):
        if self.wave:return reduce(1j*z[self.i],self.idx,len(self.k))
        signed=np.r_[z,z.conj()]
        out=reduce(self.coeff*signed[self.i]*signed[self.j],self.idx,len(self.k))
        out[:self.n]+=self.damp*z
        return out

def expand(k,z,wave,nu,H,eps,depth):
    # First generation from F(z), second from a half-interval Euler predictor.
    t=Terms(k,wave,nu)
    f=t.rhs(z)
    score=np.abs(H*f)*np.sqrt(weights(t.k,wave))
    pick=score>=eps
    pick[:len(k)]=True
    points=t.k[pick]
    if depth==2:
        mid=.5*H*f[pick]
        mid[:len(k)]+=z
        u=Terms(points,wave,nu)
        s=H*np.abs(u.rhs(mid))*np.sqrt(weights(u.k,wave))
        pick=s>=eps
        pick[:len(points)]=True
        points=u.k[pick]
    return points,np.pad(z,(0,len(points)-len(z)))

def rk4(t,z,nu,h):
    f=t.rhs
    a=f(z);u=z+.5*h*a
    b=f(u);v=z+.5*h*b
    c=f(v);w=z+h*c
    d=f(w)
    heat=0. if t.wave else nu*h/3*sum(s*np.vdot(q,q).real for s,q in [(1,z),(2,u),(2,v),(1,w)])
    return z+h*(a+2*b+2*c+d)/6,heat

def run(name,phase=0.,eps=1e-6,depth=2,prune=True,blocks=60,m=10,nu=.03):
    wave=name=='wave'
    start=seeds(name,phase)
    k=np.array(list(start),np.int64);z=np.array(list(start.values()),complex)
    H=3./blocks;h=H/m
    e0=np.sum(weights(k,wave)*abs(z)**2)
    tol=eps*np.sqrt(e0)
    heat=drop=0.
    yield k,z,heat,drop,0,0,len(k)
    for it in range(blocks):
        n=len(k)
        k,z=expand(k,z,wave,nu,H,tol,depth)
        births=len(k)-n
        t=Terms(k,wave,nu,True)
        for j in range(m):
            z,q=rk4(t,z,nu,h)
            heat+=q
            removed=0
            if j==m-1 and prune:
                weight=weights(k,wave)*abs(z)**2
                keep=weight>=(tol*.5)**2
                removed=int(np.count_nonzero(~keep))
                drop+=weight[~keep].sum()
                k,z=k[keep],z[keep]
            yield k,z,heat,drop,births if j==0 else 0,removed,t.n
