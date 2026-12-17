"""Aggregate exact counts and check the analytic predictions."""
import csv
from collections import defaultdict
from pathlib import Path
root=Path(__file__).parent

def read(name):
    with open(root/(name+'.csv'),encoding='utf-8') as f:
        return list(csv.DictReader(f))

def save(name,rows):
    with open(root/(name+'.csv'),'w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def analyse():
    data=defaultdict(dict)
    for row in read('scores'):
        data[int(row['t'])][row['reader']+row['k']]=row
    assert len(data)==57
    extras=read('radius')
    assert all(int(x['wrong3'])==0 for x in extras if int(x['t'])>=2)
    assert all(int(x['wrong2'])==(15 if x['class']=='S' and int(x['t'])%2 else 0)
               for x in extras if int(x['t'])>=2)
    rows=[]
    for t,b in sorted(data.items()):
        def acc(key):
            return float(b[key]['accuracy'])
        def cap(key):
            return float(b[key]['upper'])
        assert len(b)==18
        for key,row in b.items():
            if row['reader']!='TF' and row['reader']!='Q':
                assert cap(key)+1e-12>=acc(key)
            if t<2:
                assert float(row['accuracy'] or row['upper'])==.5
        row=dict(t=t,n=int(b['T1']['n']),r=b['T1']['r'],
                 T1=acc('T1'),T2=acc('T2'),T64=acc('T64'),gain=acc('T2')-acc('T1'),
                 F1=acc('F1'),F2=acc('F2'),F64=acc('F64'),Q=acc('Q1'),
                 bestT64=cap('T64'),bestF64=cap('F64'),bestTF2=cap('TF2'),bestTF64=cap('TF64'))
        rows.append(row)
        if not row['r']:
            continue
        r=int(row['r'])
        m=2**(r+1)
        arcs=3*(4*m-2)
        assert arcs==int(b['T1']['arcs'])
        for key,s,errors in [('T1',9*m,18),('T2',10*m,22),('F1',7*m,8),('F2',10*m,16)]:
            assert (int(b[key]['hitS']),int(b[key]['hitM']))==(s,arcs-errors)
        assert acc('Q1')==1 and acc('F2')>=.75
        assert acc('F2')==acc('F64')==cap('F64') and acc('T2')==acc('T64')
        assert abs(cap('TF64')-(1-(2*m-6)/(2*arcs)))<1e-12
        if r>=9:
            assert row['gain']>=.02 and row['T2']>=.85
            print(t,row)
    save('summary',rows)
    print('All checks passed',sum(int(r['n'])*6 for r in rows),'class-specific starts across 57 times')

if __name__=='__main__':
    analyse()
