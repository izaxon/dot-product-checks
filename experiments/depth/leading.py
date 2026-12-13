"""Extract only the shortest contributions to exp(2i phi) in axis energy.
Use exact fractions or a prime field. No floating point decisions."""
from fractions import Fraction as Q


def leading(m,H=2,prime=None,symbolic=False):
    if m<1 or (not symbolic and H<=0):raise ValueError()
    if symbolic:
        import sympy as sp
        H=sp.sympify(H)
    P=prime
    def inv(n):
        if symbolic:return sp.S.One/n
        if not P:return Q(1,n)
        return pow(n,-1,P)
    def red(v):return sp.cancel(v) if symbolic else (v%P if P else v)
    # Leaves a, -b and c. (i,j,k) encodes their multiplicities.
    T={}
    def put(s,v):
        if not v:return
        i,j,k=s
        x,y=i-m*(j+k),H*(k-j)
        if x==0 and y==0:
            if red(v)!=0:raise ArithmeticError('Zero mode')
            return
        T[s]=(x,y,inv(x*x+y*y),v)
    for leaf in [(1,0,0),(0,1,0),(0,0,1)]:put(leaf,1)
    # Need one orientation only for each reflected pair, but keep both
    # for the independent energy products. No state with j+k=4 is required.
    for d in range(1,4):
        for j in range(max(0,d-2),min(2,d)+1):
            k=d-j
            for i in range(3*m+1):
                n=i+d-1
                if not n:continue
                acc=0
                # All splittings except the pure a branch with >1 copy, which vanishes.
                for s in range(d):
                    for y in range(max(0,s-k),min(s,j)+1):
                        z=s-y
                        for x in (range(i+1) if s else (1,)):
                            left=(x,y,z);right=(i-x,j-y,k-z)
                            if s and left>=right:continue
                            if left not in T or right not in T:continue
                            u,v,p,r=T[left];w,h,q,t=T[right]
                            acc+=(u*h-v*w)*(q-p)*r*t
                if acc:put((i,j,k),red(acc*inv(n)))
    def a(j,k):return T.get((m*(j+k),j,k),(0,0,0,0))[-1]
    # Positive y is the first leg. The negative-y leg gives its conjugate.
    f=a(0,1)
    one=red((f*a(2,1)+a(1,2)*a(1,0))*inv(H*H))
    two=red(a(0,2)*a(2,0)*inv(4*H*H))
    assert red(a(1,0)-(-1)**m*f)==0
    assert red(a(2,0)+a(0,2))==0
    assert red(a(2,1)-(-1)**m*a(1,2))==0
    den=red(4*f*f*inv(H*H))
    coeff=red(-4*(one+two)*inv(den))
    return dict(chain=f,first=one,second=two,den=den,coef=coeff)

if __name__=='__main__':
    for m in range(1,11):
        r=leading(m)
        print(m,*[float(q) for q in r.values()],flush=True)


