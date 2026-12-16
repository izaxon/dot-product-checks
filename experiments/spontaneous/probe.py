"""Paired interventions and counterfactual replays, always from the fine snapshot."""
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from form import ROOT, RAW, SEEDS, WORKERS, lib
from select_pairs import field, masses, detect

N = 64
amps = np.array([.02,-.02,.01,-.01])


def edges(z):
    x = z.reshape(2,N)
    b = x.conj()*np.roll(x,-1,axis=1)
    s = abs(x-np.roll(x,-1,axis=1))**2
    # Vector bisection independent of the C++ root routine.
    lo, hi = np.zeros_like(s), 6*s
    for _ in range(58):
        q = (lo+hi)/2
        left = q*np.cosh(q)**2 < 6*s
        lo, hi = np.where(left,q,lo), np.where(left,hi,q)
    f = np.tanh(q)
    w = 1-.5*f
    wp = -3*(1-f*f)**2/(1+2*q*f)
    E = w*s+q*q/24
    J = 2*w*b.imag
    return np.array([E,J]), np.array([J,2*w*b.real+4*wp*b.imag**2]).sum(axis=1)


def direction(z, a):
    _, deriv = edges(z)
    grad = (np.roll(deriv,1,axis=1)-deriv)[:,(a+np.arange(-2,3))%N]
    _, s, v = np.linalg.svd(grad, full_matrices=True)
    assert s[1] > 1.e-12
    proj = v[2:].T @ v[2:]
    f = proj[np.argmax(np.linalg.norm(proj, axis=1))]
    f = f/max(abs(f))
    assert max(abs(grad@f)) < 1.e-13
    p = np.zeros(N)
    p[(a+np.arange(-2,3))%N] = f
    return np.tile(p,2)


def one(z, x, a, b, sub, cut):
    zz = np.stack((z,x))
    inp = np.ascontiguousarray(np.c_[zz.real,zz.imag])
    out, stats = np.empty((81,4,7)), np.empty(6)
    if lib.pairRun(a,b,int(cut),sub,inp,out,stats):
        raise ArithmeticError((a,b,sub))
    assert np.isfinite(out).all()
    Y,L,R,A,B,M,J = np.moveaxis(out,-1,0)
    return out, np.r_[stats, np.max(abs(B-B[0]-L+R)), np.max(abs(M-M[0]-Y+3*(L+R)))]


def probe(key):
    seed,a,b,z,sub,cut = key
    p = direction(z,a)
    base = edges(z)[0]
    outputs, checks, deltas = [], [], []
    for h in amps:
        x = z*np.exp(1j*h*p)
        assert np.max(abs(abs(z)**2-abs(x)**2)) < 1.e-14
        de = edges(x)[0]-base
        assert np.max(abs(de[:,:,(a+np.array([-4,3]))%N])) == 0.
        deltas.append(de.sum(axis=(1,2)))  # rungs unchanged
        y,c = one(z,x,a,b,sub,cut)
        outputs.append(y)
        checks.append(c)
    np.savez(RAW/f'probe-{seed}-{a}-{sub}-{int(cut)}.npz', out=outputs, checks=checks,
             deltas=deltas, p=p, z=z, a=a, b=b)


if __name__ == '__main__':
    jobs = []
    for seed in SEEDS[1:]:
        z,_ = field(seed,200)
        t,a,b = detect(masses(z)[1],41)
        if t>=0:
            for i,j in ((a,b),(b,a)):
                for sub,cut in ((100,False),(50,False),(100,True)):
                    jobs.append((seed,i,j,z[t],sub,cut))
    print(len(jobs),'jobs',flush=True)
    with ThreadPoolExecutor(WORKERS) as pool:
        for i,_ in enumerate(pool.map(probe,jobs),1):
            if i%48==0:
                print(i,flush=True)
