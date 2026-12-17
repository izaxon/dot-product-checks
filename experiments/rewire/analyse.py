"""Aggregate recorded metrics with no external packages."""
import csv
from math import log2
from statistics import median
from pathlib import Path
root=Path(__file__).resolve().parent


def read(name):
    with open(root/(name+'.csv'),encoding='utf-8') as f:
        return list(csv.DictReader(f))


def write(name,rows):
    with open(root/(name+'.csv'),'w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def summarize():
    rows=read('scale')
    assert len(rows)==3*4*16*4*2
    distance={}
    stats=[]
    for f in ('ladder','brick','matching'):
        for n in (64,128,256,512):
            group=[r for r in rows if r['family']==f and int(r['n'])==n]
            for t in (0,n//2,n,2*n):
                at=[r for r in group if int(r['t'])==t]
                live=[r for r in at if r['arm']=='live']
                fixed=[r for r in at if r['arm']=='fixed']
                assert len(live)==len(fixed)==16
                assert [l['seed'] for l in live]==[str(i) for i in range(250400,250416)]
                assert all(l['seed']==c['seed'] and c['retained']=='1' for l,c in zip(live,fixed))
                record=dict(family=f,n=n,t=t,base=median(float(r['mean']) for r in fixed))
                for k in ('mean','diameter','b4','b8','squares','retained','pass16','changes'):
                    record[k]=median(float(r[k]) for r in live)
                record['minD']=min(float(r['mean']) for r in live)
                record['maxD']=max(float(r['mean']) for r in live)
                record['different']=sum(float(r['retained'])<1 for r in live)
                record['ever']=sum(int(r['changes'])>0 for r in live)
                record['peak']=max(int(r['peak']) for r in live)
                if t==2*n:
                    distance[f,n]=record['mean']
                stats.append(record)
    write('summary',stats)
    factors=[]
    for n in [256,512]:
        vals=[d for (f,k),d in distance.items() if k==n]
        factors.append(max(vals)/min(vals))
    slopes=[log2(distance[f,512]/distance[f,256]) for f in ('ladder','brick','matching')]
    print('ratios',factors,'slopes',slopes,'spread',max(slopes)-min(slopes),
          'passed',max(factors)<=1.10 and max(slopes)-min(slopes)<=.10)


def inspect():
    a,b=read('arms'),read('ladder')
    assert len(a)==144 and len(b)==sum(2*n+1 for n in [15,16,31,32,63,64])
    for r in a:
        switched=r['fixed']=='0' and r['delta']=='0'
        assert int(r['changes'])==int(switched)
        assert int(r['nonisomorphic'])==int(switched and r['equal']=='0')
    for r in b:
        n,t=int(r['L']),int(r['t'])
        assert all(r[k]=='1' for k in ('noBackAction','writersMatch','soloStatic'))
        assert r['fixedSide']==r['aloneSide']=='0'
        assert int(r['changes'])==t and int(r['bipartite'])==1-(n+t)%2
        assert int(r['sameGraph'])==int(t==0 or t==2*n)
        if t==8:
            assert r['probeSide']=='1'
        if t==2*n:
            assert int(r['probeSide'])==n%2
    print('H and ladder checks passed')


def window_check():
    data=read('window')
    final={(r['family'],r['n'],r['seed']):r for r in read('scale')
           if r['arm']=='live' and int(r['t'])==2*int(r['n'])}
    assert len(data)==3*2*16*16
    for n in (256,512):
        for f in ('ladder','brick','matching'):
            rows=[r for r in data if r['family']==f and int(r['n'])==n]
            assert {(int(r['seed']),int(r['t'])) for r in rows}=={
                (i,t) for i in range(250400,250416) for t in range(2*n-15,2*n+1)}
            for r in rows:
                if int(r['t'])==2*n:
                    ref=final[f,str(n),r['seed']]
                    assert all(r[k]==ref[k] for k in ('mean','retained'))
            for parity in (0,1):
                group=[r for r in rows if int(r['t'])%2==parity]
                print(f,n,'parity',parity,median(float(r['mean']) for r in group),
                      'changed',sum(float(r['retained'])<1 for r in group),'of',len(group))


if __name__=='__main__':
    summarize()
    inspect()
    window_check()
