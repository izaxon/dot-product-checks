"""Independent checks for archived contacts, the paired baseline and step counts."""
import csv
from collections import Counter
from pathlib import Path
root=Path(__file__).resolve().parent
def read(n):
    with (root/(n+'.csv')).open() as f:
        return list(csv.DictReader(f))

def count(a,k):
    return sum(int(x[k]) for x in a)

def key(x):
    return x['seed'],x['j'],x['mode']

def verify(r):
    s=[int(x) for x in r['marks'].split('/') if x]
    t=[int(x) for x in r['ticks'].split('/') if x]
    assert len(s)==int(r['turns']) and t==[p+4*i for i,p in enumerate(s)]
    assert int(r['steps'])==len(r['bits'])+int(r['S'])
    if r['reason']=='hit':
        assert len(s)==7 and s[1]>0 and s==[s[1]*(2**i-1) for i in range(7)]
        assert int(r['S'])==s[-1]==int(r['A'])+int(r['B'])
        assert min(int(r['A']),int(r['B']))>0 and int(r['tickOK'])==0
        assert len(r['bits'])==28
        assert all(r['bits'][i:i+4].count('+')==2 for i in range(0,28,4))
    if 'm' in r:
        expected=28+63*(int(r['m'])-4)
        assert int(r['closures'])==1
        assert bool(int(r['feasible']))==(r['reason']!='idle')
        if r['reason']=='hit': assert expected==int(r['steps'])
        if r['reason']=='limit': assert expected>2048

contacts,runs,fresh,full,extra,audit=[read(n) for n in ('contacts','runs','fresh','fresh_cases','extra','audit')]
assert len(contacts)==189*9 and len(runs)==27*16*6
for v in runs+full+extra:verify(v)
baseline=[x for x in read('../gradient/runs') if x['kind']=='bit' and x['mutual']=='1']
for a,b in zip(baseline,[x for x in runs if x['policy']=='Q'],strict=True):
    assert all(a[k]==b[k] for k in a.keys() & b.keys())
old=[x for x in read('../gradient/contacts') if x['kind']=='bit' and x['mutual']=='1']
for a,b in zip(old,[x for x in contacts if x['policy']=='Q'],strict=True):
    assert abs(float(a['hit'])-float(b['prob']))<1e-10
summary=[]
for p in dict.fromkeys(r['policy'] for r in contacts):
    a=[x for x in contacts if x['policy']==p]
    b=[x for x in runs if x['policy']==p]
    assert len(a)==189 and len(b) in (0,432)
    summary.append(dict(policy=p,possible=count(a,'possible'),sure=count(a,'sure'),
        mean=sum(float(x['prob']) for x in a)/len(a),distinct=sum(int(x['outputs'])>1 for x in a),
        runs=len(b),success=sum(x['reason']=='hit' for x in b) if b else ''))
    print(summary[-1])
with (root/'summary.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=summary[0].keys(),lineterminator='\n')
    w.writeheader()
    w.writerows(summary)
assert count(fresh,'runs')==196608 and len({key(v) for v in full})==len(full)==count(fresh,'pure')
assert {key(v) for v in extra}=={key(v) for v in full if v['reason']=='limit'}
assert all(v['reason']=='hit' for v in extra)
for g in fresh:
    a=[x for x in full if x['mode']==g['mode'] and x['n']==g['n']]
    hits=[x for x in a if x['reason']=='hit']
    assert len(hits)==int(g['hits']) and len(set(x['seed'] for x in hits))==int(g['graphs'])
    assert count(a,'strong')==int(g['strong']) and count(a,'feasible')==int(g['feasible'])
print('first contact',count(fresh,'any'),'pure',len(full),'strong',count(full,'strong'))
print(Counter(x['reason'] for x in full),'extra',len(extra),'audited',count(audit,'bits'),count(audit,'local'),count(audit,'smaller'))
