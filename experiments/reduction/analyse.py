"""Score all time samples and preserve a compact, seed-level audit trail."""
from pathlib import Path
import csv
import json
import math
import sys
import numpy as np

ROOT = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent/'particles'))
from survey import score, window, longest

ARMS = ['L','D0','De','R']
SEEDS = np.arange(240100,240164)


def wilson(h,n=64):
    z = 1.959963984540054
    c = (h+z*z/2)/(n+z*z)
    u = z*math.sqrt(h*(1-h/n)+z*z/4)/(n+z*z)
    return [max(0.,c-u),min(1.,c+u)]


def score_one(P):
    P = P/P.sum(1,keepdims=True)
    s = score(P)
    windows = window(P)
    center = windows.argmax(1)
    mass = windows.max(1)
    a,b = longest(mass>=.5)
    assert (b-a>=160) == s['hit']
    # Alignment by strongest window, not a fit. Only report on hits.
    overlap = None
    if s['hit']:
        final = np.roll(P[b],center[a]-center[b])
        overlap = float(np.sqrt(P[a]*final).sum())
    return [int(s['hit']),int(s['mobile']),a/2,b/2,(b-a)/2,s['peak'],s['mean'],overlap]


def pairs(a,b):
    both,only_a,only_b,neither = [int(((a==u)&(b==v)).sum())
                                  for u,v in [(1,1),(1,0),(0,1),(0,0)]]
    return [both,only_a,only_b,neither]


def analyse(subs):
    rows = []
    summary = {}
    results = {}
    for sub in subs:
        for sign in (-1,1):
            by_arm = {}
            results[sign,sub] = by_arm
            for arm in ARMS:
                key = f'{arm}_{sign}_{sub}'
                with np.load(ROOT/'raw'/f'{key}.npz') as raw:
                    waves,stats,seconds = raw['P'],raw['stats'],raw['times']
                assert waves.shape == (64,801,32)
                assert np.isfinite(waves).all() and (waves>=0).all()
                measurements = []
                for i,P in enumerate(waves):
                    r = score_one(P)
                    measurements.append(r)
                    rows.append([sub,sign,arm,int(SEEDS[i]),*r,*stats[i],seconds[i]])
                a = np.array(measurements,float)
                by_arm[arm] = a
                hit = int(a[:,0].sum())
                summary[key] = dict(hit=hit,mobile=int(a[:,1].sum()),ci=wilson(hit),
                    medDuration=float(np.median(a[:,4])),maxDuration=float(a[:,4].max()),
                    medHitDuration=float(np.median(a[a[:,0]==1,4])) if hit else None,
                    medOverlap=float(np.nanmedian(a[:,7])) if hit else None,
                    maxPeak=float(a[:,5].max()),medianPeak=float(np.median(a[:,5])),
                    medianLate=float(np.median(a[:,6])),H0=float(np.median(stats[:,2])),
                    norm=float(stats[:,0].max()),energy=float(stats[:,1].max()))
            paired = {arm:pairs(by_arm['R'][:,0],by_arm[arm][:,0]) for arm in ARMS[:3]}
            _,b,c,_ = paired['L']
            p = sum(math.comb(b+c,j) for j in range(b,b+c+1))/2**(b+c)
            summary[f'pairs_{sign}_{sub}'] = dict(counts=paired,p=p)
    with (ROOT/'cases.csv').open('w',newline='',encoding='utf-8') as fp:
        w = csv.writer(fp,lineterminator='\n')
        w.writerow('sub sign arm seed hit mobile start end duration peak late overlap normDrift energyDrift H0 seconds'.split())
        for row in rows:
            w.writerow([f'{v:.10g}' if isinstance(v,float) else v for v in row])
    changes = {}
    for older,finer in zip(subs,subs[1:]):
        for sign in (-1,1):
            for arm in ARMS:
                a,b = (results[sign,i][arm] for i in (older,finer))
                changes[f'{arm}_{sign}_{older}_{finer}'] = dict(
                    hit=SEEDS[a[:,0]!=b[:,0]].tolist(),mobile=SEEDS[a[:,1]!=b[:,1]].tolist(),
                    maxDurationDelta=float(abs(a[:,4]-b[:,4]).max()))
    summary['changes'] = changes
    def decision(s):
        if summary[f'D0_-1_{s}']['hit']<16 or summary[f'L_-1_{s}']['hit']>3:
            return 'inconclusive'
        if summary[f'R_-1_{s}']['hit']>=16 and summary[f'pairs_-1_{s}']['p']<=.01:
            return 'pass'
        return 'fail'
    a,b = subs[-2:]
    valid = all(max(summary[f'{arm}_{sign}_{b}'][d] for d in ('energy','norm'))<1e-6 and
                len(changes[f'{arm}_{sign}_{a}_{b}']['hit'])<=3
                for arm in ARMS for sign in (-1,1))
    summary['decision'] = decision(b) if valid and decision(a)==decision(b) else 'inconclusive'
    if not valid and len(subs)<3:
        print('Run sub=200 for every arm')
    (ROOT/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n')
    print(summary['decision'])
    for k in [*(f'{arm}_-1_{b}' for arm in ARMS),f'pairs_-1_{b}','changes']:
        print(k,summary[k])
    print('in phase',[(key,summary[key]['hit'],summary[key]['maxPeak'])
                      for key in summary if '_1_' in key and not key.startswith('pairs')])


if __name__=='__main__':
    analyse([int(s) for s in sys.argv[1:]] or [50,100])
