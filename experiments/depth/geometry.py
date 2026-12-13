"""Independently expand shortest terms plus one insertion of viscosity over Q(H)."""
from sympy.polys.fields import field
from sympy import QQ,Poly,Rational
from pathlib import Path
import json

def geometry(m):
    K,H=field('H',QQ)
    # Terms keyed by counts of a, -b, c. Value and first viscosity correction.
    # An ordered convolution with -det(p,q)/|p|^2, unlike leading.py.
    T={}
    for d in range(1,3*m+4):
        for j in range(3):
            for k in range(3):
                i=d-j-k
                if i<0 or i>3*m or j+k>3:continue
                x,y=i-m*(j+k),H*(k-j)
                r=x*x+y*y
                if not r:continue
                f,g=K.zero,K.zero
                for (u,v,w),(a,b,rho,l,h) in T.items():
                    other=T.get((i-u,j-v,k-w))
                    if other is None:continue
                    c,e,_,t,s=other
                    B=(b*c-a*e)/rho
                    f+=B*l*t
                    g+=B*(l*s+h*t)
                f=K.one if d==1 else f/(d-1)
                g=(g-r*f)/d
                if f or g:T[i,j,k]=(x,y,r,f,g)
    def pair(j,k):return T[m*(j+k),j,k][-2:]
    def mul(p,q):return p[0]*q[0],p[0]*q[1]+p[1]*q[0]
    f=pair(0,1)
    D,D1=[4*r/(H*H) for r in mul(f,f)]
    U=mul(f,pair(2,1))
    V=mul(pair(1,2),pair(1,0))
    W=mul(pair(0,2),pair(2,0))
    p,q=[(u+v+w/4)/(H*H) for u,v,w in zip(U,V,W)]
    C=-4*p/D
    J=-4*q/D-C*D1/D
    return C.as_expr(),J.as_expr()

def main():
    from leading import leading
    out=[]
    for m in [1,2]:
        C,J=geometry(m)
        h=next(iter(C.free_symbols))
        for a in [1,2,3,4,5]:assert C.subs(h,a)==leading(m,a)['coef']
        def numerator(expr):
            p=Poly(expr.as_numer_denom()[0],h)
            while p.eval(0)==0:p=p.exquo(Poly(h,h))
            return p
        p=numerator(C)
        q=numerator(J)
        assert p.gcd(q).degree()==0 and p.gcd(p.diff()).degree()==0
        zeros=[]
        for (u,v),mult in p.intervals(eps=Rational(1,10**14)):
            if u>0:
                assert mult==1 and p.eval(u)*p.eval(v)<0
                assert q.count_roots(u,v)==0
                zeros.append(dict(bracket=[str(u),str(v)],H=float((u+v)/2),
                                  nextPerNu=float(J.subs(h,(u+v)/2))))
        assert len(zeros)==m
        print(m,zeros,flush=True)
        out.append(dict(m=m,C=str(C),J=str(J),positiveZeros=zeros))
    Path(__file__).with_name('geometry.json').write_text(json.dumps(out,indent=2),encoding='utf8')
if __name__=='__main__':main()
