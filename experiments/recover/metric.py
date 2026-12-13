"""Identify a positive Gram matrix, up to scale, from complete support data."""
from itertools import combinations
from math import gcd
from collections import Counter
from blind import canon, options

def primitive(v):
    d=gcd(*v)
    if not d:return None
    if next(x for x in v if x)<0:d=-d
    return tuple(x//d for x in v)

def det(p,q):return p[0]*q[1]-p[1]*q[0]
def qform(p):
    x,y=p
    return x*x,2*x*y,y*y
def dot(x,y):return sum(i*j for i,j in zip(x,y))
def line(p,q):
    return primitive(tuple(a-b for a,b in zip(qform(p),qform(q))))
def meet(p,q):
    a,b,c=p;d,e,f=q
    t=primitive((b*f-c*e,c*d-a*f,a*e-b*d))
    if t and t[0]*t[2]>t[1]**2:return t

def relations(v):
    lookup={p:i for i,p in enumerate(v)}
    assert len(lookup)==len(v) and all(canon(p)==p and p!=(0,0) for p in v)
    return {(i,j,lookup[z]) for i,p in enumerate(v) for j in range(i+1,len(v))
            for z in options(p,v[j]) if z in lookup and lookup[z]>j}

def fit(v,edges):
    seen={tuple(sorted(f)) for f in edges}
    alltri=relations(v)
    if seen-alltri:raise ValueError('incompatible triple')
    missing=alltri-seen
    lines={f:{line(v[i],v[j]) for i,j in combinations(f,2)} for f in alltri}
    excluded=set().union(*(lines[f] for f in seen))
    counts=Counter()
    for i,f in enumerate(sorted(missing)):
        for p in lines[f]-excluded:counts[p]|=1<<i
    rays={r for p,q in combinations(counts,2) if (r:=meet(p,q))}
    # All other metrics lie on at most one candidate line. Its count is
    # attained off a finite set since differing nonparallel vectors can
    # always be made equally long by some positive definite matrix.
    def score(g):
        bits=0
        for p,m in counts.items():
            if not dot(p,g):bits|=m
        return bits.bit_count()
    valid={g:score(g) for g in rays if all(dot(g,p)!=0 for p in excluded)}
    generic=max((b.bit_count() for b in counts.values()),default=0)
    return dict(total=len(alltri),missing=len(missing),candidates=len(counts),
                generic=generic,valid=valid)

