"""27P exploratory event alignment. Every 'birth' is at snapshot resolution only."""
from transfer import pairs
from parity import get_edges
from blind import decode
from common import *
offsets=[-32,-8,-2,-1,-.5,0,.5,1,2,8,32]

def study(n,seed,norm,h,name):
    f=np.memmap(work/(name+'.bin'),dtype=[('z','<c16',(n,)),('q','<i4',(n,4))],mode='r')
    # Cohort = first appearance after 96.5 through 160, absent at 96.5.
    # Includes pairs that appeared before 96.5 and have since returned.
    first=np.full(n*n,512,np.int16)
    q=f[193:321]['q']
    t,i,b=np.where(q>np.arange(n)[None,:,None])
    j=q[t,i,b]
    np.minimum.at(first,i*n+j,t+193)
    keys=np.flatnonzero((first>193)&(first<=320))
    assert len(keys)>0
    i,j=keys//n,keys%n
    end=get_edges(f[384]['q'])
    retained=np.array([(u,v) in end for u,v in zip(i,j)])
    S=np.array([decode(f[t-1]['z'],f[t]['z'])[0] if t>0 else np.zeros(n,bool) for t in range(385)])
    out=[]
    for group,mask in [('all',np.ones(len(keys),bool)),('final',retained)]:
        row=dict(n=n,seed=seed,normalized=int(norm),h=h,group=group,total=mask.sum())
        for lag in offsets:
            k=first[keys]+int(lag*2)
            opposite=S[k,i]!=S[k,j]
            row['lag'+str(lag)]=int(opposite[mask].sum())
        out.append(row)
    return out

if __name__=='__main__':
    rows=[r for args in pairs() for r in study(*args)]
    save('timing.csv',rows)
    for h in (.0025,.00125):
        for norm in (0,1):
            for group in ('all','final'):
                a=[r for r in rows if r['normalized']==norm and r['h']==h and r['group']==group]
                total=sum(x['total'] for x in a)
                print(h,norm,group,total,[round(sum(x['lag'+str(t)] for x in a)/total,4) for t in offsets])
