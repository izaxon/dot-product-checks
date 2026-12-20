"""Solo examples for the minimal adjacent exchanges. No pair tests."""
from itertools import permutations, product, combinations
import json
from pathlib import Path
HERE=Path(__file__).parent

def paths():
    # The total rightward displacement is three. Each event adds at most one.
    for order in permutations([(0,0),(1,0),(0,1)]):
        a=[3,1,0];trace=[]
        for i,b in order:
            m=1<<b
            if not (a[i]&m) or a[i+1]&m:break
            trace.append(tuple(a))
            a[i]^=m;a[i+1]^=m
        else:
            assert a==[0,3,1]
            yield trace,order

def options(trace,order,r):
    pos=[];neg=[set(),set()]
    for w,e in zip(trace,order):
        s=w+(0,)*21
        for i,d,b in product(range(24),[1,-1],range(2)):
            if not (s[i]>>b&1) or s[(i+d)%24]>>b&1:continue
            val=sum(s[(i+k*d)%24]<<(2*(k+2)) for k in range(-r,r+2))
            if (i,b)==e and d==1:pos.append((val,b))
            else:neg[b].add(val)
    groups=[]
    for a,b in pos:
        diffs={a^x for x in neg[b]}
        if 0 in diffs:return []
        for k in range(13):
            masks=[sum(1<<j for j in c) for c in combinations(range(4-2*r,8+2*r),k)]
            terms=[(m,m&a,b) for m in masks if all(m&d for d in diffs)]
            if terms:groups.append(terms);break
    return list(product(*groups))

if __name__=="__main__":
    candidates=[]
    for trace,order in paths():
        for r in range(3):
            sets=options(trace,order,r)
            print(trace,r,len(sets))
            candidates.extend(dict(id=len(candidates)+1,r=r,terms=t) for t in sets)
    (HERE/"exchange.json").write_text(json.dumps(candidates,separators=(",",":"))+"\n")
