"""25B. Exact integer dynamics on the infinite line. No discarded pulses."""
from pathlib import Path
from itertools import product
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor
import csv

ROOT=Path(__file__).resolve().parent
CLASSES={'A':(1,2,4,5,8),'B':(1,2,3,5,6,7,9,11,15)}
PROBES=((64,1),(65,1),(64,-1),(65,-1))


def code(name,key):
    if name=='A':
        reverse=3*(key%3)+key//3
    else:
        reverse=int(f'{key:04b}'[::-1],2)
    return min(key,reverse)


def rule(name,i):
    reps=CLASSES[name]
    return frozenset(k for k in range(1,9 if name=='A' else 16)
                     if i & (1<<reps.index(code(name,k))))


def mirror(x):
    return tuple((-p,-d) for p,d in reversed(x))


def advance(x,gate,name):
    arrivals=[(p+d,d) for p,d in x]
    n={}
    for p,d in arrivals:
        n[p]=n.get(p,0)+1
    out=[]
    for p,d in arrivals:
        if name=='A':
            key=3*n.get(p-1,0)+n.get(p+1,0)
        else:
            key=8*(p-2 in n)+4*(p-1 in n)+2*(p+1 in n)+(p+2 in n)
        out.append((p,-d if key in gate else d))
    return tuple(sorted(out))


def interior(x,limit=15):
    return tuple((p,d) for p,d in x if abs(p)<=limit)


def exterior(x):
    return frozenset((p,d) for p,d in x if p*d>=16)


def plus(x,d):
    return tuple(sorted(x+((-24*d,d),)))


def store_ok(steps):
    first=interior(steps[0],14)
    second=interior(steps[1],14)
    return (len(first)==len(second)==2 and first!=second and
            first==interior(steps[2],14) and
            all(sum(p*d>28 for p,d in x)==1 for x in steps))


def trial(key):
    name,i=key
    gate=rule(name,i)
    @lru_cache(maxsize=60000)
    def step(x):
        return advance(x,gate,name)
    def evolve(x,t):
        for _ in range(t):
            x=step(x)
        return x
    solves=[]
    for a,b in product(range(3,13),repeat=2):
        one=((-a,1),(0,1),(b,-1))
        zero=((-a,1),(0,1),(b,1))
        x,z=evolve(one,64),evolve(zero,64)
        assert mirror(x)==evolve(mirror(one),64)
        assert z==tuple((p+64,1) for p,d in zero)
        if not store_ok((x,step(x),step(step(x)))):
            continue
        tests=[]
        for t,d in PROBES:
            xx,zz=(x,z) if t==64 else (step(x),step(z))
            end=evolve(plus(xx,d),64)
            base=evolve(xx,64)
            free=evolve(plus(zz,d),64)
            empty=evolve(zz,64)
            assert end==mirror(evolve(mirror(plus(xx,d)),64))
            assert exterior(base)<=exterior(end) and exterior(empty)<=exterior(free)
            signal=exterior(end)-exterior(base)
            ref=exterior(free)-exterior(empty)
            assert ref=={(40*d,d)}
            assert len(end)==4 and len(set(end))==4
            tests.append((int(signal!=ref),int(interior(end)==interior(base)),signal))
        read=sum(x[0]<<j for j,x in enumerate(tests))
        intact=sum(x[1]<<j for j,x in enumerate(tests))
        phase=sum((tests[j][2]!=tests[j+1][2])<<(j//2) for j in (0,2))
        solves.append(dict(group=name,rule=i,a=a,b=b,read=read,intact=intact,phase=phase))
    return (dict(group=name,rule=i,active=i.bit_count(),stored=len(solves),
                 readable=sum(r['read']!=0 for r in solves),
                 every=sum(r['read']==15 for r in solves),
                 preserved=sum(bool(r['read']&r['intact']) for r in solves),
                 phase=sum(r['phase']!=0 for r in solves)),solves)


def save(path,rows):
    with open(ROOT/path,'w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def main():
    keys=[(name,i) for name in CLASSES for i in range(2**len(CLASSES[name]))]
    with ProcessPoolExecutor(max_workers=10) as pool:
        out=list(pool.map(trial,keys,chunksize=4))
    rows=[row for row,cases in out]
    cases=[r for row,part in out for r in part]
    save('rules.csv',rows)
    if cases:
        save('writes.csv',cases)
    for name in CLASSES:
        g=[row for row in rows if row['group']==name]
        for k in ('stored','readable','every','preserved','phase'):
            print(name,k,sum(r[k]>0 for r in g),sum(r[k] for r in g))
    happy=sorted((r for r in cases if r['read']),
                 key=lambda r:(r['group'],r['rule'].bit_count(),r['rule'],r['a'],r['b']))
    print('first',happy[:2])
    print('preserved',next((r for r in happy if r['read']&r['intact']),None))


if __name__=='__main__':
    main()
