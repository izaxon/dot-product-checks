"""Audit the new two-event definition independently from stored turns."""
import csv
from collections import Counter
from pathlib import Path
root=Path(__file__).resolve().parent

def read(name):
    with (root/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))

data=read('runs')
expected=[v for k in range(2,12) for v in (2**k-1,2**k)]
assert len(data)==264 and len(set((r['ack'],r['name'],r['seed']) for r in data))==264
for r,q in zip(data,read('audit'),strict=True):
    assert all(r[k]==q[k] for k in ['ack','name','seed'])
    assert r['D']==q['deliveries'] and q['renamed']=='1' and q['compact']==r['ack']
    S=int(r['S'])
    turns=list(map(int,r['turns'].split('/')))
    assert int(r['A'])+int(r['B'])==S
    assert turns==[v for v in expected if v<=S-(r['fail']!='pass')]
    assert r['badMotif']=='0' and int(r['pairs'])==len(turns)//2
    if r['fail']=='pass':
        assert S==2048 and turns==expected
        assert int(r['diffA'])+int(r['diffB'])==20
    else:
        assert r['fail']=='missingTurn' and S in expected
out=[]
for ack in ('0','1'):
    for name in ['all','oldest','newest','preferA','preferB','random','old90','new90']:
        group=[r for r in data if r['ack']==ack and name in ('all',r['name'])]
        passed=[r for r in group if r['fail']=='pass']
        row=dict(ack=ack,name=name,n=len(group),passed=len(passed),messages=sum(int(r['D']) for r in group),
                 maxBetween=max(int(r['maxBetween']) for r in group),maxQueue=max(int(r['maxQueue']) for r in group))
        out.append(row)
        if name=='all':print(row)
    freq=Counter()
    for r in read('prefix'):
        if r['ack']==ack:freq[r['outcome']]+=int(r['n'])
    print("first four",ack,freq)
with (root/'summary.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=out[0],lineterminator='\n')
    w.writeheader()
    w.writerows(out)
