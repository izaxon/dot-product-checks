"""One scalar complex field. Vary only the phase of a disjoint initial lobe."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import ctypes as ct
import os
import sys
import time
import numpy as np

ROOT = Path(__file__).resolve().parent
RAW = ROOT/'raw'
sys.path.insert(0,str(ROOT.parent/'interaction'))
from model import packet

N = 96
ptr = np.ctypeslib.ndpointer(np.float64,flags='C_CONTIGUOUS')
dll = ct.CDLL(str(ROOT/('pair.dll' if os.name=='nt' else 'pair.so')))
dll.pairRun.argtypes = [ct.c_int]*4+[ptr]*3
dll.pairRun.restype = ct.c_int


def one(base,d,phase,sub,cut,mirror):
    a,b = (d,0) if mirror else (0,d)
    u,v = np.roll(base,a),np.roll(base,b)
    # Exact disjointness includes all nearest-neighbour edges.
    assert not np.any((u!=0)&((v!=0)|(np.roll(v,1)!=0)|(np.roll(v,-1)!=0)))
    z = np.stack([u+v,u*np.exp(1j*phase)+v])
    z = np.c_[z,-z]/np.sqrt(2.)
    assert np.max(abs(abs(z[0])**2-abs(z[1])**2)) < 1.e-14
    inp = np.ascontiguousarray(np.c_[z.real,z.imag])
    out,stats = np.empty((81,4,7)),np.empty(6)
    if dll.pairRun(a,b,int(cut),sub,inp,out,stats):
        raise ArithmeticError('Nonfinite numerical state')
    assert np.isfinite(out).all()
    # Local continuity: delta mass = left - right, delta moment = Y - 3(left+right).
    Y,L,R,A,B,M,J = np.moveaxis(out,-1,0)
    mass = np.max(abs(B-B[0]-L+R))
    moment = np.max(abs(M-M[0]-Y+3*(L+R)))
    return out, np.r_[stats,mass,moment]


def main():
    RAW.mkdir(exist_ok=True)
    profiles = {r:packet(N,cut=r) for r in [3,5]}
    np.savetxt(ROOT/'profiles.csv',np.column_stack(list(profiles.values())),
               header='radius3,radius5',delimiter=',',comments='')
    cases = [(d,3,'normal') for d in [12,10,16,20,24]]+[
             (12,5,'normal'),(12,3,'cut'),(12,3,'mirror')]
    with ThreadPoolExecutor(max_workers=int(os.environ.get('WORKERS','16'))) as pool:
        for sub in (50,100):
            for d,r,kind in cases:
                start = time.perf_counter()
                n = 64 if (sub,d,r,kind)==(100,12,3,'normal') else 32
                phases = np.arange(n)*2*np.pi/n
                result = list(pool.map(lambda p:one(profiles[r],d,p,sub,kind=='cut',kind=='mirror'),phases))
                out,stats = map(np.array,zip(*result))
                assert np.ptp(stats[:,3])<1.e-12 and stats[:,4:].max()<1.e-9
                assert stats[:,2].max()<1.e-12
                key=f'{d}_{r}_{kind}_{sub}'
                np.savez(RAW/f'{key}.npz',out=out,stats=stats)
                print(key,n,round(time.perf_counter()-start,2),flush=True)


if __name__=='__main__':
    main()
