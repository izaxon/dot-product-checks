"""Exact nonzero witness for the next Euler term at algebraic aspect ratios."""
from full import energy
from geometry import geometry,Poly
from sympy import isprime,sqrt_mod
from pathlib import Path
import json

def verify(m,P,g):
    C,J=geometry(m)
    H=next(iter(C.free_symbols))
    f=Poly(C.as_numer_denom()[0]/H**(2*m+2),H)
    assert f.is_irreducible and isprime(P) and f.eval(g)%P==0
    assert C.as_numer_denom()[1].subs(H,g)%P!=0
    I=int(sqrt_mod(-1,P))
    # Every amplitude through order 3m+4 has at most 3m+5 leaves.
    for x in range(m*(3*m+5)+1):
        for y in range(3*m+6):
            if x or y:assert (x*x+(g*y)**2)%P
    rows=[]
    for nu in [0,1]:
        r=energy(m,g,I,nu,P)
        l=energy(m,g,-1,nu,P)
        assert l[2*m]!=0
        diff=[(2*a-b)%P for a,b in zip(r,l)]
        n=next(j for j,v in enumerate(diff) if v)
        assert n==4*m+4-nu
        value=diff[n]*pow(2*l[2*m],-1,P)%P
        rows.append(dict(nu=nu,order=n-2*m,residue=value))
    return dict(m=m,prime=P,Hmod=g,degree=f.degree(),rows=rows)
if __name__=='__main__':
    data=[verify(1,1000000009,409925364),verify(2,1000033,181807)]
    print(data)
    Path(__file__).with_name('critical.json').write_text(json.dumps(data,indent=2),encoding='utf8')
