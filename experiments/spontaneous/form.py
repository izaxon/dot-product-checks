"""Run in full graph coordinates. Cache unmodified trajectories for both resolutions."""
import ctypes as ct
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import os
import time
import numpy as np

ROOT = Path(__file__).resolve().parent
RAW = ROOT / 'raw'
RAW.mkdir(exist_ok=True)
ptr = np.ctypeslib.ndpointer(np.float64, flags='C_CONTIGUOUS')
lib = ct.CDLL(str(ROOT / ('sim.dll' if os.name == 'nt' else 'sim.so')))
for f in (lib.form, lib.pairRun):
    f.argtypes = [ct.c_int]*4 + [ptr]*3
    f.restype = ct.c_int
SEEDS = [0, *range(240400, 240528)]  # 0 denotes the unperturbed control
WORKERS = int(os.getenv('JOBS', '16'))


def run(key):
    seed, sub = key
    noise = np.random.Generator(np.random.PCG64(seed)).standard_normal(64) if seed else np.zeros(64)
    u = np.exp(.01j*noise)/8
    z = np.r_[u, -u]
    out, stats = np.empty((801, 256)), np.empty(6)
    if lib.form(0, 0, 0, sub, np.r_[z.real,z.imag], out, stats):
        raise ArithmeticError(key)
    assert np.isfinite(out).all()
    np.savez(RAW/f'{seed}-{sub}.npz', field=out, stats=stats[:3])


if __name__ == '__main__':
    start = time.monotonic()
    with ThreadPoolExecutor(WORKERS) as pool:
        for i, _ in enumerate(pool.map(run, [(s, k) for k in (200, 100) for s in SEEDS]), 1):
            if i%16 == 0 or i == 258:
                print(i, round(time.monotonic()-start, 1), flush=True)
