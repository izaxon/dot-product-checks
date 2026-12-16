"""NumPy implementation in the antisymmetric sector, with a rotating frame."""
from pathlib import Path
import numpy as np
root=Path(__file__).resolve().parent
profile=np.loadtxt(root/'profiles.csv',skiprows=1,delimiter=',')[:,0]
z=np.exp(.5j*np.pi*np.arange(4))[:,None]*profile+np.roll(profile,12)
# 2|z|^2 on rungs, |Delta z|^2/2 on rails.
def rhs(z):
    diff=z-np.roll(z,-1,axis=1)
    h=np.c_[12*abs(z)**2,3*abs(diff)**2]
    q=.5*np.arcsinh(2*h)
    for _ in range(6):
        c=np.cosh(q)
        q-=(q*c*c-h)/(c*c+q*np.sinh(2*q))
    assert np.max(abs(q*np.cosh(q)**2-h))<1.e-12
    f=np.tanh(q)
    v=(1-.5*f[:,96:])*diff
    dz=-1j*(v-np.roll(v,1,axis=1)-f[:,:96]*z)
    flux=-2*(z[:,9:15].conj()*v[:,9:15]).imag.sum(1)
    return dz,flux

def advance(z):
    h=.005
    a,u=rhs(z)
    b,v=rhs(z+h*a/2)
    c,w=rhs(z+h*b/2)
    d,x=rhs(z+h*c)
    return z+h*(a+2*b+2*c+d)/6,h*(u+2*v+2*w+x)/6

Y=np.zeros(4)
for _ in range(2000):
    z,dy=advance(z)
    Y+=dy
S=np.genfromtxt(root/'sweep.csv',delimiter=',',names=True,dtype=None,encoding='utf-8')
r=S[(S['sub']==100)&(S['d']==12)&(S['radius']==3)&(S['kind']=='normal')][::16]
print(Y,max(abs(Y-r['R'])))
assert max(abs(Y-r['R']))<1e-8
