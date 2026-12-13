"""Symmetry-reduced wave/edge dynamics on two coupled cycles.
z is sqrt(2) times the top-rail field in a frame rotating at 2.
q,p are concatenated rung and right-rail edge variables.
"""
import numpy as np
from pathlib import Path
import json
root=Path(__file__).resolve().parent
def start(N,seeds,twist=0,noise=.01):
    phases=np.array([np.random.default_rng(s).standard_normal(N) for s in seeds])
    z=np.exp(1j*(noise*phases+np.asarray(twist).reshape(-1,1)*2*np.pi*np.arange(N)/N))/np.sqrt(N)
    q=np.zeros((len(z),2*N))
    return z,q,q.copy()

def rhs(x,g,drag=0.,freq=2.):
    z,q,p=x
    n=z.shape[-1]
    f=np.tanh(q)
    diff=z-np.roll(z,-1,axis=-1)
    flux=(1-.5*f[...,n:])*diff
    dz=-1j*(flux-np.roll(flux,1,axis=-1)-f[...,:n]*z)
    force=np.concatenate((abs(z)**2,.25*abs(diff)**2),axis=-1)
    return dz,freq*p,freq*(g*(1-f*f)*force-q)-drag*p

def step(f,x,h,*args):
    def nextx(k,c):return tuple(t+c*u for t,u in zip(x,k))
    k1=f(x,*args)
    k2=f(nextx(k1,h/2),*args)
    k3=f(nextx(k2,h/2),*args)
    k4=f(nextx(k3,h),*args)
    return tuple(t+h/6*(a+2*b+2*c+d) for t,a,b,c,d in zip(x,k1,k2,k3,k4))

def evolve(x,g,frames=500,dt=.5,sub=20,drag=0.,freq=2.,f=rhs):
    out=[x]
    g=np.asarray(g).reshape(-1,1)
    for _ in range(frames):
        for j in range(sub):x=step(f,x,dt/sub,g,drag,freq)
        out.append(x)
    return tuple(np.stack(a) for a in zip(*out))

def H(x,g):
    z,q,p=x
    n=z.shape[-1]
    w=1-.5*np.tanh(q)
    V=(2*w[...,:n]*abs(z)**2+w[...,n:]*abs(z-np.roll(z,-1,axis=-1))**2).sum(axis=-1)
    K=(q*q+p*p)
    return V+(K[...,:n]+2*K[...,n:]).sum(axis=-1)/(2*np.asarray(g))

def window(P,r=3):
    return sum(np.roll(P,j,axis=-1) for j in range(-r,r+1))
def metrics(P):
    mass=window(P).max(axis=-1)
    return dict(mass=mass,peak=P.max(axis=-1),effective=1/(P**2).sum(axis=-1))
