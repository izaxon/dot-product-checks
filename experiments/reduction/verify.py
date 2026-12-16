"""Audit the archived rows independently, then cross-check raw arrays if present."""
import csv
from collections import Counter
import json
import math
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent
S = json.loads((ROOT/'summary.json').read_text())
with (ROOT/'cases.csv').open() as fp:
    rows = list(csv.DictReader(fp))
assert len(rows)==1024
all_hits = {}
for sub in [50,100]:
    for sign in [-1,1]:
        for arm in ['L','D0','De','R']:
            key = f'{arm}_{sign}_{sub}'
            selected = [r for r in rows if (r['sub'], r['sign'], r['arm'])==(str(sub),str(sign),arm)]
            assert [int(r['seed']) for r in selected] == list(range(240100,240164))
            def col(k):
                return np.array([float(r[k]) for r in selected])
            hits = col('end')-col('start')>=80
            assert np.array_equal(hits,col('hit')) and np.all(col('mobile')<=hits)
            assert hits.sum()==S[key]['hit'] and col('mobile').sum()==S[key]['mobile']
            assert max(col('energyDrift').max(),col('normDrift').max())<1.e-6
            all_hits[arm,sign,sub] = hits
            if sign==1: assert col('peak').max()<.225
            if sub==100: assert np.array_equal(hits,all_hits[arm,sign,50])
            file = ROOT/'raw'/f'{key}.npz'
            if file.exists():
                P = np.load(file)['P']
                assert np.max(abs(P.sum(axis=2)-1))<1.e-6
                # Cumulative sums over extended intervals, no circular shifts.
                x = np.concatenate([P,P[:,:,:6]],axis=2)
                acc = np.pad(x.cumsum(axis=2),((0,0),(0,0),(1,0)))
                best = (acc[:,:,7:]-acc[:,:,:-7]).max(2)/P.sum(2)
                assert np.allclose(best.max(1), col('peak'),rtol=1.e-9,atol=0)
                bad = np.pad((best<.5).cumsum(axis=1),((0,0),(1,0)))
                assert np.array_equal(hits,((bad[:,161:]-bad[:,:-161])==0).any(1))
    r = all_hits['R',-1,sub]
    for arm in ['L','D0','De']:
        pairs = Counter(zip(r,all_hits[arm,-1,sub]))
        observed = [pairs[k] for k in [(1,1),(1,0),(0,1),(0,0)]]
        assert observed==S[f'pairs_-1_{sub}']['counts'][arm]
    assert (r.sum(),all_hits['L',-1,sub].sum())==(36,0)
    assert S[f'pairs_-1_{sub}']['p']==2.**-36
assert S['decision']=='pass'
C = json.loads((ROOT/'checks.json').read_text())
assert C['linearError']<1e-7 and len(C['modes'])==12
for m in C['modes']:
    x,y = map(np.array,(m['observed'],m['predicted']))
    assert np.linalg.norm(x-y)<1.e-6*np.linalg.norm(y)
starts = np.array(json.loads((ROOT/'starts.json').read_text()))
for row in starts:
    theta = np.random.Generator(np.random.PCG64(int(row[0]))).standard_normal(32)*.01
    assert np.max(abs(row[1:]-theta))<1.e-15
print('OK: 1024 runs, 64 phase vectors, 12 linear tests.')
