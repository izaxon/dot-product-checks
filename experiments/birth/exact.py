"""Taylor series in t and Laurent polynomials in z=exp(i phi), exact fractions.
Translate x by pi/2. This removes fixed imaginary prefactors from the seeds.
No frequency cutoff. Projection to x=0 needs orders 1 through 5 for E through 6.
"""
from fractions import Fraction as Q
from collections import defaultdict

def series(nu=Q(3,100),A=Q(4,5),B=Q(7,20)):
    start={(1,0,0):A,(1,2,0):B,(-1,2,1):B}
    start.update({(-x,-y,-h):v for (x,y,h),v in start.items()})
    a=[start]
    for n in range(5):
        row=defaultdict(Q)
        for (x,y,h),v in a[n].items(): row[x,y,h]-=nu*(x*x+y*y)*v
        for j in range(n+1):
            for (x,y,h),v in a[j].items():
                for (u,w,l),b in a[n-j].items():
                    cross=x*w-y*u
                    if cross: row[x+u,y+w,h+l]-=Q(cross,x*x+y*y)*v*b
        a.append({k:v/(n+1) for k,v in row.items() if v})
    out=[]
    for n in range(2,7):
        row=defaultdict(Q)
        for j in range(1,n):
            for (x,y,h),v in a[j].items():
                if x or y<=0:continue
                for (u,w,l),b in a[n-j].items():
                    if u==0 and w==y:row[h-l]+=v*b/(y*y)
        out.append({h:v for h,v in row.items() if v})
    return out

def verify(nu=Q(3,100),A=Q(4,5),B=Q(7,20)):
    seriesE=series(nu,A,B)
    for n,p in enumerate(seriesE,2):
        assert sum(p.values())==0 and all(p[-h]==p[h] for h in p)
        assert not p or max(map(abs,p))<=(1 if n<6 else 2)
    assert seriesE[0][0]*2==(Q(8,5)*A*B)**2
    # E(t,phi) - s E(t,pi) = 2 p_2 (cos(2 phi)-1) t^6 + O(t^7)
    # s=(1-cos(phi))/2. Divide by the leading coefficient of E(t,pi).
    return -4*seriesE[-1][2]/(2*seriesE[0][0])
if __name__=='__main__':
    for j,d in enumerate(series(),2):print(j,' '.join(str(h)+':'+str(v) for h,v in sorted(d.items())))
    c=verify()
    print('coefficient of sin(phi)^2 t^4:',c,float(c))
    assert c==verify(Q(0))==verify(Q(3,5))
    for a,b in [(Q(1),Q(1)),(Q(2,7),Q(5,3))]:assert verify(Q(1,9),a,b)==-Q(46924,325125)*(a*b)**2
