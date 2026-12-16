"""Paired kicks, replay, and controls on the identical full wave."""
from concurrent.futures import ThreadPoolExecutor
import ctypes as ct
import os
import time
import numpy as np
from prepare import RAW, ROOT, theta
from run import state, EDGES, ptr, integrate, intensity

MODELS = ['R','De','F','P']
K = np.array([0.,.01,-.01,.005,-.005])
a = 2*np.pi/32
lib = ct.CDLL(str(ROOT/('impulse.dll' if os.name=='nt' else 'impulse.so')))
lib.impulse.argtypes = [ct.c_int,np.ctypeslib.ndpointer(np.int32,flags='C_CONTIGUOUS'),
                        ptr,ptr,ct.c_int,ptr,ptr]
lib.impulse.restype = ct.c_int


def setup(z):
    C = (abs(z[:32])**2+abs(z[32:])**2)@theta
    f = np.tile(np.sin(a*np.arange(32)-np.angle(C))/(a*abs(C)),2)
    q = state('De',z)[128:224].copy()
    return f,q


def controls(z,f,q):
    # dXdot/dh includes the instantaneous static weight derivative only in R.
    i,j = EDGES[32:].T
    df = f[j]-f[i]
    b = z[i].conj()*z[j]
    t = np.tanh(q[32:])
    w = 1-.5*t
    wp = -3*(1-t*t)**2/(1+2*q[32:]*t)
    fixed = np.sum(2*w*b.real*df**2)
    reduced = fixed+np.sum(4*wp*b.imag**2*df**2)
    # Independent evaluation from the wave derivative in the 24A code.
    def speed(h,arm):
        y = z*np.exp(1j*h*f)
        x = state(arm,y)
        if arm=='De':
            x[128:224] = q
        v = integrate(arm,x,frames=0)[2]
        return f@(2*(y.conj()*(v[:64]+1j*v[64:128])).real)
    h = 1.e-5
    errors = [abs((speed(h,arm)-speed(-h,arm))/(2*h)-target)
              for arm,target in [('R',reduced),('De',fixed)]]
    assert max(errors)<1.e-7 and reduced<=fixed+1.e-14
    return [fixed,reduced,*errors]


def simulate(z,sub):
    f,q = setup(z)
    kicks = z*np.exp(1j*K[:,None]*f)
    Z = np.ascontiguousarray(np.c_[kicks.real,kicks.imag])
    out = np.empty((4,81,5,34))
    stats = np.empty((4,3))
    for k in range(4):
        code = lib.impulse(k,EDGES,Z,q,sub//2,out[k],stats[k])
        if code:
            raise ArithmeticError(code)
    assert np.isfinite(out).all() and stats[:,2].max()<1.e-12
    # In replay the reference wave must follow the live, undriven path exactly.
    assert np.max(abs(out[0,:,0]-out[3,:,0]))<1.e-11
    assert np.ptp(out[:,0,:,33][1:],axis=0).max()<1.e-12
    return out,stats,controls(z,f,q)


def crosscheck(z,sub,out):
    # Independent RK4 loop from study 24A for both freely evolving models.
    f,q = setup(z)
    worst = 0.
    for arm in ['R','De']:
        for k,h in enumerate(K):
            x = state(arm,z*np.exp(1j*h*f))
            if arm=='De':
                x[128:224] = q
            y = integrate(arm,x,sub//2,80,.25)[0]
            worst = max(worst,np.max(abs(out[MODELS.index(arm),:,k,:32]-intensity(y))))
    assert worst<1.e-10
    return worst


def main():
    for sub in (100,200):
        t = time.perf_counter()
        data = np.load(RAW/f'packets{sub}.npz')
        seeds,z = data['seeds'],data['z']
        with ThreadPoolExecutor(max_workers=12) as pool:
            result = list(pool.map(lambda y:simulate(y,sub),z))
        out,stats,tests = map(np.array,zip(*result))
        error = crosscheck(z[0],sub,out[0])
        np.savez(RAW/f'kicks{sub}.npz',seeds=seeds,out=out,stats=stats,tests=tests,error=error)
        print(sub,stats.max(axis=(0,1)),tests.max(0),error,time.perf_counter()-t,flush=True)


if __name__=='__main__':
    main()
