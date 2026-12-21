"""Check one actual bipartite graph and the sharp switch example with Python alone."""
import csv
import json
from pathlib import Path
from math import sqrt, atan2, cos, sin, pi
from cmath import exp

ROOT = Path(__file__).resolve().parent

def witness():
    data = json.loads((ROOT/'sector_witness.json').read_text())
    z = [complex(*v) for v in data['z']]
    graph = [set() for _ in z]
    assert len(z) == data['n'] == 256
    for i,j in data['edges']:
        assert 0 <= i < j < len(z) and j not in graph[i]
        graph[i].add(j)
        graph[j].add(i)
    assert sorted(map(len, graph)) == [2]*128 + [4]*128
    side = {0: 1}
    queue = [0]
    while queue:
        v = queue.pop()
        for u in graph[v]:
            if u not in side:
                side[u] = -side[v]
                queue.append(u)
            assert side[u] == -side[v]
    assert len(side)==len(z)
    m = sum(abs(a)**2 for a in z)
    y = [a*sqrt(3/len(graph[i])) for i,a in enumerate(z)]
    h = sum(abs(y[i]-y[j])**2 for i,j in data['edges'])
    # Independent angular minimization by sampling the actual discarded components.
    def loss(theta):
        c,s = cos(theta),sin(theta)
        return sum((c*a.imag-s*a.real if side[i]>0 else c*a.real+s*a.imag)**2
                   for i,a in enumerate(z))/m
    step=pi/2048
    best=min(range(2048),key=lambda j:loss(j*step))
    lo,hi=(best-1)*step,(best+1)*step
    for _ in range(60):
        p,q=(2*lo+hi)/3,(lo+2*hi)/3
        if loss(p)<loss(q):hi=q
        else:lo=p
    error=loss((lo+hi)/2)
    with (ROOT/'sector.csv').open() as f:
        rows=[r for r in csv.DictReader(f) if r['series']==data['series'] and
              all(float(r[k])==data[k] for k in ('n','seed','t'))]
    assert len(rows)==1
    r=rows[0]
    assert r['bip']=='1' and float(r['score'])==1
    assert abs(float(r['exact'])-error)<1e-12
    assert abs(float(r['offset'])-(h-3*m))<1e-12
    print(len(graph),'nodes,',len(data['edges']),'crossing links, loss',error,'H-3M',h-3*m)

def advance(x,edges,t):
    # Independent series for exp(i t A) applied to a column.
    total=x.copy()
    for k in range(1,21):
        v=[0j]*4
        for i,j in edges:
            v[i]+=x[j]
            v[j]+=x[i]
        x=[a*1j*t/k for a in v]
        total=[a+b for a,b in zip(total,x)]
    return total

def switch():
    old=[(0,1),(1,2),(2,3)]
    new=[(0,2),(1,2),(1,3)]
    delta=atan2(sqrt(15),1)
    theta=[pi/2,-delta/2,delta/2,pi/2]
    C2=sum((2 if (i,j)==(1,2) else 1)**2*cos(theta[i]-theta[j])**2
           for i,j in set(old+new))
    assert abs(2*C2-3.5)<1e-14
    for t in (1e-2,1e-3,1e-4,1e-5):
        cols=[]
        for j in range(4):
            x=[0j]*4
            x[j]=exp(1j*theta[j])
            cols.append(advance(advance(x,old,t),new,t))
        rows=list(zip(*cols))
        # Sum of 2x2 principal minors = product of the two eigenvalues.
        cost=0.
        for r in rows:
            assert abs(sum(abs(a)**2 for a in r)-1)<1e-12
            det=sum((r[j]*r[k].conjugate()).imag**2 for j in range(4) for k in range(j))
            cost+=2*det/(1+sqrt(1-4*det))
        S=4. # Sum of two upper bounds on the operator norms.
        lower=max(0.,sqrt(3.5)*t-sqrt(10)*(1+t*S)*(t*S)**2/2)**2
        assert cost>=lower
        print('duration per graph',t,'sum of row losses / t^2',cost/t**2)
    assert abs(cost/t**2-3.5)<1e-3

if __name__=='__main__':
    witness()
    switch()
