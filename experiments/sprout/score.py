"""Cross-check the measured counts and intervals independently of JS."""
from collections import Counter
import csv
from pathlib import Path

root = Path(__file__).resolve().parent

def read(name):
    with (root / (name+'.csv')).open() as f:
        return list(csv.DictReader(f))

def series(s):
    return [int(x) for x in s.split('/')]

def double(s):
    v = series(s)
    gaps = [b-a for a,b in zip(v,v[1:])]
    return len(gaps)==6 and gaps[0]>0 and gaps==[gaps[0]*2**i for i in range(6)]

def check(v):
    assert int(v['steps'])==sum(int(v[k]) for k in ('S','turn','add','cut'))
    if int(v['hit']):
        assert min(int(v[k]) for k in ('A','B'))>0
        assert int(v['A'])+int(v['B'])==series(v['local'])[-1]
        assert double(v['local'])
        for key in ('global','ticks'):
            assert int(v[key+'OK'])==double(v[key])

main=read('full')
for file in ['full','uncut','old','repeats','hits']:
    data=read(file)
    for v in data:
        check(v)
    if file in ('full','uncut','old'):
        assert len(data)==10240 and [v['seed'] for v in data]==[v['seed'] for v in main]
    print(file,len(data),{k:sum(int(v[k])>0 for v in data)
          for k in ['fork','cut','pulse','S','turn','hit','globalOK','ticksOK','idle']},
          'limit',sum(v['steps']=='2048' for v in data))

orders=read('orders')
counts=Counter(v['seed'] for v in read('hits'))
assert all(counts[v['seed']]==int(v['total']) for v in orders)
assert len(set(v['seed'] for v in orders))==12295
for m in ('6','8','12','all','selected'):
    group=[v for v in orders if (v['set']=='selected' if m=='selected'
           else v['set']=='new' and m in ('all',v['m']))]
    print(m,len(group),sum(int(v['n']) for v in group),sum(int(v['first']) for v in group),
          sum(int(v['total']) for v in group),Counter(int(v['total']) for v in group))

tests=read('audit')
assert len(tests)==sum(sum(int(v['hit']) for v in read(file)) for file in ('full','uncut','hits'))
for v in tests:
    assert 0<=int(v['cert'])<int(v['firstTurn'])
print('Certified before first meeting',Counter(v['set'] for v in tests))
