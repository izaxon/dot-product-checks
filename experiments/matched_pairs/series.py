"""Exact Taylor coefficients at a flat, stationary start. No time stepping."""
import sympy as s

def coefficients():
    # Keep separate source strengths to isolate each feedback path.
    F,Q,U=s.symbols('F Q U',real=True)
    n=16
    I=s.I
    def clean(x):return s.expand(x)
    def conv(a,b,k,j,l):
        return clean(sum(a[h][j]*b[k-h][l] for h in range(k+1)))
    def conjugate(a):return [[s.conjugate(x) for x in row] for row in a]
    # Coefficient rows contain powers t^k, with factorials already divided out.
    z=[[s.S([1,3,4,3,1][j-6])/6*s.expand_complex(s.exp(I*s.pi*(j-8)**2/6))
        if 6<=j<=10 else s.S.Zero for j in range(n)]]
    q=[[s.S.Zero]*n,[s.S.Zero]*n]
    u=[[s.S.Zero]*n,[s.S.Zero]*n]
    phase=[[(I*F)**k/s.factorial(k)]*n for k in range(5)]
    w=[];neighbor=[];d=[];flux=[];J=[]
    for k in range(5):
        # q,u = O(t^2). tanh(q)=q+O(t^6), so terms through t^4 are exact.
        w.append([int(k==0)-a/2 for a in u[k]])
        neighbor.append([conv(phase,z,k,j,(j+1)%n) for j in range(n)])
        d.append([clean(z[k][j]-neighbor[k][j]) for j in range(n)])
        flux.append([conv(w,d,k,j,j) for j in range(n)])
        current=0
        for j in range(n):
            for h in range(k+1):
                current+=2*w[h][j]*conv(conjugate(z),neighbor,k-h,j,j)
        J.append(s.factor(s.im(clean(current))/(k+1)))
        if k<4:
            z.append([clean(-I*(flux[k][j]-conv(conjugate(phase),flux,k,j,(j-1)%n)
                                -conv(q,z,k,j,j))/(k+1)) for j in range(n)])
        if k<3:
            # From q'' and u''. Factors sech^2 differ from 1 only at order 4.
            c=(k+2)*(k+1)
            q.append([clean(4*(Q*conv(conjugate(z),z,k,j,j)-q[k][j]
                         -4*(2*q[k][j]-q[k][j-1]-q[k][(j+1)%n]))/c) for j in range(n)])
            u.append([clean((U*conv(conjugate(d),d,k,j,j)-4*u[k][j])/c) for j in range(n)])
    return F,Q,U,J

if __name__=='__main__':
    F,Q,U,X=coefficients()
    print(X)
    print('difference / F at order 5',s.simplify(2*X[4]/F).subs({Q:12,U:12}))
