"""Exact instantaneous tests on real trigonometric polynomials, no projection."""
from fractions import Fraction as Q
from collections import defaultdict
from itertools import product,combinations
import json
from inverse import add,neg,norm,det,root

four=[(1,0),(0,1),(1,2),(-2,-3)]

def kernel(p,q,model):
    d=det(p,q);u=norm(p);v=norm(q)
    b=d*(Q(1,v)-Q(1,u))
    if model=='euler':return b
    if model=='mod3':return b*(1+(d%3==0))
    if model=='shape':return b*(1+Q(12*d*d,(u+v+norm(add(p,q)))**2))
    raise ValueError(model)

def moments(seeds,model):
    w={p:v for k,v in seeds.items() for p in (k,neg(k))}
    dw=defaultdict(Q);w2=defaultdict(Q)
    for (p,a),(q,b) in product(w.items(),repeat=2):
        t=add(p,q)
        dw[t]+=kernel(p,q,model)*a*b/2
        w2[t]+=a*b
    e=sum(w[p]*dw[neg(p)]/norm(p) for p in w)
    z=sum(w[p]*dw[neg(p)] for p in w)
    c=3*sum(dw[neg(p)]*a for p,a in w2.items())
    assert e==z==0
    return c

def check():
    out=[]
    tests=[('pair',{(2,-2):1,(0,2):1}),
           ('three',{p:1 for p in four[:3]}),('four',{p:1 for p in four})]
    for name,s in tests:
        r={m:str(moments(s,m)) for m in ['euler','shape','mod3']}
        print(name,r)
        out.append(dict(test=name,derivatives=r))
    assert out[0]['derivatives']['shape']=='27/8'
    assert out[-1]['derivatives']['mod3']=='432/13'
    # Test multilinear identities in a small box, including repeated labels.
    box=list(product(range(-2,3),repeat=2));box.remove((0,0))
    from itertools import combinations_with_replacement
    count=0
    for p,q,r in combinations_with_replacement(box,3):
        t=neg(add(p,add(q,r)))
        if t<r or t==(0,0):continue
        quartet=[p,q,r,t]
        assert sum(kernel(x,y,'euler') for x,y in combinations(quartet,2))==0
        if len({max(v,neg(v)) for v in quartet})<=3:
            assert sum(kernel(x,y,'mod3') for x,y in combinations(quartet,2))==0
        count+=1
    print('quartets',count)
    for a in range(-10,11):
        assert moments(dict(zip(four,[1,1,1,Q(a,10)])),'mod3')==Q(432*a,130)
    (root/'probes.json').write_text(json.dumps(out,indent=2))
if __name__=='__main__':check()
