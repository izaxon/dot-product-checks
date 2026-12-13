"""Identify the multiplier from equal-shape comparisons on integer disks.
Only Python's standard library. Integer elimination, then independent checks.
"""
from pathlib import Path
from math import gcd,isqrt
from fractions import Fraction as Q
import json

root=Path(__file__).resolve().parent
def norm(p):
    return p[0]**2+p[1]**2

def disk(M):
    r=isqrt(M)
    return sorted(((x,y) for x in range(-r,r+1) for y in range(r+1)
                   if (y>0 or x>0) and x*x+y*y<=M),key=lambda p:(norm(p),-p[0]))

def prime(z):
    # Direct Gaussian divisibility, independent of prime classification.
    x,y=z
    if norm(z)<2:return False
    for a,b in disk(isqrt(norm(z))):
        d=a*a+b*b
        if d>1 and (a*x+b*y)%d==0 and (a*y-b*x)%d==0:return False
    return True

def orbit(z):
    x,y=z
    return (x,y) if x>0 else (y,-x)

def reduce_row(basis,row):
    r={j:v for j,v in row.items() if v}
    while r:
        j=max(r)
        if j not in basis:
            basis[j]=r
            return True
        b=basis[j]
        r={i:b[j]*r.get(i,0)-r[j]*b.get(i,0) for i in r.keys()|b.keys()}
        c=gcd(*r.values())
        r={i:v//c for i,v in r.items() if v}
    return False

def rows(points):
    # Compare F(p,q) to the first F(u,v) with the same complex ratio q/p.
    # All ordered signs modulo simultaneous negation, in cutoff order.
    seen={}
    for j in range(len(points)):
        for i in range(j):
            for a,b in [(i,j),(j,i)]:
                x,y=points[a]
                u,v=points[b]
                n=x*x+y*y
                dot=x*u+y*v
                det=x*v-y*u
                if not det:continue
                g=gcd(n,dot,det)
                for sign in [1,-1]:
                    key=n//g,sign*dot//g,sign*det//g
                    weight=sign*det
                    if key not in seen:
                        seen[key]=a,b,weight
                        continue
                    c,d,w=seen[key]
                    row={}
                    for index,k in [(a,weight),(b,-weight),(c,-w),(d,w)]:
                        row[index]=row.get(index,0)+k
                    if any(row.values()):
                        yield norm(points[j]),row

def exact_solve(basis,n):
    # Gauge h(1)=0, h(1+i)=1. Unrelated free outer coordinates set to zero.
    x=[Q(0)]*n
    x[2]=Q(1)
    assert 0 not in basis and 2 not in basis
    for j,r in sorted(basis.items()):
        x[j]=-sum(v*x[i] for i,v in r.items() if i!=j)/r[j]
    return x

def verify(top=200,target=100):
    pts=disk(top)
    tests=iter(rows(pts))
    item=next(tests,None)
    basis={}
    ns=[norm(p) for p in pts]
    primes={orbit(p) for p in pts if norm(p)>2 and prime(p)}
    bounds=[]
    count=0
    # Candidate witnesses are never used as constraints in elimination.
    for M in range(2,top+1):
        while item is not None and item[0]<=M:
            _,r=item
            reduce_row(basis,r)
            assert not sum(Q(v,ns[j]) for j,v in r.items())
            for z in {orbit(pts[j]) for j in r}:
                if z in primes and 2*norm(z)>M:
                    assert not sum(v for j,v in r.items() if orbit(pts[j])==z)
            count+=1
            item=next(tests,None)
        n=sum(d<=M for d in ns)
        hidden=sorted([p for p in primes if norm(p)<=M<2*norm(p)])
        assert n-len(basis)==2+len(hidden)
        # Largest pivot first means rows with pivot below t are exactly
        # the constraints on the first t variables after eliminating the rest.
        for N in range(2,M+1):
            t=sum(d<=N for d in ns)
            free=t-sum(j<t for j in basis)
            assert free==2+sum(norm(p)<=N for p in hidden)
        t=sum(d<=target for d in ns[:n])
        row=dict(cutoff=M,variables=n,rank=len(basis),comparisons=count,
                 hidden=hidden,targetFree=t-sum(j<t for j in basis))
        bounds.append(row)
        if M in (25,50,100,150,193,194,200):
            print(M,n,len(basis),len(hidden),row['targetFree'],count)
        if M==194:
            x=exact_solve(basis,n)
            assert all(x[j]==2-2*Q(1,ns[j]) for j in range(t))
            assert all(not sum(v*x[j] for j,v in r.items()) for _,r in rows(pts[:n]))
            (root/'recovered.json').write_text(json.dumps(
                [dict(k=p,h=str(y),weight=str(1-y/2)) for p,y in zip(pts[:t],x[:t])],indent=1))
    (root/'disks.json').write_text(json.dumps(bounds,separators=(',',':')))

if __name__=='__main__':
    verify()
