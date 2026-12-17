"""Second implementation: propagate individual arrivals on the infinite line.
For four inputs compare exact cycles of the interior to the packed simulator.
For <=3 inputs compare with the analytical classification.
"""
from collections import Counter
import csv
from itertools import product,combinations
from math import comb
from concurrent.futures import ProcessPoolExecutor
from traps import ROOT,SIZES,save


def move(x,m):
    left,right=x
    l={i-1 for i in left}
    r={i+1 for i in right}
    doubles=l&r
    # A simultaneous arrival flips the memory, both bits keep moving.
    # A marked site with just one arrival reflects it.
    bounce=(l^r)&m
    return (l^bounce,r^bounce),m^doubles


def cycle(sites,directions,n):
    x=({i for i,d in zip(sites,directions) if d<0},
       {i for i,d in zip(sites,directions) if d>0})
    m=set()
    seen={}
    window=set(range(n))
    for t in range(10001):
        l,r=x
        assert len(l)+len(r)==len(sites)
        assert not any(i>=n for i in l) and not any(i<0 for i in r) and m<=window
        key=(frozenset(l&window),frozenset(r&window),frozenset(m))
        if key in seen:
            return len(key[0])+len(key[1]),t-seen[key],t
        seen[key]=t
        x,m=move(x,m)
    raise AssertionError('unresolved')


def run(n):
    rows=[]
    for k in range(1,5):
        histogram=Counter()
        latest=0
        for sites in combinations(range(n),k):
            for dirs in product((-1,1), repeat=k):
                remaining,period,t=cycle(sites,dirs,n)
                latest=max(latest,t)
                histogram[remaining,period]+=1
                if k<=3:
                    trapped=(k==3 and len({i%2 for i in sites})==1
                             and dirs[0]==1 and dirs[-1]==-1)
                    if trapped:
                        a,b,c=sites
                        assert (remaining,period)==(1,b-a if dirs[1]==1 else c-b)
                    else:
                        assert (remaining,period)==(0,1)
        hits=sum(v for (r,p),v in histogram.items() if r and p>=2)
        total=sum(histogram.values())
        assert total==comb(n,k)*2**k
        if k<4:
            assert hits==(4*comb(n//2,3) if k==3 else 0)
        else:
            with open(ROOT/'periods.csv') as f:
                expected={(int(row['pulses']),int(row['period'])):int(row['count'])
                          for row in csv.DictReader(f) if int(row['n'])==n and row['mode']=='live'}
            assert histogram==expected
            with open(ROOT/'counts.csv') as f:
                row=next(row for row in csv.DictReader(f) if int(row['n'])==n and row['mode']=='live')
                assert int(row['bound'])==hits and int(row['latest'])==latest
        rows.append(dict(n=n,initial=k,total=total,bound=hits,latest=latest,
                         stationary_current=histogram[2,1],max_period=max(p for r,p in histogram)))
    print(n,rows[-2:],flush=True)
    return rows


if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=5) as pool:
        results=list(pool.map(run,SIZES))
    save('audit.csv',[r for rows in results for r in rows])
