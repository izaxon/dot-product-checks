"""Independent 25B verifier. Two integer bit planes with separated experiments.
No pulse trajectories, lookup tables or stepping code imported from scan.py.
"""
from pathlib import Path
from itertools import product
import csv
from concurrent.futures import ProcessPoolExecutor

ROOT=Path(__file__).resolve().parent
GAPS=list(product(range(3,13),repeat=2))
# No occupied bit can move more than 129 steps in this experiment.
def pack(cases):
    return tuple(sum(1<<(320*j+160+p) for j,c in enumerate(cases) for p,d in c if d==v)
                 for v in (-1,1))


def unpack(state,j):
    return tuple((plane>>(320*j))&((1<<320)-1) for plane in state)


def entries(name,number):
    digits=3 if name=='A' else 2
    width=2 if name=='A' else 4
    words=list(product(range(digits),repeat=width))[1:]
    reps=sorted(set(min(w,w[::-1]) for w in words))
    return [w for w in words if number>>reps.index(min(w,w[::-1]))&1]


def scatter(state,name,table,ring=None):
    l,r=state
    if ring:
        def shift(s,k):
            k%=ring
            return ((s<<k)|(s>>(ring-k)))&((1<<ring)-1)
    else:
        def shift(s,k):
            return s<<k if k>0 else s>>(-k)
    n=l|r
    if name=='A':
        z=[(~shift(n,i),shift(l^r,i),shift(l&r,i)) for i in (1,-1)]
    else:
        z=[(~shift(n,i),shift(n,i)) for i in (2,1,-1,-2)]
    reflect=0
    for word in table:
        if name=='A':
            a,b=word
            reflect |= z[0][a]&z[1][b]
        else:
            a,b,c,d=word
            reflect |= z[0][a]&z[1][b]&z[2][c]&z[3][d]
    toggle=(l^r)&reflect
    return l^toggle,r^toggle


def fly(state,n,reverse=False):
    a,b=state[::-1] if reverse else state
    x=(a>>1)|((a&1)<<(n-1)), ((b<<1)&((1<<n)-1))|(b>>(n-1))
    return x[::-1] if reverse else x


def rings(i):
    table=entries('B',i)
    for n in range(3,9):
        def flip(s):
            return tuple(int(f'{p:0{n}b}'[::-1],2) for p in s[::-1])
        def update(s):
            return scatter(fly(s,n),'B',table,n)
        for state in product(range(1<<n),repeat=2):
            end=update(state)
            assert sum(map(int.bit_count,state))==sum(map(int.bit_count,end))
            assert flip(end)==update(flip(state))
            assert fly(scatter(end,'B',table,n),n,True)==state
    print('B',i,'ring checks',sum(4**n for n in range(3,9)))


def filterbits(x,mask):
    return tuple(i&mask for i in x)


def audit(args):
    name,i,record,archive=args
    table=entries(name,i)
    def step(state):
        l,r=state
        return scatter((l>>1,r<<1),name,table)
    def run(x,t):
        for _ in range(t):
            x=step(x)
        return x
    # Include the 100 blank controls next to the 100 writing trials.
    start=pack([[(-a,1),(0,1),(b,d)] for d in (-1,1) for a,b in GAPS])
    x=run(start,64)
    xx=step(x)
    xxx=step(xx)
    ok=[]
    for j,(a,b) in enumerate(GAPS):
        blank=unpack(x,j+100)
        assert blank==(0,sum(1<<(160+p+64) for p in (-a,0,b)))
        local=[]
        for s in (x,xx,xxx):
            l,r=unpack(s,j)
            assert l.bit_count()+r.bit_count()==3
            inner=filterbits((l,r),((1<<29)-1)<<146)
            outside=(l&((1<<132)-1)).bit_count()+(r>>189).bit_count()
            if sum(map(int.bit_count,inner))==2 and outside==1:
                local.append(inner)
        if len(local)==3 and local[0]==local[2] and local[0]!=local[1]:
            ok.append(j)
    assert len(ok)==int(record['stored'])==len(archive)
    if not ok:
        assert all(int(record[k])==0 for k in ('readable','every','preserved','phase'))
        return 0
    answers={j:[] for j in ok}
    for d,state in product((1,-1),(x,xx)):
        probe=pack([[(-24*d,d)]]*200)
        with_probe=run(tuple(a|b for a,b in zip(state,probe)),64)
        without=run(state,64)
        def output(j):
            a,b=unpack(with_probe,j),unpack(without,j)
            # Sensors point outwards at x <= -16 and x >= 16.
            return (a[0]^b[0])&((1<<145)-1),(a[1]^b[1])>>176
        for j in ok:
            signal=output(j)
            blank=output(j+100)
            assert blank==((0,1<<24) if d==1 else (1<<120,0))
            lo,hi=unpack(with_probe,j),unpack(without,j)
            mask=((1<<31)-1)<<145
            answers[j].append((signal!=blank, filterbits(lo,mask)==filterbits(hi,mask),signal))
    for j,v in answers.items():
        row=archive[GAPS[j]]
        assert int(row['read'])==sum(r[0]<<h for h,r in enumerate(v))
        assert int(row['intact'])==sum(r[1]<<h for h,r in enumerate(v)),(i,row,GAPS[j],v)
        assert int(row['phase'])==int(v[0][2]!=v[1][2])+2*int(v[2][2]!=v[3][2])
    for key,fn in [('readable',lambda r:r['read']>0),('every',lambda r:r['read']==15),
                   ('preserved',lambda r:bool(r['read']&r['intact'])),('phase',lambda r:r['phase']>0)]:
        assert sum(fn(r) for r in archive.values())==int(record[key])
    return len(ok)


def main():
    archive={}
    with open(ROOT/'writes.csv') as f:
        for r in csv.DictReader(f):
            archive.setdefault((r['group'],int(r['rule'])),{})[int(r['a']),int(r['b'])]={
                k:int(r[k]) for k in ('read','intact','phase')}
    with open(ROOT/'rules.csv') as f:
        rows=list(csv.DictReader(f))
    jobs=[(r['group'],int(r['rule']),r,archive.get((r['group'],int(r['rule'])),{})) for r in rows]
    assert [(g,i) for g,i,_,_ in jobs]==[(g,i) for g,m in [('A',32),('B',512)] for i in range(m)]
    with ProcessPoolExecutor(max_workers=8) as pool:
        print('writes verified',sum(pool.map(audit,jobs,chunksize=8)))
        list(pool.map(rings,(1,2)))


if __name__=='__main__':
    main()
