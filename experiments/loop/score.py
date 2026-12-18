"""Aggregate runs, check invariant consequences, archive with fixed timestamps."""
import csv
import gzip
from collections import Counter
from pathlib import Path
root = Path(__file__).resolve().parent
def save(name, records):
    with (root/name).open('w', newline='') as f:
        out=csv.DictWriter(f, fieldnames=records[0].keys(), lineterminator='\n')
        out.writeheader()
        out.writerows(records)

def doubled(value):
    a=list(map(int,value.split('/')))
    return len(a)==7 and a[1]>a[0] and all(a[i]-a[0]==(a[1]-a[0])*(2**i-1) for i in range(7))

modes=['old','link','bridge']
stats={(n,m):Counter() for n in [0,*range(18,30,2)] for m in modes}
graphs={k:set() for k in stats}
success={k:set() for k in stats}
hits=[]
for n in range(18,30,2):
    file=root/f'trials{n}.csv'
    if file.exists():
        with (root/(file.name+'.gz')).open('wb') as f:
            with gzip.GzipFile(filename='',fileobj=f,mode='wb',mtime=0) as out:
                out.write(file.read_bytes())
    with gzip.open(root/(file.name+'.gz'),'rt') as f:
        reader=csv.DictReader(f)
        for i in range(1,4097):
            seed=50000000+100000*n+i
            k=None
            for m in modes:
                for j in range(4):
                    v=next(reader)
                    if k is None:k=v['k']
                    assert (int(v['n']),int(v['seed']),int(v['j']),v['mode'],v['k'])==(n,seed,j,m,k)
                    a,b=int(v['closed']),int(v['first'])
                    hit=v['reason']=='hit'
                    if m=='old':assert not a
                    if hit:
                        assert a>0 and int(v['early'])==1 and int(v['m'])>=6
                        assert a<=int(v['cert'])<=64 and int(v['steps'])<=2048
                        assert int(v['turn'])==7 and min(int(v['A']),int(v['B']))>0
                        assert doubled(v['marks']) and not doubled(v['ticks'])
                        marks=[int(x) for x in v['marks'].split('/')]
                        assert marks[-1]-marks[0]==int(v['A'])+int(v['B'])
                        assert marks[1]-marks[0]==int(v['m'])+marks[0]-4
                        hits.append(v)
                    for key in [(n,m),(0,m)]:
                        if a:graphs[key].add(seed)
                        if hit:success[key].add(seed)
                        stats[key].update(dict(runs=1,closed=int(a>0),early=int(v['early']),
                            closedFirst=int(a>0 and (not b or b>a)),cert=int(int(v['cert'])>0),
                            hits=int(hit),noPrior=int(hit and b>=a),strict=int(hit and b>a),
                            firstOrder=int(hit and j==0),limit=int(v['reason']=='limit')))
        assert next(reader,None) is None
table=[]
for (n,m),s in stats.items():
    row=dict(n=n or 'all',mode=m,**s,closedGraphs=len(graphs[n,m]),hitGraphs=len(success[n,m]))
    table.append(row)
    if not n:print(row)
save('summary.csv',table)
save('hits.csv',hits)
