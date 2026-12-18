"""Cross-check predicted marks independently from saved run tables."""
import csv
from collections import Counter
from pathlib import Path
root=Path(__file__).resolve().parent
def read(name):
    with (root/(name+'.csv')).open() as f:
        return list(csv.DictReader(f))

def series(s):
    return [int(x) for x in s.split('/')] if s else []

def paired(m,k):
    return [k+(m-4+k)*(2**i-1) for i in range(7)]

pr=read('prepared')
raw=read('noise')
found=read('search')
full=read('whole')
assert len(pr)==544 and len(raw)==960 and len(full)==164
for r in pr:
    m,k=int(r['m']),int(r['k'])
    expected=paired(m,k)
    assert series(r['marks'])==expected
    assert series(r['ticks'])==[x+i+1 for i,x in enumerate(expected)]
    assert int(r['S'])==int(r['A'])+int(r['B'])==expected[-1]
    assert int(r['nodes'])==m+6+2*expected[-1]
    assert int(r['lights'])==m+6+expected[-1]
    assert int(r['orig'])>0
for r in raw:
    assert int(r['nodes'])==int(r['n'])+2*int(r['S'])
    assert int(r['turns'])==0
for r in found:
    m,k=int(r['m']),int(r['k'])
    if r['kind']=='opposite':
        assert series(r['marks'])==paired(m,k)
    elif r['kind']=='solo':
        assert series(r['marks'])==[(m+2)*(2**i-1) for i in range(1,5)]
target={(r['graph'],r['trial']):r['marks'] for r in found if r['kind']=='opposite'}
for r in full:
    assert r['local']==target[r['graph'],r['trial']]
    t=series(r['global'])
    assert all(t[i]-t[i-1]==2*(t[i-1]-t[i-2]) for i in range(2,7))==(r['hit']=='1')
    if r['hit']=='0':print('deviation',r)
print('scan',Counter(r['kind'] for r in found))
print('pair',len(target),'graphs',len(set(k[0] for k in target)))
out=[]
for mode in ['A','B','alternate','random','all']:
    rows=[r for r in pr if mode in (r['mode'],'all')]
    print(mode,len(rows),'no triangles',sum(r['peak']=='0' for r in rows),
          'both moved',sum(min(int(r['A']),int(r['B']))>0 for r in rows))
    out.append(dict(series='prepared',mode=mode,n=len(rows),moved=sum(int(r['S'])>0 for r in rows),
                    anyTriangle=sum(int(r['peak'])>0 for r in rows),idle=sum(int(r['idle']) for r in rows),
                    success=sum(int(r['hit']) for r in rows)))
for p in ['0','0.25','0.5','0.75','1']:
    rows=[r for r in raw if r['p']==p]
    assert len(rows)==192
    out.append(dict(series='noise',mode=p,n=len(rows),moved=sum(int(r['S'])>0 for r in rows),
                    anyTriangle=sum(int(r['peak'])>0 for r in rows),idle=sum(int(r['idle']) for r in rows),
                    success=sum(int(r['hit']) for r in rows)))
with (root/'summary.csv').open('w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=out[0],lineterminator='\n')
    w.writeheader()
    w.writerows(out)
