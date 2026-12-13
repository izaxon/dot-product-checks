"""A posteriori certificate from reconstructed graph. No floating point input."""
from blind import ROOT,json
import sympy as sp

def main():
    edges=json.loads((ROOT/'answer.json').read_text())['edges']
    n=max(max(e) for e in edges)+1
    L=sp.zeros(n)
    for a,b in edges:
        L[a,a]+=1
        L[b,b]+=1
        L[a,b]-=1
        L[b,a]-=1
    x=sp.Symbol('x')
    f=sp.Poly(L.charpoly(x).as_expr()/x,x,domain=sp.ZZ)
    assert f.degree()==28 and f.eval(0)!=0
    report={'polynomial':list(map(int,f.all_coeffs()))}
    for p,degs in [(23,[28]),(37,[1,27])]:
        g=sp.Poly(f,x,modulus=p)
        unit,lst=g.factor_list()
        assert unit==1 and all(e==1 and h.is_irreducible for h,e in lst)
        assert sorted(h.degree() for h,e in lst)==degs
        assert sp.prod(h for h,e in lst)==g
        print(p,degs)
        report[str(p)]=[list(map(int,h.all_coeffs())) for h,e in lst]
    (ROOT/'certificate.json').write_text(json.dumps(report,indent=1))

if __name__=='__main__':main()
