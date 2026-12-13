"""Coupled graph wave and edge oscillators. Each row is an independent run."""
from pathlib import Path
import json
import numpy as np
root=Path(__file__).resolve().parent
prior=root.parent/'wave_inverse'
edges=np.array(json.loads((prior/'answer.json').read_text())['edges'])
faces=np.array(json.loads((prior/'geometry.json').read_text())['faces'])
m=len(edges)
n=int(edges.max()+1)
D=np.eye(n)[edges[:,0]]-np.eye(n)[edges[:,1]]
Z=D.astype(complex)
L=D.T@D
lam,V=np.linalg.eigh(L)
a=.5
omega=2.
def weight(q):
    return 1-a*np.tanh(q)

def init(sources):
    z=np.eye(n,dtype=complex)[list(sources)]
    q=np.zeros((len(z),m))
    return z,q,q.copy()

def rhs(x,g,drag=0.):
    z,q,p=x
    dz=z@Z.T
    f=np.tanh(q)
    return (-1j*((1-a*f)*dz)@Z,omega*p,
            omega*(g*a*(1-f*f)*abs(dz)**2-q)-drag*p)

def step(x,dt,g,drag=0.):
    def add(k,b):return tuple(t+b*u for t,u in zip(x,k))
    k1=rhs(x,g,drag)
    k2=rhs(add(k1,dt/2),g,drag)
    k3=rhs(add(k2,dt/2),g,drag)
    k4=rhs(add(k3,dt),g,drag)
    return tuple(t+dt/6*(r+2*s+2*u+v) for t,r,s,u,v in zip(x,k1,k2,k3,k4))

def integrate(x,g,frames=160,sub=20,spacing=.05,drag=0.):
    out=[x]
    for j in range(frames):
        for k in range(sub):x=step(x,spacing/sub,g,drag)
        out.append(x)
    return tuple(np.stack(col) for col in zip(*out))

def energy(x,g):
    z,q,p=x
    wave=(weight(q)*abs(z@Z.T)**2).sum(axis=-1)
    spring=((q*q+p*p).sum(axis=-1)/(2*g)) if g else 0*wave
    return wave,spring

def free(z,t):
    # t may be scalar or one value per source and time.
    return (np.exp(-1j*np.asarray(t)[...,None]*lam)*(z@V))@V.T

def tv(x,y):
    return .5*np.sum(abs(x-y),axis=-1)

def curvature(w):
    # Intrinsic metric: equilateral when w=1, length proportional to 1/sqrt(w).
    eid={tuple(sorted(e)):i for i,e in enumerate(edges)}
    lens=1/np.sqrt(w)
    K=np.full(w.shape[:-1]+(n,),2*np.pi)
    for f in faces:
        i,j,k=f
        for _ in range(3):
            x,y,z=[lens[...,eid[tuple(sorted(pair))]] for pair in [(i,j),(i,k),(j,k)]]
            assert np.all(x+y>z)
            K[...,i]-=np.arccos((x*x+y*y-z*z)/(2*x*y))
            i,j,k=j,k,i
    assert np.max(abs(K.sum(axis=-1)-4*np.pi))<1e-10
    return K

def analyze(x,g,t):
    z,q,p=x
    P=abs(z)**2
    w=weight(q)
    mean=w.mean(axis=-1)
    clock=np.zeros_like(mean)
    clock[1:]=np.cumsum((mean[:-1]+mean[1:])*.5*np.diff(t)[:,None],axis=0)
    static=abs(free(z[0],t[:,None]))**2
    uniform=abs(free(z[0],clock))**2
    spectra=abs(z@V)**2
    return dict(prob=P,static=static,uniform=uniform,TV=tv(P,static),
                meanTV=tv(P,uniform),transfer=tv(spectra,spectra[0]),clock=clock)

def release(q,p,wait,drag=0.):
    b=drag/2
    r=np.sqrt(omega**2-b**2)
    c=np.cos(r*wait)
    s=np.sin(r*wait)/r
    f=np.exp(-b*wait)
    return f*((c+b*s)*q+omega*s*p),f*((c-b*s)*p-omega*s*q)
