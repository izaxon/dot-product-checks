"""Check recorded intervals, graph-level denominators and path counts."""
import csv
from pathlib import Path
root = Path(__file__).resolve().parent

def read(name):
    with (root / (name+'.csv')).open() as f:
        return list(csv.DictReader(f))

def count(rows, key):
    return sum(int(x[key]) for x in rows)

def check(v):
    if v['reason']!='hit':
        return
    a = [int(x) for x in v['marks'].split('/')]
    assert len(a)==7 and a[0]==0 and a[1]>0 and a==[a[1]*(2**i-1) for i in range(7)]
    if 'ticks' in v:
        t=[int(x) for x in v['ticks'].split('/')]
        cost=4 if v.get('kind','bit' if 'bits' in v else 'swap')=='bit' else 2
        assert t==[s+cost*i for i,s in enumerate(a)]
        assert int(v['steps'])==a[-1]+7*cost and int(v['tickOK'])==0
        assert min(int(v['A']),int(v['B']))>0
        assert int(v['A'])+int(v['B'])==a[-1]==int(v['S'])

contacts,runs,starts,directed,fresh,details,extra=map(read,
    ('contacts','runs','starts','directed','fresh','fresh_cases','extra'))
for v in runs+starts+directed+details+extra:
    check(v)
assert len(contacts)==189*7 and len(runs)==27*16*6 and len(starts)==27*6
for v in contacts:
    assert abs(sum(float(v[k]) for k in ('hit','early','idle','other'))-1)<1e-10
    assert (int(v['paths'])==int(v['good']))==bool(int(v['sure']))
    if v['kind']=='swap':
        assert float(v['hit'])==float(v['identical'])==(.5 if v['mutual']=='0' else 1)
    if v['kind']=='stop':
        assert float(v['idle'])==1
summary=[]
for kind in ['bit','tip','swap']:
    for m in ['0','1']:
        def select(data):
            return [r for r in data if r['kind']==kind and r['mutual']==m]
        a,b,c=map(select,(contacts,runs,starts))
        assert (len(a),len(b),len(c))==(189,432,27)
        summary.append(dict(kind=kind,mutual=m,possible=count(a,'possible'),sure=count(a,'sure'),
             probability=sum(float(v['hit']) for v in a)/len(a),series=sum(v['reason']=='hit' for v in b),
             same=count(c,'same'),fromSeed=sum(v['reason']=='hit' for v in c)))
        print(summary[-1])
with (root/'summary.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=summary[0].keys(),lineterminator='\n')
    w.writeheader()
    w.writerows(summary)
assert len(directed)==27 and all(len(v['bits'].split('/'))==28 for v in directed)
print('directed',count(directed,'alternatives'),count(directed,'S'))
def key(v):
    return v['mode'],v['seed'],v['j']
assert len(details)==count(fresh,'eligible')
assert len(set(map(key,details)))==len(details)
assert {key(v) for v in extra}=={key(v) for v in details if v['reason']=='limit'}
assert all(v['reason']=='hit' for v in extra)
for mode in ['link','bridge']:
    rows=[r for r in fresh if r['mode']==mode]
    subset=[r for r in details if r['mode']==mode]
    hits=[r for r in subset if r['reason']=='hit']
    assert len(hits)==count(rows,'hits')
    assert len({v['seed'] for v in hits})==count(rows,'graphs')
    assert all(int(v['closures'])==1 for v in subset)
    print(mode, {k:count(rows,k) for k in ['runs','any','eligible','hits','graphs','priorSwap']})
