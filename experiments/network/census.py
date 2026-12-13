"""Exact ranks for local alternating brackets on connected simple graphs."""
from itertools import combinations
from math import gcd
from collections import Counter, defaultdict
from pathlib import Path
import json
import networkx as nx

ROOT=Path(__file__).resolve().parent

def rank(cols):
    # Sparse fraction-free elimination over Q. Each column has indexed entries.
    basis={}
    for col in cols:
        s={k:v for k,v in col.items() if v}
        while s:
            i=min(s)
            if i not in basis:
                basis[i]=s
                break
            b=basis[i]
            a,y=b[i],s[i]
            s={k:a*s.get(k,0)-y*b.get(k,0) for k in s.keys()|b.keys()}
            g=gcd(*s.values())
            s={k:v//g for k,v in s.items() if v}
    return len(basis)

def columns(G,t):
    # Signed boundary and coefficients of T(x,Lx), collected by monomial.
    # x is arbitrary. No eigenvalue tolerance and no random test vectors.
    a,b,c=t
    edge={(a,b):1,(b,c):1,(a,c):-1}
    full=Counter(edge)
    for i,j,k in [(a,b,c),(b,c,a),(c,a,b)]:
        for u,v,sgn in [(j,k,1),(k,j,-1)]:
            full[i,min(u,v),max(u,v)]+=sgn*G.degree(v)
            for w in G[v]:
                full[i,min(u,w),max(u,w)]-=sgn
    return edge,dict(full)

def signature(cols):
    r=rank(x for x,y in cols)
    return [len(cols)-r,rank(y for x,y in cols)-r]

def orbits(triples,autos):
    # Invariant alternating coefficients transform with the induced parity.
    seen=set()
    for t in triples:
        if t in seen:continue
        signs={}
        ok=True
        for perm in autos:
            a,b,c=[perm[i] for i in t]
            sign=(-1)**((a>b)+(b>c)+(a>c))
            z=tuple(sorted((a,b,c)))
            if signs.setdefault(z,sign)!=sign:ok=False
        seen.update(signs)
        if ok:yield signs

def grouped(cols,group):
    v=[Counter(),Counter()]
    for t,s in group.items():
        for i,col in enumerate(cols[t]):
            for k,c in col.items():v[i][k]+=s*c
    return v

def examine(G):
    D=dict(nx.all_pairs_shortest_path_length(G))
    diameter=max(max(row.values()) for row in D.values())
    autos=list(nx.algorithms.isomorphism.GraphMatcher(G,G).isomorphisms_iter())
    triples=list(combinations(sorted(G),3))
    cost={t:max(D[i][j] for i,j in combinations(t,2)) for t in triples}
    cols={t:columns(G,t) for t in triples}
    inv=[(cost[next(iter(g))],grouped(cols,g)) for g in orbits(triples,autos)]
    result={}
    for r in sorted(set([1,2,3,diameter])):
        full=signature([cols[t] for t in triples if cost[t]<=r])
        fixed=signature([v for d,v in inv if d<=r])
        assert 0<=fixed[1]<=full[1] and fixed[0]<=full[0]
        result[r]=full+fixed
    return dict(n=len(G),m=G.number_of_edges(),automorphisms=len(autos),
                radii=[result[r] for r in (1,2,3,diameter)])

def main():
    report=[]
    for i,G in enumerate(nx.graph_atlas_g()):
        if len(G)<4 or not nx.is_connected(G):continue
        d=examine(G)
        n=d['n']
        assert (d['radii'][2][1]>0)==(d['m']<n*(n-1)//2)
        assert d['radii'][-1][0]==(n-1)*(n-2)*(n-3)//6
        report.append(dict(atlas=i,**d))
    assert len(report)==6+21+112+853
    totals=[]
    for n in [4,5,6,7,0]:
        rows=[d for d in report if not n or d['n']==n]
        r=[[sum(d['radii'][j][k]>0 for d in rows) for k in range(4)] for j in range(4)]
        print(n,len(rows),r,flush=True)
        totals.append(dict(n=n,count=len(rows),positive=r))
    (ROOT/'census.json').write_text(json.dumps(dict(summary=totals,graphs=report),separators=(',',':')))

if __name__=='__main__':main()
