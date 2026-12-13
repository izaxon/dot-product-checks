"""An equal-count resistance-to-roundoff test, with a second preparation time."""
from probes import *

def position(P,h):
    j,r=zip(*[(S.index(i),k) if i in S else (S.index(k),i) for i,k in edges])
    times=np.arange(1,4)
    V=P[:3,j,r]/(times[:,None]*h)**2
    w=np.sqrt(3*V[0]-3*V[1]+V[2])
    if not np.all(abs((1-w)/a)<1):raise ValueError('weight outside model range')
    return np.arctanh((1-w)/a)

def protocol():
    g=4
    z,q,p=[r[-1,0] for r in integrate(init([0]),g,sub=40)]
    delay=np.pi/(2*omega)
    times=[.002,.005,.01]
    reports=[]
    impulses=[]
    for h in times:
        now=acquire(q,p,g,h)
        q1,p1=release(q,p,delay)
        assert np.max(abs(q1-p))<1e-14
        late=acquire(q1,p1,g,h)
        if h==.002:
            np.savez(root/'quarter.npz',sources=S,h=h,delay=delay,now=now[:3],late=late[:3])
        for decimals in [None,11,9,8,7]:
            A,B=(now,late) if decimals is None else (now.round(decimals),late.round(decimals))
            for method in ('direct','quarter'):
                row=dict(h=h,decimals=decimals,method=method)
                try:
                    if method=='direct':
                        Q,P=decode(A,h)
                    else:
                        Q,P=position(A,h),position(B,h)
                    row.update(qError=float(max(abs(Q-q))),pError=float(max(abs(P-p))))
                    impulses.append(p-2*P)
                except (AssertionError,ValueError):
                    row.update(invalid=True)
                reports.append(row)
    # Independent copies, one fixed original complex wave in all echo tests.
    echoes=integrate((np.tile(z.conj(),(len(impulses),1)),np.tile(q,(len(impulses),1)),
                      np.array(impulses)),g,sub=30)
    R=iter(abs(echoes[0][-1,:,0])**2)
    for row in reports:
        if 'invalid' not in row:row['return']=float(next(R))
        print(row,flush=True)
    (root/'quarter.json').write_text(json.dumps(reports,indent=1))

if __name__=='__main__':protocol()
