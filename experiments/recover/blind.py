"""Recover a configuration of unoriented, distinct nonzero Fourier pairs.
No planted coordinates are imported in this module."""
from itertools import combinations
from collections import defaultdict, Counter

def canon(a):
    x,y=a
    return (x,y) if y>0 or (not y and x>0) else (-x,-y)

def options(p,q):
    x,y=p;u,v=q
    if x*v==y*u:return set()
    return {canon((x+u,y+v)),canon((x-u,y-v))}

def seed(triples):
    by=defaultdict(set)
    degree=Counter()
    for e in triples:
        degree.update(e)
        for i,j in combinations(e,2):by[i,j].add(sum(e)-i-j)
    for pair in sorted(by,key=lambda p:(-sum(degree[i] for i in p),p)):
        reached=set(pair)
        while True:
            new=set().union(*(e for e in triples if len(reached.intersection(e))==2))-reached
            if not new:break
            reached.update(new)
        if len(reached)==len(degree):return (*pair,min(by[pair]))
    raise ValueError('Pair closure insufficient')

def solve(n,edges):
    triples=sorted(set(tuple(sorted(t)) for t in edges))
    if any(len(set(t))!=3 or len(t)!=3 for t in triples) or set().union(*triples)!=set(range(n)):
        raise ValueError('Invalid data')
    i,j,k=seed(triples)
    around=[[] for _ in range(n)]
    for e in triples:
        for a in e:around[a].append(tuple(t for t in e if t!=a))
    stats=dict(anchor=[i,j,k],nodes=0,splits=0,dead=0)
    def recurse(given):
        stats['nodes']+=1
        used=set(given.values())
        while len(given)<n:
            best=None
            for a in range(n):
                if a in given:continue
                choices=None
                for b,c in around[a]:
                    if b in given and c in given:
                        trial=options(given[b],given[c])-used
                        choices=trial if choices is None else choices&trial
                        if not choices:
                            stats['dead']+=1
                            return
                if choices is not None:
                    if best is None or len(choices)<len(best[1]) or (len(choices)==len(best[1]) and len(around[a])>len(around[best[0]])):
                        best=(a,choices)
                    if len(choices)==1:break
            if best is None:raise ValueError('No closure')
            a,choices=best
            if len(choices)>1:
                stats['splits']+=1
                for z in sorted(choices):yield from recurse({**given,a:z})
                return
            given[a]=choices.pop();used.add(given[a])
        if all(given[c] in options(given[a],given[b]) for a,b,c in triples):
            yield [given[t] for t in range(n)]
    solutions=list(recurse({i:(1,0),j:(0,1),k:(1,1)}))
    return solutions,stats
