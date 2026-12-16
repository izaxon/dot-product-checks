import ctypes as ct
import json
import math
import os
import platform
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'raw'
ARMS = {'L': 0, 'D0': 1, 'De': 1, 'R': 2}
SEEDS = range(240100, 240164)
EDGES = np.array([(j, j+32) for j in range(32)] +
                 [(j, j//32*32+(j+1)%32) for j in range(64)], dtype=np.int32)
lib = ct.CDLL(str(ROOT / ('kernel.dll' if os.name=='nt' else 'kernel.so')))
ptr = np.ctypeslib.ndpointer(np.float64, flags='C_CONTIGUOUS')
lib.solve.argtypes = [ct.c_int, np.ctypeslib.ndpointer(np.int32, flags='C_CONTIGUOUS'),
                      ptr, ct.c_double, ct.c_int, ct.c_int, ptr, ptr, ptr]
lib.solve.restype = ct.c_int


def start(seed, sign):
    rng = np.random.Generator(np.random.PCG64(seed))
    z = np.exp(.01j*rng.standard_normal(32))/8
    return np.r_[z, sign*z]


def state(arm, z, edges=EDGES):
    x = np.r_[z.real, z.imag]
    if ARMS[arm] != 1:
        return x
    q = np.zeros(96)
    if arm == 'De':
        h = 6*abs(z[edges[:, 0]]-z[edges[:, 1]])**2
        # Independent initializer by bisection.
        a, b = q, h.copy()
        for _ in range(56):
            q = (a+b)/2
            below = q*np.cosh(q)**2 < h
            a, b = np.where(below,q,a), np.where(below,b,q)
        assert np.max(abs(q*np.cosh(q)**2-h)) < 1e-12
    return np.r_[x, q, np.zeros(96)]


def integrate(arm, x, sub=100, frames=800, spacing=.5, edges=EDGES):
    x = np.array(x, dtype=float, order='C', copy=True)
    assert x.shape == ((320,) if ARMS[arm]==1 else (128,))
    assert edges.shape==(96,2) and edges.min()>=0 and edges.max()<64 and sub>0 and frames>=0
    out = np.empty((frames+1, 128))
    stats, dx = np.empty(3), np.empty_like(x)
    code = lib.solve(ARMS[arm], edges, x, spacing/sub, sub, frames, out, stats, dx)
    if code:
        raise ArithmeticError('Nonfinite state or failure solving Q')
    return out[:,:64]+1j*out[:,64:], stats, dx


def intensity(z):
    return abs(z[:,:32])**2 + abs(z[:,32:])**2


def preflight():
    rng = np.random.default_rng(108)
    z = rng.normal(size=64)+1j*rng.normal(size=64)
    z /= np.linalg.norm(z)
    D = np.eye(64)[EDGES[:,0]] - np.eye(64)[EDGES[:,1]]
    w, V = np.linalg.eigh(D.T@D)
    exact = V@(np.exp(-1j*w)*(V.T@z))
    err = np.linalg.norm(integrate('L',state('L',z),frames=2)[0][-1]-exact)
    assert err < 1.e-7
    perm = rng.permutation(64)
    e = perm[EDGES].astype(np.int32)
    zp = np.empty_like(z)
    zp[perm] = z
    report = dict(linearError=err)
    for arm in ARMS:
        x = state(arm,z)
        xp = state(arm,zp,e)
        if ARMS[arm]==1:
            xp[128:] = x[128:] = rng.normal(size=192)*.08
        y, _, dx = integrate(arm,x,frames=2)
        yp = integrate(arm,xp,frames=2,edges=e)[0]
        perr = np.max(abs(y-yp[:,perm]))
        assert perr < 1.e-11
        # Real gradient uses 2 for the complex coordinates and g*Omega=24 for q,p.
        g = np.r_[-2*dx[64:128],2*dx[:64]]
        if len(x)==320:
            g = np.r_[g,-dx[224:]/24,dx[128:224]/24]
        def energy(u):
            return integrate(arm,u,frames=0)[1][2]
        ge = 0.
        for _ in range(8):
            v = rng.normal(size=len(x))
            v /= np.linalg.norm(v)
            fd = (energy(x+1e-5*v)-energy(x-1e-5*v))/2.e-5
            ge = max(ge,abs(fd-g@v))
        assert ge < 1.e-7
        report[arm] = dict(permutation=perr,gradient=ge)
    a = integrate('R',state('R',z),frames=0)
    b = integrate('De',state('De',z),frames=0)
    assert abs(a[1][2]-b[1][2])<1e-12 and max(abs(a[2]-b[2][:128]))<1e-12
    return report


def linear_test():
    # Study 13 monodromy matrix and a second exponent check at half step.
    sys.path.insert(0,str(ROOT.parent/'particles'))
    from growth import orbit
    T,W,G = orbit(None,12,dt=.001)
    assert np.max(abs(G-orbit(None,12,dt=.002)[2]))<1e-6
    q = state('De',np.r_[np.ones(32),-np.ones(32)]/8)[128]
    A = 1/np.cosh(q)**2
    B = 1+2*q*np.tanh(q)
    records = []
    for m in range(1,5):
        c = np.cos(2*np.pi*m*np.arange(32)/32)
        y = np.exp(1.e-7j*c)/8
        z = np.r_[y,-y]
        l = 4*np.sin(np.pi*m/32)**2
        r2 = l*(2*q*A/B-l)
        M = np.array([[0,l,0,0],[-l,0,A,0],[0,0,0,2],[4*q,0,-2*B,0]])
        eig, U = np.linalg.eig(M)
        for arm in ['R','De','D0']:
            dt,n,sub = (T,8,1440) if arm=='D0' else (.5,46,250)
            t = np.arange(n+1)*dt
            wave = integrate(arm,state(arm,z),sub,n,dt)[0]
            # Relative density is twice the real relative amplitude at first order.
            obs = (32*intensity(wave)-1)@c/(32*1e-7)
            if arm=='R':
                r = np.sqrt(complex(r2))
                target = (l*np.sinh(r*t)/r).real
                rate = r.real
            elif arm=='De':
                target = ((np.exp(np.outer(t,eig))*U[0])@np.linalg.inv(U)[:,1]).real
                rate = max(eig.real)
            else:
                target = np.array([np.linalg.matrix_power(W[m-1],k)[0,1] for k in range(n+1)])
                rate = G[m-1]
            err = np.linalg.norm(target-obs)/np.linalg.norm(target)
            records.append(dict(m=m,arm=arm,rate=rate,relativeError=err,dt=dt,
                                observed=obs.tolist(),predicted=target.tolist()))
            print(m,arm,rate,err,flush=True)
            assert err < 1.e-4
    return records


def write_json(name, data):
    (ROOT/name).write_text(json.dumps(data,ensure_ascii=False,allow_nan=False,
                                       separators=(',',':'))+'\n',encoding='utf-8')


def test():
    checks = preflight()
    print(checks,flush=True)
    checks['modes'] = linear_test()
    write_json('checks.json',checks)


def simulate(args):
    arm, sign, sub, seed = args
    z = start(seed,sign)
    x = state(arm,z)
    begin = time.perf_counter()
    wave, stats, _ = integrate(arm,x,sub)
    elapsed = time.perf_counter()-begin
    return intensity(wave), stats, elapsed


def run(subs, workers):
    import psutil
    DATA.mkdir(exist_ok=True)
    env = dict(python=sys.version,numpy=np.__version__,machine=platform.machine(),
               os=platform.platform(),cpu=platform.processor(),workers=workers,
               psutil=psutil.__version__,runs={})
    write_json('starts.json',[[i,*np.angle(start(i,1)[:32]).tolist()] for i in SEEDS])
    np.save(DATA/'starts.npy',np.array([[start(i,s) for i in SEEDS] for s in [-1,1]]))
    proc = psutil.Process()
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for sub in subs:
            for sign in (-1,1):
                for arm in ARMS:
                    key = f'{arm}_{sign}_{sub}'
                    begin = time.perf_counter()
                    results = list(pool.map(simulate,[(arm,sign,sub,i) for i in SEEDS]))
                    seconds = time.perf_counter()-begin
                    P,stats,times = map(np.array,zip(*results))
                    np.savez(DATA/f'{key}.npz',P=P,stats=stats,times=times)
                    env['runs'][key] = dict(seconds=seconds,median=float(np.median(times)),
                                            rss=proc.memory_info().rss)
                    write_json(f'env{sub}.json',env)
                    print(key,round(seconds,2),stats.max(0),flush=True)
            env['peakBytes'] = getattr(proc.memory_info(),'peak_wset',None)
            write_json(f'env{sub}.json',env)
            env['runs']={}


if __name__ == '__main__':
    test()
    if len(sys.argv)>1:
        run([int(s) for s in sys.argv[1:]],int(os.environ.get('WORKERS','16')))
