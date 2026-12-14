"""Independent 3D sine solve + full space RK4 release on a small box."""
from twins import *

def release(H,d):
    L=2*H-1
    o=H-1
    v=np.hanning(7)[1:-1]
    v/=np.linalg.norm(v)
    z=np.zeros((2,L,L,L),complex)
    z[:,o+d//2-2:o+d//2+3,o,o]=v
    z[1]+=z[0,::-1]
    x=np.arange(1,2*H)
    S=np.sin(np.pi*x[:,None]*x/(2*H))/np.sqrt(H)
    e=4*K*np.sin(np.pi*x/(4*H))**2
    cost=e[:,None,None]+e[None,:,None]+e
    def transform(A):
        for i in (1,2,3):
            A=np.swapaxes(np.swapaxes(A,i,3)@S,i,3)
        return A
    q=np.zeros_like(z.real)
    for it in range(250):
        u=transform(transform(G*abs(z)**2/np.cosh(q)**2)/cost)
        err=float(abs(q-u).max())
        if err<1e-14:break
        q=.5*(u+q)
    assert err<1e-13
    masks=np.ones((3,L,L,L))
    masks[0,[o-1,o,-1]]=0
    masks[1,:,-1]=0
    masks[2,:,:,-1]=0
    def full(y):
        z,q,p,u,v=y
        dif=np.stack([(z-np.roll(z,-1,i+1))*masks[i] for i in range(3)])
        F=(1-.5*np.tanh(u))*dif
        dz=sum(F[i]-np.roll(F[i],1,i+1) for i in range(3))-np.tanh(q)*z
        ext=np.pad(q,((0,0),(1,1),(1,1),(1,1)))
        lap=sum((np.roll(ext,1,i)+np.roll(ext,-1,i))[:,1:-1,1:-1,1:-1] for i in (1,2,3))-6*q
        return -1j*dz,2*p,2*(G*abs(z)**2/np.cosh(q)**2+K*lap),2*v,2*(G*.25*abs(dif)**2/np.cosh(u)**2-u)
    x0=(z,q,np.zeros_like(q),np.zeros((3,)+q.shape),np.zeros((3,)+q.shape))
    def obs(dt,repeats=1):
        y=x0
        for _ in range(repeats):
            y=step(full,y,dt/repeats)
        w=y[0]
        dn=abs(w[0,o+1:])**2-abs(w[1,o+1:])**2
        return float(2*(dn*(np.arange(1,H)-d/2)[:,None,None]).sum()/dt**2)
    a0=d//2+np.arange(5)-2
    M=interactions(H,0,np.r_[-a0,a0])
    def accel(s):
        return -2*(v[1:]*v[:-1])@np.diff(np.tanh(equilibrate(M,np.r_[s*v*v,v*v])[5:]))
    a=float(accel(1)-accel(0))
    b,c=obs(.01,2),obs(.005,2)
    extrap=(4*c-b)/3
    print('3D',H,d,a,b,c,extrap,abs(extrap/a-1))
    return dict(H=H,d=d,expected=a,one=b,half=c,richardson=extrap,err=abs(extrap/a-1),residual=err,atTenth=obs(.1,10))
if __name__=='__main__':
    data=[release(24,d) for d in (8,16,24,32)]
    (root/'direct.json').write_text(json.dumps(data,indent=2))
