"""Direct integration with two independent rails, no symmetry reduction."""
from ladder import *

def expand(x):
    z,q,p=x
    def dup(y):
        return np.concatenate([y,y[...,z.shape[-1]:]],axis=-1)
    return np.concatenate([z,-z],axis=-1)/np.sqrt(2),dup(q),dup(p)

def fullrhs(x,g,drag=0.,freq=2.):
    z,q,p=x
    N=z.shape[-1]//2
    rails=z.reshape(-1,2,N)
    dif=rails-np.roll(rails,-1,axis=2)
    diff=np.concatenate((rails[:,0]-rails[:,1],dif.reshape(z.shape)),axis=-1)
    f=np.tanh(q)
    F=(1-.5*f)*diff
    along=F[:,N:].reshape(rails.shape)
    dz=(along-np.roll(along,1,axis=2)).reshape(z.shape)
    dz[:,:N]+=F[:,:N]
    dz[:,N:]-=F[:,:N]
    return -1j*(dz-2*z),freq*p,freq*(.5*g*(1-f*f)*abs(diff)**2-q)-drag*p

def fullH(x,g):
    z,q,p=x
    N=z.shape[-1]//2
    rails=z.reshape(z.shape[:-1]+(2,N))
    v=(rails-np.roll(rails,-1,axis=-1)).reshape(z.shape)
    diff=np.concatenate((z[...,:N]-z[...,N:],v),axis=-1)
    return np.sum((1-.5*np.tanh(q))*abs(diff)**2+(q*q+p*p)/(2*g),axis=-1)

def pairprob(z):
    n=z.shape[-1]//2
    return abs(z[...,:n])**2+abs(z[...,n:])**2

def leakage(z):
    n=z.shape[-1]//2
    return np.sum(abs(z[...,:n]+z[...,n:])**2,axis=-1)/2
