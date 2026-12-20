"""27P exploratory matched control. Freeze ALL rewiring for one time unit."""
from transfer import pairs
from blind import decode
from common import *

def half_step(x,Q,w):
    # L = 3 I - W B W. The operator norm of W B W is at most 3.
    # The Taylor remainder for exp(i W B W / 2) is <= 1.5**23 / 23!.
    i=np.arange(len(Q))[:,None,None]
    term=x.copy();total=x.copy()
    for k in range(1,23):
        temp=term*w
        term=(.5j/k)*w*np.where(Q>=0,temp[i,Q],0.).sum(axis=2)
        total+=term
    result=total*np.exp(-1.5j)
    assert np.max(abs(np.linalg.norm(result,axis=1)-np.linalg.norm(x,axis=1)))<1e-12
    return result

def analyze(n,seed,norm,h,name):
    f=np.memmap(work/(name+'.bin'),dtype=[('z','<c16',(n,)),('q','<i4',(n,4))],mode='r')
    # Earliest post-readout observation of each pair, excluding pairs at readout.
    first=np.full(n*n,512,np.int16)
    q=f[193:321]['q']
    row,u,b=np.where(q>np.arange(n)[None,:,None])
    v=q[row,u,b]
    np.minimum.at(first,u*n+v,row+193)
    keys=np.flatnonzero((first>193)&(first<=320))
    i,j=keys//n,keys%n
    times=np.unique(first[keys])
    before=f[times-1]
    Q=before['q'];w=np.sqrt(3/(Q>=0).sum(axis=2))
    z=before['z'];f1=half_step(z,Q,w);f2=half_step(f1,Q,w)
    if n==256 and seed==280001:
        g=nx.from_edgelist([(int(i),int(j)) for i,row in enumerate(Q[0]) for j in row if j>=0])
        L=3*np.eye(n)-w[0,:,None]*nx.to_numpy_array(g,nodelist=list(range(n)))*w[0]
        e,V=np.linalg.eigh(L)
        assert np.linalg.norm(f2[0]-V@(np.exp(-1j*e)*(V.T@z[0])))<1e-12
    def mark(x,y):
        signs=np.array([decode(a,b)[0] for a,b in zip(x,y)])
        t=np.searchsorted(times,first[keys])
        return signs[t,i]!=signs[t,j]
    end=f[times]['z'];later=f[times+1]['z']
    now,after=mark(z,end),mark(end,later)
    base,control=mark(z,f1),mark(f1,f2)
    return dict(n=n,seed=seed,h=h,total=len(keys),atRead=now.sum(),fixedRead=base.sum(),
                following=after.sum(),fixedFollowing=control.sum(),gained=(after&~control).sum(),
                lost=(control&~after).sum(),intervals=len(times))

if __name__=='__main__':
    rows=[analyze(*v) for v in pairs() if v[2]]
    save('freeze.csv',rows)
    for h in (.0025,.00125):
        for n in (256,1024,2048,0):
            a=[r for r in rows if r['h']==h and (not n or r['n']==n)]
            print(h,n,len(a),sum(r['following']>r['fixedFollowing'] for r in a),
                  *[int(sum(r[k] for r in a)) for k in ['total','atRead','fixedRead','following','fixedFollowing','gained','lost']])
