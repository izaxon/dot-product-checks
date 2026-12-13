"""Identify the vorticity law up to scale from interior third-moment identities.
No determinant values are used to set up or eliminate the equations.
Python standard library, integer equations, modular lower rank + rational witness.
"""
from collections import defaultdict, Counter
from itertools import combinations,combinations_with_replacement
from fractions import Fraction as Q
from math import lcm,gcd,isqrt
from pathlib import Path
import json

root=Path(__file__).resolve().parent
P=1000000007
def neg(p):return -p[0],-p[1]
def add(p,q):return p[0]+q[0],p[1]+q[1]
def canon(p):return p if p[1]>0 or (p[1]==0 and p[0]>0) else neg(p)
def key(p,q):return tuple(sorted([canon(p),canon(q),canon(add(p,q))]))
def norm(p):return p[0]**2+p[1]**2
def det(p,q):return p[0]*q[1]-p[1]*q[0]

def system(S):
    # S is one representative per opposite pair. Assume zero coupling for
    # collinear inputs. The metric is from the preceding inverse experiment.
    assert all(canon(v)==v and v!=(0,0) for v in S)
    A=sorted(S|set(map(neg,S)))
    bysum=defaultdict(list)
    terms={}
    tri=set()
    for p,q in combinations_with_replacement(A,2):
        t=add(p,q)
        bysum[t].append((p,q))
        u,v=norm(p),norm(q)
        if p[0]*q[1]==p[1]*q[0] or u==v:continue
        k=key(p,q)
        # One scalar per triad; orientation by lexicographic label order
        # only. Cyclic permutations have equal sign, reversal opposite.
        sign=1 if (k.index(canon(q))-k.index(canon(p)))%3==1 else -1
        terms[p,q]=k,Q(sign*(u-v),u*v)
        if canon(t) in S:tri.add(k)
    tri=sorted(tri,key=lambda t:(max(map(norm,t)),t))
    ids={t:i for i,t in enumerate(tri)}
    rows=[]
    for s,B in bysum.items():
        if s>(0,0) or neg(s) not in bysum:continue
        for p,q in B:
            for r,t in bysum[neg(s)]:
                # Take one of each multiset and its simultaneous negation.
                if q>r or (p,q,r,t)>(neg(t),neg(r),neg(q),neg(p)):continue
                raw=Counter()
                interior=True
                four=(p,q,r,t)
                for a,b in combinations(four,2):
                    if (a,b) not in terms:continue
                    k,f=terms[a,b]
                    if k not in ids:interior=False
                    else:raw[ids[k]]+=f
                if not any(raw.values()):continue
                denom=lcm(*(c.denominator for c in raw.values()))
                row={j:int(c*denom) for j,c in raw.items() if c}
                divisor=gcd(*row.values())
                row={j:w//divisor for j,w in row.items()}
                rows.append((len(set(map(canon,four))),interior,row,four))
    return tri,rows

def eliminate(rows,n,limit):
    # Pivot largest index. Store normalized upper-index pivots and certificate.
    basis={};certificate=[]
    for _,_,row,inputs in sorted(rows,key=lambda r:len(r[2])):
        s={i:v%P for i,v in row.items() if v%P}
        while s:
            j=max(s)
            if j not in basis:
                b=pow(s[j],-1,P)
                basis[j]={i:t*b%P for i,t in s.items()}
                certificate.append(inputs)
                break
            w=s[j]
            for i,t in basis[j].items():
                s[i]=(s.get(i,0)-w*t)%P
                if not s[i]:del s[i]
        if len(basis)==limit:break
    return basis,certificate

def echelon_Q(rows):
    # Fraction-free sparse elimination on primitive integer rows.
    basis={}
    for _,_,row,_ in sorted(rows,key=lambda r:len(r[2])):
        s=row.copy()
        while s:
            j=max(s)
            if j not in basis:
                basis[j]=s
                break
            b=basis[j];v=s[j];w=b[j]
            a={i:w*s.get(i,0)-v*b.get(i,0) for i in s.keys()|b.keys()}
            g=gcd(*a.values())
            s={i:t//g for i,t in a.items() if t}
    return basis

def solve(basis,n):
    assert len(basis)==n-1
    u=[1]*n
    free=next(j for j in range(n) if j not in basis)
    for j in sorted(basis):
        u[j]=(-sum(v*u[i] for i,v in basis[j].items() if i!=j))%P
    return free,u

def reference(t):
    # Only for verification after solving. Pick signs giving p+q+r=0.
    p,q,r=t
    for b in (q,neg(q)):
        if canon(add(p,b))==r:return det(p,b)
    raise ValueError(t)

def trial(S):
    tri,rows=system(S)
    n=len(tri)
    inside=[r for r in rows if r[1]]
    stats=[]
    for size in (2,3,4):
        subset=[r for r in inside if r[0]<=size]
        basis,cert=eliminate(subset,n,n-1)
        if size<4:assert len(echelon_Q(subset))==len(basis)
        stats.append(dict(inputs=size,equations=len(subset),rank=len(basis),
                          free=n-len(basis)))
    free,candidate=solve(basis,n)
    selected=set(cert)
    exact=echelon_Q(r for r in inside if r[3] in selected)
    assert len(exact)==n-1
    pivot=next(i for i in range(n) if i not in exact)
    rates=[Q(1)]*n
    for j in sorted(exact):
        rates[j]=-sum(rates[i]*v for i,v in exact[j].items() if i!=j)/exact[j][j]
    assert all(rates)
    truth=[reference(t) for t in tri]
    assert all(v*truth[pivot]==w for v,w in zip(rates,truth))
    assert all(truth)
    assert all((c*truth[free]-a)%P==0 for c,a in zip(candidate,truth))
    residual=lambda row:sum(truth[i]*w for i,w in row.items())
    # Integer witness for upper bound on rank in characteristic zero.
    assert all(not residual(r[2]) for r in inside)
    fail=sum(bool(residual(r[2])) for r in rows)
    # Any one failed boundary equation raises the full rank to n.
    assert any(residual(r[2])%P for r in rows)
    return dict(pairs=len(S),unknown=n,interior=stats,violatedAfterProjection=fail,
                rankProjected=n,matched=n,anchor=tri[free],anchorValue=truth[free]),cert,[(t,str(v)) for t,v in zip(tri,rates)]

def cases():
    yield {canon((2,j)) for j in range(-4,2)}|{(0,1),(0,2)}
    for row in json.loads((root.parent/'rotation'/'results.json').read_text())['flows'][:3]:
        yield set(map(tuple,row['modes']))

if __name__=='__main__':
    assert not any(P%d==0 for d in range(2,isqrt(P)+1))
    records=[];certs=[];rates=[]
    for S in cases():
        record,cert,values=trial(S);rates.append(values)
        print(record,flush=True)
        records.append(record);certs.append(cert)
    (root/'rates.json').write_text(json.dumps(rates,separators=(',',':')))
    (root/'ranks.json').write_text(json.dumps(records,indent=2))
    (root/'quartets.json').write_text(json.dumps(certs,separators=(',',':')))


