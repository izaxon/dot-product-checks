"""25A. Exhaustive on four pulses, with exact finite-cycle certificates."""
from collections import Counter
import csv
from itertools import combinations, product
from pathlib import Path
import math
from concurrent.futures import ProcessPoolExecutor

ROOT = Path(__file__).resolve().parent
SIZES = (8,12,16,20,24)
MODES = ('live','no_write','no_read')


def step(state, mask, mode='live'):
    left,right,memory = state
    l,r = left >> 1, (right << 1) & mask
    swap = (l ^ r) & memory if mode != 'no_read' else 0
    return l ^ swap, r ^ swap, memory ^ (l & r) if mode != 'no_write' else memory


def starts(n):
    for sites in combinations(range(n),4):
        for dirs in product((0,1), repeat=4):
            l = r = 0
            for i, d in zip(sites,dirs):
                if d:
                    r |= 1 << i
                else:
                    l |= 1 << i
            yield l,r,0


def orbit(state, n, mode):
    mask = (1<<n)-1
    seen = {}
    for t in range(10001):
        l,r,m = state
        if not (l|r):
            return 0,1,t+1,m.bit_count()
        if state in seen:
            return l.bit_count()+r.bit_count(),t-seen[state],t,m.bit_count()
        if t==10000:
            break
        seen[state] = t
        state = step(state,mask,mode)
    return -1,-1,10000,-1


def run(n):
    rows, hist = [], []
    for mode in MODES:
        counts = Counter()
        last = 0
        for x in starts(n):
            k,p,t,m = orbit(x,n,mode)
            counts[k,p] += 1
            last = max(last,t)
        total = sum(counts.values())
        assert total==16*math.comb(n,4)
        hit = sum(c for (k,p),c in counts.items() if k>0 and p>=2)
        rows.append(dict(n=n,mode=mode,total=total,bound=hit,unknown=counts[-1,-1],latest=last))
        for (k,p),c in sorted(counts.items()):
            hist.append(dict(n=n,mode=mode,pulses=k,period=p,count=c))
    print(rows,flush=True)
    return rows,hist


def save(name,rows):
    with open(ROOT/name,'w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=5) as pool:
        results=list(pool.map(run,SIZES))
    for k,name in enumerate(('counts.csv','periods.csv')):
        save(name,[r for result in results for r in result[k]])
