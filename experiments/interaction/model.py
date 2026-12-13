"""Two labelled wave fields, no direct coupling or mixed intensity terms."""
from pathlib import Path
import json,sys
import numpy as np
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'particles'))
from ladder import step,window
G=12.
def sources(z):
    return np.concatenate([abs(z)**2,.25*abs(z-np.roll(z,-1,-1))**2],axis=-1).sum(axis=-2)

def eq(s):
    """Solve q cosh(q)^2 = g s independently on each edge."""
    q=.5*np.arcsinh(2*G*s)
    for i in range(10):
        f=np.tanh(q)
        a=G*s*(1-f*f)
        q-=(q-a)/(1+2*f*a)
    return q

def rhs(x):
    z,q,p=x
    n=z.shape[-1]
    f=np.tanh(q)
    diff=z-np.roll(z,-1,-1)
    v=(1-.5*f[...,None,n:])*diff
    dz=-1j*(v-np.roll(v,1,-1)-f[...,None,:n]*z)
    s=np.concatenate([abs(z)**2,.25*abs(diff)**2],axis=-1).sum(axis=-2)
    return dz,2*p,2*(G*(1-f*f)*s-q)

def energy(z,q,p):
    n=z.shape[-1]
    V=2*(1-.5*np.tanh(q))*sources(z)+(q*q+p*p)/(2*G)
    return V[...,:n].sum(-1)+2*V[...,n:].sum(-1)

def at_rest(u):
    s=sources(u)
    q=eq(s)
    return energy(u,q,np.zeros_like(q))

def stationary(n):
    j=np.arange(n)
    z=np.exp(-.15*np.minimum(j,n-j)**2)
    z/=np.linalg.norm(z)
    for i in range(800):
        q=eq(sources(z[None,:]))
        f=np.tanh(q)
        w=1-.5*f[n:]
        L=np.diag(w+np.roll(w,1)-f[:n])
        L[j,(j+1)%n]=-w
        L[(j+1)%n,j]=-w
        e,u=np.linalg.eigh(L)
        other=abs(u[:,0])
        other=.5*(other+other[(-j)%n])
        err=abs(z-other).max()
        z=other/np.linalg.norm(other)
        if err<2.e-14:break
    assert err<1e-10
    return z

def dist(n):
    return np.minimum(np.arange(n),n-np.arange(n))

def packet(n,cut=None):
    z=stationary(n)
    if cut is not None:z[dist(n)>cut]=0
    return z/np.linalg.norm(z)

def pair(z,ds):
    return np.array([[z,np.roll(z,d)] for d in ds],complex)

def evolve(z,dt=.25,sub=24,frames=160,q=None,p=None,f=rhs):
    if q is None:q=np.zeros((len(z),z.shape[-1]*2))
    if p is None:p=np.zeros_like(q)
    x=z,q,p
    out=[x]
    for _ in range(frames):
        for j in range(sub):x=step(f,x,dt/sub)
        out.append(x)
    return tuple(np.stack(t) for t in zip(*out))

def center(P):
    n=P.shape[-1]
    C=P@np.exp(2j*np.pi*np.arange(n)/n)
    return np.unwrap(np.angle(C),axis=0)*n/(2*np.pi),abs(C)

def flux(z,q):
    n=z.shape[-1]
    return (2*(1-.5*np.tanh(q[...,None,n:]))*(z.conj()*np.roll(z,-1,-1)).imag).sum(-1)
