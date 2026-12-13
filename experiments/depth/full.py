"""Cross-check by direct time differentiation retaining all Fourier modes.
Finite-field analogue. No pruning by counts or shortest-path restrictions."""
from collections import defaultdict
from fractions import Fraction as Q
from math import isqrt
from leading import leading
from pathlib import Path
import json

P=998244353
def inv(t):return pow(t,-1,P)
def mod(t):return int(t.numerator)*inv(int(t.denominator))%P
def energy(m,H,Z,nu,P=P):
    def inv(t):return pow(t,-1,P)
    A=4*inv(5)%P; B=7*inv(20)%P
    sign=(-1)**(m+1)
    w={(1,0):A,(-1,0):A,(m,H):B,(-m,-H):B,
       (-m,H):sign*Z*B%P,(m,-H):sign*inv(Z)*B%P}
    terms=[w]
    for n in range(3*m+4):
        cur=defaultdict(int)
        for (x,y),a in terms[-1].items():cur[x,y]-=nu*(x*x+y*y)*a
        for j in range(n+1):
            for (x,y),a in terms[j].items():
                t=inv(x*x+y*y)*a%P
                for (u,v),b in terms[n-j].items():
                    cur[x+u,y+v]+=(y*u-x*v)*t*b
        scale=inv(n+1)
        terms.append({k:v*scale%P for k,v in cur.items() if v%P})
    assert not any(x==0 for q in terms[:m] for x,y in q)
    out=[0]*(4*m+5)
    for i,a in enumerate(terms):
        for (x,y),v in a.items():
            if x!=0 or y<=0:continue
            for j,b in enumerate(terms[:len(out)-i]):
                out[i+j]+=v*b.get((0,-y),0)*inv(y*y)
    return [v%P for v in out]

def test():
    assert not any(P%d==0 for d in range(2,isqrt(P)+1))
    I=pow(3,(P-1)//4,P)
    assert I*I%P==P-1
    geom=json.loads(Path(__file__).with_name('geometry.json').read_text())
    # Evaluate our own locally generated formulas via geometry(), never parse external code.
    from geometry import geometry
    for m in range(1,5):
        h=2
        nu=mod(Q(3,100))
        dark=energy(m,h,1,nu)
        right=energy(m,h,I,nu)
        lit=energy(m,h,-1,nu)
        assert not any(dark)
        A=Q(4,5);B=Q(7,20)
        result=leading(m,h)
        d=lit[2*m]
        assert d==mod(result['den']*A**(2*m)*B*B)!=0
        delta=[(v-u*inv(2))%P for v,u in zip(right,lit)]
        idx=next(i for i,v in enumerate(delta) if v)
        assert idx==4*m+2
        c=delta[idx]*inv(d)%P
        scale=mod(A**(2*m)*B**2)
        assert c==mod(result['coef'])*scale%P
        if m<=2:
            C,J=geometry(m)
            assert str(C)==geom[m-1]['C'] and str(J)==geom[m-1]['J']
            value=J.subs(next(iter(J.free_symbols)),h)
            j=(delta[idx+1]-c*lit[2*m+1])*inv(d)%P
            assert j==mod(Q(int(value.p),int(value.q)))*scale*nu%P
        print('full recurrence verified',m,'first difference in ratio at order',idx-2*m,flush=True)
if __name__=='__main__':test()

