"""Only past samples participate in detection."""
import csv
import numpy as np
from form import ROOT, RAW, SEEDS


def save(name, rows):
    with open(ROOT/name,'w',encoding='utf-8',newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def detect(m, length):
    good = m >= .50
    idx = np.arange(len(m))[:,None]
    runs = idx - np.maximum.accumulate(np.where(good, -1, idx), axis=0)
    possible = runs >= length
    for t in np.flatnonzero(possible.sum(axis=1) >= 2):
        centers = np.flatnonzero(possible[t])
        pairs = [(min(m[t,a],m[t,b]), m[t,a]+m[t,b], -a, -b)
                 for a in centers for b in centers if 12 <= b-a <= 52]
        if pairs:
            _, _, x, y = max(pairs)
            return int(t), int(-x), int(-y)
    return -1, -1, -1


def field(seed, sub):
    with np.load(RAW/f'{seed}-{sub}.npz') as f:
        x = f['field']
        return x[:,:128]+1j*x[:,128:], f['stats']


def masses(z):
    p = (abs(z)**2).reshape(-1,2,64).sum(axis=1)
    return p, sum(np.roll(p, i, axis=1) for i in range(-3,4))


def select(sub):
    rows = []
    for seed in SEEDS:
        z, (dm,dh,res) = field(seed,sub)
        assert np.allclose(z[:,:64],-z[:,64:],atol=1.e-14,rtol=0.)
        p,m = masses(z)
        assert np.max(abs(p[0]-1/32)) < 1.e-14
        if not seed:
            assert np.ptp(p,axis=1).max() < 1.e-14
        t,a,b = detect(m,41)
        t80,_,_ = detect(m,161)
        rows.append(dict(seed=seed, sub=sub, frame=t, a=a, b=b,
                         massA=m[t,a] if t>=0 else 0.,massB=m[t,b] if t>=0 else 0.,
                         frame80=t80, driftM=dm,driftH=dh,residual=res))
    print(sub, sum(r['frame']>=0 for r in rows), sum(r['frame80']>=0 for r in rows),
          max(r['driftM'] for r in rows), max(r['driftH'] for r in rows))
    return rows


if __name__ == '__main__':
    fine = select(200)
    coarse = select(100)
    save('selection.csv',fine+coarse)
    print('agreement', sum(i['frame']==j['frame'] and i['a']==j['a'] and i['b']==j['b']
                           for i,j in zip(fine[1:],coarse[1:])))
