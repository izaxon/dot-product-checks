"""Rational, time-independent certificate. No numerical trajectory is used.
The binary64 input angles are interpreted as exact rational numbers in radians."""
from fractions import Fraction as R
from pathlib import Path
import numpy as np
import csv,json,math
HERE=Path(__file__).parent
a=R(1,8);level=R(1,256);gap=R(29,40)

def positive(g,t):
    # 40 L - t I + 2 J. Leading principal minors via fraction-free elimination.
    A=[[2-t*int(i==j) for j in range(32)] for i in range(32)]
    for i,j in g["edges"]:
        A[i][i]+=40;A[j][j]+=40;A[i][j]-=40;A[j][i]-=40
    prev=1
    for i in range(32):
        p=A[i][i]
        if p<=0:return False
        for j in range(i+1,32):
            for k in range(i+1,32):
                u=A[j][k]*p-A[j][i]*A[i][k]
                assert u%prev==0
                A[j][k]=u//prev
        prev=p
    return True

def exp_bounds(x):
    assert 0<=x<2
    term=total=R(1)
    for k in range(1,19):
        term=term*x/k
        total+=term
    return total,total+term*x/19/(1-x/20)

def enclose(r):
    # y=tanh(24*r*r*(1-y*y)). Floating point only suggests brackets.
    h=24*r*r
    if not h:return R(0),R(0)
    b,c=0.,1.
    for _ in range(45):
        y=(b+c)/2
        if math.tanh(float(h)*(1-y*y))>y:b=y
        else:c=y
    lo=R(int(1000000*b)-1,1000000);hi=lo+R(3,1000000)
    assert 0<=lo<=hi<1
    assert (1+lo)<=(1-lo)*exp_bounds(2*h*(1-lo*lo))[0]
    assert (1+hi)>=(1-hi)*exp_bounds(2*h*(1-hi*hi))[1]
    return lo,hi

def curvature(N=256):
    # Bound G''(r)/2 on each interval, and then use the running maximum
    # for the entire segment from a to any admissible radius.
    radii=[R(i,16*N) for i in range(3*N+1)]
    bounds=[enclose(r) for r in radii]
    y0=bounds[2*N][0]
    total=R(0);peak=R(0)
    for i in range(1,3*N+1):
        lo,hi=bounds[i-1][0],bounds[i][1]
        qhi=24*radii[i]**2*(1-lo**2)
        qlo=24*radii[i-1]**2*(1-hi**2)
        K=2*(hi-y0)+4*qhi*(1-lo**2)/(1+2*qlo*lo)
        peak=max(peak,K)
        if i>2*N:
            j=i-2*N
            total+=R(2*(N-j)+1,N*N)*peak
    return total

def main():
    K=curvature()
    assert K<R(122,100)
    assert R(249,250)**2<1-2*level
    factor=R(500,499)
    limit=(2*gap*(1-6*level)-R(122,100)*factor)*level
    assert limit>R(7,10000)
    print("upper K",float(K),"energy margin threshold",float(limit))
    rows=[]
    for g in json.loads((HERE/"graphs.json").read_text()):
        theta=list(map(R,.01*np.random.default_rng(g["seed"]).normal(size=32)))
        Dupper=a*a*sum(t*t for t in theta)
        excess=2*a*a*sum((theta[i]-theta[j])**2 for i,j in g["edges"])
        t=next((x for x in [40,29] if positive(g,x)),0)
        barrier=(2*R(t,40)*(1-6*level)-R(122,100)*factor)*level
        rows.append(dict(seed=g["seed"],degree=g["degree"],gapLower=t/40,barrier=float(barrier),
          initialDbound=float(Dupper),initialExcessBound=float(excess),
          certified=int(Dupper<level and excess<barrier)))
    with (HERE/"certificate.csv").open("w",newline="") as f:
        out=csv.DictWriter(f,fieldnames=rows[0],lineterminator="\n")
        out.writeheader();out.writerows(rows)
    print("certified",sum(r["certified"] for r in rows))
if __name__=="__main__":main()
