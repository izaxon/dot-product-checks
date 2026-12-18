"""Cross-check stored observations using local visit and graph-size indices."""
import csv
from collections import Counter
from pathlib import Path
root = Path(__file__).resolve().parent

def read(name):
    with (root/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))

def decode(word):
    out=[]
    for part in word.split('/') if word else []:
        a,*b=map(int,part.split('-'))
        out.extend(range(a,b[0]+1) if b else [a])
    assert out==sorted(set(out))
    return out

def powers(limit,first):
    out=[]
    while first<=limit:
        out.append(first)
        first*=2
    return out

runs=read('runs')
assert Counter(r['mode'] for r in runs)=={'sync':1,'free':132,'pair':132,'pass':132}
probe=read('probe')
assert len(probe)==528
data={(r['mode'],r['name'],r['seed']):r for r in probe}
assert len(data)==528
for r in runs:
    assert r['locked']=='0' and r['S']=='4096'
    a,b=int(r['A']),int(r['B'])
    assert a+b==4096+int(r['shared'])
    assert (min(a,b)>=128)==bool(int(r['eligible']))
    turns=[decode(r['turn'+z]) for z in 'AB']
    marks=decode(r['marks'])
    assert bool(int(r['common']))==(marks==powers(4096,4) and all(len(w)==len(marks) for w in turns))
    assert bool(int(r['local']))==(min(a,b)>=128 and turns==[powers(a,2),powers(b,2)])
    for i,z in enumerate('AB'):
        diff=set(turns[i])^set(powers(int(r[z]),2))
        assert str(min(diff,default=''))==r['bad'+z]
    if r['mode']!='sync':
        q=data[r['mode'],r['name'],r['seed']]
        for field in ('A','B','marks','events'):
            assert q[field]==r[field]
for r in probe:
    if r['mode']=='local':
        assert decode(r['marks'])==powers(4096,4)
        assert int(r['A'])+int(r['B'])==4096
    if r['mode'] in ('local','pass'):
        assert r['falseYes']==r['falseNo']=='0'
out=[]
for mode in ('sync','free','pair','pass'):
    for name in ('all','fixed','fair','biased','burst'):
        rows=[r for r in runs if r['mode']==mode and
              (name=='all' or name==('fixed' if r['seed']=='0' else r['name']))]
        if not rows:continue
        row=dict(mode=mode,name=name,n=len(rows))
        for key in ('common','eligible','local','locked'):
            row[key]=sum(int(r[key]) for r in rows)
        row['anyShared']=sum(int(r['shared'])>0 for r in rows)
        row['maxLead']=max(int(r['maxLead']) for r in rows)
        out.append(row)
        if name=='all':print(row)
with (root/'summary.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=out[0],lineterminator='\n')
    w.writeheader()
    w.writerows(out)
