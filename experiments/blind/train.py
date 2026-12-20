"""Solo examples only. This module never imports a collision rule or data."""
from itertools import permutations,combinations,product
from pathlib import Path
from math import prod
from functools import lru_cache
import json

HERE=Path(__file__).parent
ALPHA="01X2"   # index = inner bit + 2 * outer bit

def trajectories():
    for order in permutations([(0,0),(0,1),(1,1),(2,0)]):
        a=[3,1,0]
        trace=[]
        for i,b in order:
            trace.append("".join(ALPHA[x] for x in a))
            a[i]^=1<<b
        assert a==[0,3,1]
        yield trace,order

def encode(w):
    return sum(ALPHA.index(x)<<(2*i) for i,x in enumerate(w))

def examples(trace,order,r):
    negative=[set(),set()]
    positive=[]
    for phase,w in enumerate(trace):
        s=w.ljust(24,"0")
        padded=s[-r:]+s+s[:r]
        for i in range(len(s)):
            v=padded[i:i+2*r+1]
            for b in (0,1):
                if (i,b)==order[phase]:
                    positive.append((encode(v),b))
                else:negative[b].update((encode(v),encode(v[::-1])))
    return positive,negative

def shortest(a,b,negative,r):
    diffs={a^x for x in negative[b]}
    if 0 in diffs:return []
    for k in range(1,4*r+3):
        options=[]
        for positions in combinations(range(4*r+2),k):
            m=sum(1<<p for p in positions)
            if all(m&d for d in diffs):
                options.append((m,a&m,b))
        if options:return options

def generate():
    pools=[]
    for r in (2,3,4):
        for trace,order in trajectories():
            pos,neg=examples(trace,order,r)
            if any(a in neg[b] for a,b in pos):continue
            groups=[shortest(a,b,neg,r) for a,b in pos]
            pools.append(dict(r=r,trace=trace,groups=groups,
                 count=prod(map(len,groups)),reads=sum(g[0][0].bit_count() for g in groups)))
    return sorted(pools,key=lambda x:(x["r"],x["trace"]))

# Equivalence on every possible nine-site view, including unseen words.
FULL=(1<<(1<<18))-1
@lru_cache(None)
def column(j):
    k=1<<j
    return (FULL//((1<<(2*k))-1))*(((1<<k)-1)<<k)

@lru_cache(None)
def cube(m,v):
    result=FULL
    for j in range(18):
        if (m>>j)&1:result&=column(j) if v>>j&1 else ~column(j)
    return result

def mirror(x):
    return sum(((x>>(2*j))&3)<<(2*(8-j)) for j in range(9))

def distinct(pools):
    unique={}
    for pool in pools:
        shift=2*(4-pool["r"])
        for terms in product(*pool["groups"]):
            table=[0,0]
            tests=[]
            for m,v,b in terms:
                m<<=shift;v<<=shift
                table[b]|=cube(m,v)|cube(mirror(m),mirror(v))
                tests.append([m,v,b])
            key=tuple(table)
            if key not in unique:
                unique[key]=dict(id=len(unique)+1,r=pool["r"],trace=pool["trace"],
                    reads=pool["reads"],terms=tests,copies=0)
            unique[key]["copies"]+=1
    return list(unique.values())

if __name__=="__main__":
    pools=generate()
    for x in pools:print(x["r"],x["trace"],x["reads"],[len(g) for g in x["groups"]],x["count"])
    rules=distinct(pools)
    print("distinct",len(rules))
    (HERE/"rules.json").write_text(json.dumps(rules,separators=(",",":"))+"\n")
    print("total",sum(x["count"] for x in pools))
    (HERE/"pools.json").write_text(json.dumps(pools,separators=(",",":"))+"\n")
