"""Independent counts and theoretical references for 25M."""
import math
import csv
from collections import Counter
from pathlib import Path
root=Path(__file__).resolve().parent

def read(name):
    with (root/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))

net=read('networks')
cycles=read('cycles')
pairs=read('pairs')
checks=read('controls')
assert len(net)==384 and len(checks)==192
assert len({(r['arm'],r['seed']) for r in net})==384
assert all(not int(r['unfinished']) for r in net)

def good_prob(m):
    return math.comb(m,2)*(1/8)**2*(7/8)**(m-2)/2

def total(rows,k):
    return sum(int(r[k]) for r in rows)

def count(rows,k):
    return sum(int(r[k])>0 for r in rows)

out=[]
for arm in ('control','memory'):
    for n in ('48','96','192','all'):
        rows=[r for r in net if r['arm']==arm and n in (r['n'],'all')]
        assert len(rows)==(192 if n=='all' else 64)
        group=[c for c in cycles if c['arm']==arm and n in (c['n'],'all')]
        assert len(group)==total(rows,'rings')
        expected=0
        for r in rows:
            rr=[c for c in group if c['seed']==r['seed']]
            assert total(rr,'m')==int(r['active']) and total(rr,'pass')==int(r['hits'])
            expected+=1-math.prod(1-good_prob(int(c['m'])) for c in rr)
        rec=dict(arm=arm,n=n,graphs=len(rows),nodes=total(rows,'n'),ever=count(rows,'births'),
                 births=total(rows,'births'),blocks=total(rows,'blocks'),withBlocks=count(rows,'blocks'),
                 rank=total(rows,'rank'),withRank=count(rows,'rank'),rings=total(rows,'rings'),
                 withRings=count(rows,'rings'),active=total(rows,'active'),starts=total(rows,'starts'),
                 pairs=total(rows,'pairs'),withPairs=count(rows,'pairs'),hits=total(rows,'hits'),
                 withHits=count(rows,'hits'),expectedEmpty=sum(2.0**(-int(r['rank'])) for r in rows),
                 expectedRingsWithOpposingPair=sum(good_prob(int(r['m'])) for r in group),
                 expectedNetworksWithOpposingPair=expected)
        out.append(rec)
        if n=='all':print(rec)
for c in cycles:
    if c['starts']!='2':continue
    q=[r for r in pairs if all(r[k]==c[k] for k in ('arm','seed','index'))]
    assert len(q)==3 and {t['schedule'] for t in q}=={'old','new','random'}
    m,k=int(c['m']),int(c['k'])
    if c['kind']=='opposite':
        assert 2<=k<=m
        for t in q:
            assert list(map(int,t['ends'].split('/')))==[2*k+2*(m+k-2)*(2**j-1) for j in range(6)]
print('starts',Counter(min(3,int(c['starts'])) for c in cycles))
print('schedules',Counter((t['kind'],t['result']) for t in pairs))
print('bare',count(checks,'bareRings'),total(checks,'bareActive'))
print('permuted',total(checks,'any'),total(checks,'replicas'),total(checks,'active')/16,total(checks,'rank')/16)
with (root/'summary.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=out[0],lineterminator='\n')
    w.writeheader()
    w.writerows(out)
