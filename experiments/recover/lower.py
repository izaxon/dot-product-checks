"""Check connected triple systems not necessarily generated from a single pair."""
from itertools import combinations,product
from math import gcd
from collections import Counter
from pathlib import Path
import json
from itertools import permutations
from functools import lru_cache

def sign(p):
    for x in p:
        if x:return p if x>0 else tuple(-i for i in p)
    return p

def ratio(p):
    p=sign(p);d=gcd(*p)
    return tuple(i//d for i in p)

def parallel(a,b):
    return ratio(a)==ratio(b)

def add(p,q,s):return tuple(x+s*y for x,y in zip(p,q))
def grow(v,out,N):
    n=len(v)
    out.add(v)
    if n<N:
        for i,j in combinations(range(n),2):
            if parallel(v[i],v[j]):continue
            for s in (1,-1):
                u=sign(add(v[i],v[j],s))
                if u not in v:grow(v+(u,),out,N)
    if n+2<=N:
        h=tuple(p+(0,) for p in v)
        u=(0,)*len(v[0])+(1,)
        for p in h:grow(h+(u,add(p,u,1)),out,N)

def project(v,f):
    k=next(i for i,a in enumerate(f) if a)
    w=tuple(sign(tuple(f[k]*p[t]-p[k]*f[t] for t in range(len(f)) if t!=k)) for p in v)
    if len(set(w))<len(w) or any(not any(p) for p in w):return None
    return w

def children(v):
    seen=set()
    for a,b,c in combinations(v,3):
        for s,t in product((1,-1),repeat=2):
            f=add(add(a,b,s),c,t)
            if not any(f):continue
            f=ratio(f)
            if f in seen:continue
            seen.add(f)
            w=project(v,f)
            if w:yield w

def relations(v):
    idx={p:k for k,p in enumerate(v)}
    dirs=[ratio(p) for p in v]
    T=[]
    for i,j in combinations(range(len(v)),2):
        if dirs[i]==dirs[j]:continue
        for s in [1,-1]:
            k=idx.get(sign(add(v[i],v[j],s)),-1)
            if k>j:T.append((i,j,k))
    return T

def closure(T,n):
    for e in T:
        S=set(e)
        while True:
            new=set().union(*(f for f in T if len(S.intersection(f))>=2))-S
            if not new:break
            S.update(new)
        if len(S)==n:return True
    return False

@lru_cache(None)
def canonE(E):
    deg=Counter(i for e in E for i in e)
    groups=[[i for i in deg if deg[i]==d] for d in sorted(set(deg.values()))]
    def image(p):
        a={i:j for j,i in enumerate(sum(p,()))}
        return tuple(sorted(tuple(sorted(a[x] for x in e)) for e in E))
    return min(image(p) for p in product(*(permutations(g) for g in groups)))

def run(N=7):
    starts=set()
    grow(((1,0),(0,1),(1,1)),starts,N)
    queue=list(starts)
    stats=Counter();unresolved=set()
    while queue:
        v=queue.pop()
        n=len(v);d=len(v[0]);r=n-d
        T=relations(v)
        stats[n,d,len(T)-r]+=1
        if d>2:queue.extend(children(v))
        for size in range(r,len(T)-1):
            for E in combinations(T,size):
                if len(set().union(*E))==n:
                    unresolved.add(canonE(tuple(sorted(E))))
    return len(starts),stats,unresolved

def verify():
    from blind import solve
    from metric import fit,relations as planar
    root=Path(__file__).parent
    records=json.loads((root/'witnesses.json').read_text())
    W={tuple(map(tuple,row['edges'])):row['examples'] for row in records}
    total,stats,remaining=run()
    classes=[]
    for E in sorted(remaining):
        row={'triples':E}
        n=len(set().union(*E))
        assert n==7
        if E in W:
            # Explicit alternative planar realizations, verified from integers.
            key=set()
            for v in W[E]:
                L=[x*x+y*y for x,y in v]
                key.add(ratio(sorted(L)))
                assert {t for t in planar(list(map(tuple,v))) if len({L[i] for i in t})==3}==set(E)
            assert len(key)==2
            row['outcome']='two witnesses'
        else:
            assert closure(E,n)
            solutions,_=solve(n,E)
            possible=0
            for v in solutions:
                f=fit(v,E)
                if f['generic']==f['missing']:
                    possible=-1
                    break
                possible+=sum(t==f['missing'] for t in f['valid'].values())
            assert possible!=1
            row['outcome']='continuum' if possible<0 else ('impossible' if not possible else 'multiple')
        classes.append(row)
    result=dict(starts=total,visited=sum(stats.values()),
                counts=[dict(n=n,d=d,excess=z,count=c) for (n,d,z),c in sorted(stats.items())],
                cases=classes)
    print(total,sum(stats.values()),len(classes),Counter(r['outcome'] for r in classes))
    (root/'lower.json').write_text(json.dumps(result,indent=2))
if __name__=='__main__':verify()
