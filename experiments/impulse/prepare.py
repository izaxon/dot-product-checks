"""Prospective selection using the full 24A graph. Never inspect post-kick data."""
import csv
import sys
import time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'reduction'))
from run import start, state, integrate, intensity
RAW = ROOT/'raw'
theta = np.exp(2j*np.pi*np.arange(32)/32)
seeds = range(240200,240264)


def prepare(seed, sub):
    z = start(seed,-1)
    y, stats, _ = integrate('R',state('R',z),sub)
    P = intensity(y)
    P /= P.sum(1,keepdims=True)
    mass = sum(np.roll(P,j,1) for j in range(-3,4)).max(1)
    r = abs(P@theta)
    lasts = np.lib.stride_tricks.sliding_window_view(mass,161).min(1)
    candidates = np.flatnonzero((lasts>=.5)&(r[160:]>=.35))+160
    if len(candidates):
        j = candidates[0]
        return [seed,j/2,mass[j],r[j],*stats[:2]],y[j]/np.linalg.norm(y[j])
    return [seed,-1,None,None,*stats[:2]],None


def main():
    RAW.mkdir(exist_ok=True)
    for sub in (100,200):
        t = time.perf_counter()
        with ThreadPoolExecutor(max_workers=16) as pool:
            result = list(pool.map(lambda seed:prepare(seed,sub),seeds))
        with (ROOT/f'selection{sub}.csv').open('w',newline='') as fp:
            w = csv.writer(fp,lineterminator='\n')
            w.writerow(['seed','time','M7','r','normDrift','energyDrift'])
            w.writerows(row for row,_ in result)
        selected = [(r[0],z) for r,z in result if z is not None]
        np.savez(RAW/f'packets{sub}.npz',seeds=[p[0] for p in selected],z=[p[1] for p in selected])
        print(sub,len(selected),[p[0] for p in selected],time.perf_counter()-t,flush=True)


if __name__=='__main__':
    main()
