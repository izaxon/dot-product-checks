"""Audit of the original one-real-amplitude sector on the stored 27P trajectories.
Run from this directory. Only --measure needs the 27P binary snapshots.
"""
import csv
import json
from itertools import product
from pathlib import Path
import sys
import numpy as np
import networkx as nx

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'sector.csv'


def projection(z, s):
    """Minimum squared relative residual with one axis per sign, up to global phase."""
    total = np.sum(s * z**2)
    m = np.vdot(z, z).real
    rotated = z * np.exp(-0.5j * np.angle(total))
    direct = np.sum(np.where(s > 0, rotated.imag, rotated.real)**2) / m
    result = (1 - abs(total) / m) / 2
    assert abs(result - direct) < 1e-12
    return max(0., result)


def free(z):
    """Farthest vertex of a planar sum of segments. All signs unconstrained."""
    v = z**2
    v = v[np.abs(v) > 0]
    v = np.where((v.imag < 0) | ((v.imag == 0) & (v.real < 0)), -v, v)
    v = v[np.argsort(np.angle(v))]
    # From the all-minus vertex to its opposite in angular order.
    walk = 2*np.r_[0j, np.cumsum(v)] - np.sum(v)
    return max(0., (1 - np.max(abs(walk)) / np.vdot(z, z).real)/2)


def checks():
    rng = np.random.default_rng(20261221)
    for n in range(2, 11):
        signs = np.array(list(product([-1, 1], repeat=n)))
        for k in range(12):
            z = rng.normal(size=n) + 1j*rng.normal(size=n)
            if k == 0:
                z = rng.choice([0, 1, -1, 1j, 1-1j], size=n)
                z[0] = 1
            oracle = (1 - np.max(abs(signs @ (z*z))) / np.vdot(z, z).real) / 2
            assert abs(free(z) - oracle) < 2e-13
            assert abs(free(np.exp(.34j)*z) - oracle) < 2e-13
    # Positive control and false friend on the same connected bipartite graph.
    A = np.array([[0, 3.], [3., 0]])
    s = np.array([1, -1])
    for z, f in [(np.array([1., 1j]), 0.), (np.ones(2), .5),
                 (np.array([1., -1.]), .5)]:
        assert abs(projection(z, s)-f) < 1e-13
        assert free(z) < 1e-13
        assert abs(np.vdot(z, A@z).real) == (0 if f == 0 else 6)
    # A pulse and an exactly interfering pair on a four-cycle.
    B = np.array([[0,1.5,0,1.5],[1.5,0,1.5,0],[0,1.5,0,1.5],[1.5,0,1.5,0]])
    s = np.array([1,-1,1,-1])
    D = np.where(s > 0, 1., 1j)
    J = D.conj()[:,None]*(1j*B)*D
    assert np.max(abs(J.imag)) == 0 and np.max(abs(J+J.T)) == 0
    e,V = np.linalg.eigh(B)
    for t in (0., .3, .7, 2.):
        U = (V*np.exp(1j*t*e)) @ V.T
        R = D.conj()[:,None]*U*D
        assert np.max(abs(R.imag)) < 1e-13
        assert abs(abs(U[1,0]+U[1,2])**2 - np.sin(3*t)**2) < 1e-13
        assert abs(U[1,0]-U[1,2]) < 1e-13
        for _ in range(6):
            z = rng.normal(size=4)+1j*rng.normal(size=4)
            assert abs(projection(U@z,s)-projection(z,s)) < 1e-13
            delta = abs(np.vdot(z,B@z).real)/(3*np.vdot(z,z).real)
            assert 2*projection(z,s) >= 1-np.sqrt(1-delta**2)-1e-13
    # All colorings of the elementary switch; old/new supports form a triangle.
    old = [(0,1),(1,2),(2,3)]
    new = [(0,2),(1,2),(1,3)]
    assert min(sum(p[i] == p[j] for i,j in old+new)
               for p in product([-1,1],repeat=4)) == 2
    print('108 exhaustive sign checks, controls and switch checks passed')


def inputs():
    for series,filename in [('main','transfer.csv'),('guard','guard_transfer.csv')]:
        with (ROOT/filename).open() as f:
            for r in csv.DictReader(f):
                if int(r['normalized']):
                    yield ('fine' if float(r['h']) < .002 else series),r


def measure():
    from blind import decode
    from common import initial
    rows = []
    for series,r in inputs():
        n, seed = int(r['n']), int(r['seed'])
        prefix = 'safe' if series=='guard' else ''
        file = ROOT/'work'/f"{prefix}pair_{n}_{seed}_1_{r['h']}.bin"
        states = np.memmap(file, dtype=[('z','<c16',(n,)),('q','<i4',(n,4))], mode='r')
        assert len(states)==386
        assert np.max(abs(states[0]['z'] - initial(seed,n,'sphere'))) < 1e-12
        for k,metric in [(0,None),(193,'score'),(385,'late')]:
            z,Q = states[k]['z'],states[k]['q']
            d = (Q>=0).sum(axis=1)
            i,b = np.where(Q > np.arange(n)[:,None])
            j = Q[i,b]
            G = nx.from_edgelist(zip(i.tolist(),j.tolist()))
            assert G.size()==3*n//2 and nx.is_connected(G)
            assert all(G.degree(a)==d[a] and set(G[a])==set(Q[a][Q[a]>=0]) for a in range(n))
            bip = nx.is_bipartite(G)
            y = z*np.sqrt(3/d)
            m = np.vdot(z,z).real
            H = np.sum(abs(y[i]-y[j])**2)
            offset = H-3*m
            if k==0:
                base = offset
            assert abs(offset-base) < 1e-6
            delta = abs(offset)/(3*m)
            floor = delta**2/(2*(1+np.sqrt(1-delta**2)))
            unrestricted = free(z)
            if series == 'main' and seed == 280004 and n == 256 and k == 385:
                obj = dict(series=series, n=n, seed=seed, t=k/2,
                           edges=np.stack((i,j),axis=1).tolist(),
                           z=[[u.real,u.imag] for u in z])
                (ROOT/'sector_witness.json').write_text(json.dumps(obj,indent=None)+'\n',
                                                        encoding='utf-8',newline='\n')
            score = err = exact = ''
            if bip:
                color = nx.bipartite.color(G)
                exact = projection(z, np.array([2*color[a]-1 for a in range(n)]))
                assert exact+1e-11 >= floor
            if metric:
                s = 2*decode(states[k-1]['z'],z)[0].astype(int)-1
                score = np.mean(s[i]!=s[j])
                assert abs(score-float(r[metric])) < 1e-13
                err = projection(z,s)
                assert unrestricted <= err + 1e-12
            rows.append(dict(series=series,n=n,seed=seed,t=k/2,bip=int(bip),score=score,
                             assigned=err,free=unrestricted,exact=exact,offset=offset,
                             drift=abs(offset-base),floor=floor))
    assert len(rows)==243
    with OUT.open('w',newline='') as f:
        writer=csv.DictWriter(f, fieldnames=rows[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def audit():
    with OUT.open() as f:
        rows=list(csv.DictReader(f))
    source={(s,r['n'],r['seed']):r for s,r in inputs()}
    keys={(r['series'],r['n'],r['seed'],float(r['t'])) for r in rows}
    assert len(rows)==len(keys)==243 and keys=={(*k,t) for k in source for t in (0,96.5,192.5)}
    for s in ('main','guard','fine'):
        for t in (0,96.5,192.5):
            for n in (256,1024,2048,0):
                a=[r for r in rows if r['series']==s and float(r['t'])==t and (not n or int(r['n'])==n)]
                def col(k):return np.array([float(r[k]) for r in a])
                summary=[s,t,n,len(a),int(sum(col('bip')))]
                if t:
                    assert min(col('assigned')-col('free'))>=-1e-12
                    for r in a:
                        ref=source[(s,r['n'],r['seed'])]
                        assert abs(float(r['score'])-float(ref['score' if t==96.5 else 'late']))<1e-13
                    summary+=['cross/assigned',round(float(np.median(col('score'))),6),
                              round(float(np.median(col('assigned'))),6)]
                summary+=['free median/min',round(float(np.median(col('free'))),6),
                          round(float(min(col('free'))),6)]
                if n==0 or s=='main':print(*summary)
    print('min absolute initial offset',min(abs(float(r['offset'])) for r in rows if float(r['t'])==0))
    print('max drift',max(float(r['drift']) for r in rows))


if __name__=='__main__':
    checks()
    if '--measure' in sys.argv:measure()
    audit()
