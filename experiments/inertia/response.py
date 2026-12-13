"""Symmetric phase impulses on spontaneously formed packets, with paired controls."""
from pathlib import Path
import sys,json
import numpy as np
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'particles'))
from ladder import H,start,evolve,rhs,window
N=32
a=2*np.pi/N
G=12
theta=np.arange(N)*a

def prepare(sub):
    survey=json.loads((root.parent/'particles'/'survey.json').read_text())
    seeds=[0]+[s for s,c in zip(survey['seeds'],survey['step96']['cases']) if c['minEnd']>=.5]
    y=evolve(start(N,seeds),G,frames=600,sub=sub)
    return seeds,tuple(v[-1].copy() for v in y)

def profile(z,shape=1):
    center=np.angle((abs(z)**2)@np.exp(1j*theta))
    t=theta-center[...,None]
    return np.sin(t)/a if shape==1 else (8*np.sin(t)-np.sin(2*t))/(6*a)

def measure(x,k,shape=1):
    z,q,p=x
    f=profile(z,shape)
    df=np.roll(f,-1,axis=-1)-f
    w=1-.5*np.tanh(q[...,N:])
    bond=2*w*z.conj()*np.roll(z,-1,axis=-1)
    D=(bond.real*df**2).sum(-1)
    F=theta-np.angle((abs(z)**2)@np.exp(1j*theta))[...,None]
    r=(abs(z)**2*np.cos(F)).sum(-1)
    dx=np.roll(np.sin(F)/a,-1,axis=-1)-np.sin(F)/a
    velocitySlope=(bond.real*df*dx).sum(-1)/r
    Z=z[:,None,:]*np.exp(1j*k[:,None]*f[:,None,:])
    U=H((Z,q[:,None,:],p[:,None,:]),G)
    dv=(np.exp(1j*k[:,None]*df[:,None,:])*bond[:,None,:]).imag
    return Z,D,velocitySlope,U,(dv*df[:,None,:]).sum(-1),r

def run(x,sub,shape=1):
    h=np.array([.005,.01,.02,.04])
    k=np.r_[0,h,-h]
    z,q,p=x
    Z,D,V,U,J,r=measure(x,k,shape)
    n=len(z)
    def pair(y):return (y[...,1:5]-y[...,5:])/(2*h)
    E2=(U[:,1:5]+U[:,5:]-2*U[:,:1])/h**2
    J1=pair(J)
    def vector(v):return np.tile(np.broadcast_to(v,(n,len(k),v.shape[-1])).reshape(n*len(k),-1),(2,1))
    u=vector(Z),vector(q[:,None,:]),vector(p[:,None,:])
    u[2][len(u[2])//2:]=0
    def paired(x,*args):
        dz,dq,dp=rhs(x,*args)
        # dq is a new array. Freeze all edge variables in the second block.
        dq[len(dq)//2:]=0
        dp[len(dp)//2:]=0
        return dz,dq,dp
    y=evolve(u,G,frames=160,dt=.25,sub=sub//2,f=paired)
    P=(abs(y[0])**2).reshape(len(y[0]),2,n,len(k),N)
    C=P@np.exp(1j*theta)
    R=abs(C)
    X=np.unwrap(np.angle(C),axis=0)/a
    X-=X[:1].copy()
    M=window(P).max(-1)
    drift=float(np.ptp(H(y,G),axis=0).max())
    result=dict(D=D.tolist(),V=V.tolist(),r=r.tolist(),energies=U.tolist(),E2=E2.tolist(),J1=J1.tolist(),
                drift=drift,norm=float(abs(P.sum(axis=-1)-1).max()),h=h.tolist())
    for name,i in [('live',0),('frozen',1)]:
        out={}
        for t in (1,2,5,10,20,40):
            j=t*4
            out[str(t)]=dict(response=(pair(X[j,i])/t).tolist(),
                minR=R[:j+1,i].min(axis=(0,2)).tolist(),minM=M[:j+1,i].min(axis=(0,2)).tolist())
        result[name]=out
    result['trace']=dict(X=np.round(X[:,:,0],8).tolist(),M=np.round(M[:,:,0],8).tolist())
    return result
if __name__=='__main__':
    sub=int(sys.argv[1]) if len(sys.argv)>1 else 96
    seeds,x=prepare(sub)
    print(sub,seeds,flush=True)
    data=dict(seeds=seeds,sub=sub,primary=run(x,sub),alternate=run(x,sub,2))
    (root/f'response{sub}.json').write_text(json.dumps(data,separators=(',',':'),allow_nan=False))
