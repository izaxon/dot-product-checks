"""One fitted line per trajectory and readout. Controls remain separate."""
from pathlib import Path
from statistics import median,mean
from math import log
import csv
root=Path(__file__).parent
def read(name):
    with (root/(name+'.csv')).open(encoding='utf-8') as f:
        return list(csv.DictReader(f))

def save(name,rows):
    with (root/(name+'.csv')).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def slope(rows):
    x=[log(int(r['n'])) for r in rows]
    y=[log(float(r['mean'])) for r in rows]
    x0,y0=mean(x),mean(y)
    return sum((u-x0)*(v-y0) for u,v in zip(x,y))/sum((u-x0)**2 for u in x)

def fit():
    data=read('measure')
    for r in read('uniform'):
        data.append(dict(r,label='uniform',arm='live'))
    assert len(data)==310
    rows=[]
    for label in dict.fromkeys(r['label'] for r in data):
        group=[r for r in data if r['label']==label]
        controls=[]
        for arm,rep in [('random',i) for i in range(250700,250708) if label!='uniform']+[('live',0),('live',1)]:
            run=[r for r in group if r['arm']==arm and int(r['rep'])==rep]
            assert [int(r['t']) for r in run]==list(range(5,10))
            assert [r['n'] for r in run]==[r['n'] for r in group if r['arm']=='live' and r['rep']=='0']
            beta=slope(run)
            if arm=='random':
                controls.append(beta)
            early,late=slope(run[:3]),slope(run[2:])
            r=run[-1]
            row=dict(label=label,arm=arm,rep=rep,n=r['n'],D=r['mean'],coverage=r['coverage'],
                     slope=beta,dimension=1/beta,early=early,late=late,shift=abs(late-early),
                     control='',delta='')
            if arm=='live':
                if controls:
                    row.update(control=median(controls),delta=beta-median(controls))
                print(label,rep,*[round(float(row[k]),5) if row[k]!='' else '-' for k in ('slope','dimension','early','late','shift','control','delta')])
            rows.append(row)
    save('fits',rows)
    for rep in (0,1):
        a=[r for r in rows if r['arm']=='live' and r['rep']==rep and r['label'] not in ['full','uniform']]
        assert len(a)==5
        span=max(r['slope'] for r in a)-min(r['slope'] for r in a)
        stability=max(r['shift'] for r in a)
        count=max(sum(sign*r['delta']>=.05 for r in a) for sign in (-1,1))
        print(rep,'spread',span,'max change',stability,'distinct',count,'pass',span<=.05 and stability<=.05 and count>=4)
    o=read('orbits')
    assert sum(int(r['weight']) for r in o)==4096
    for k in range(13):
        b=[r for r in o if int(r['k'])==k]
        print(k,len(b),min(int(r['n']) for r in b),max(int(r['n']) for r in b),sum(int(r['weight']) for r in b if int(r['unsplit'])))
    print('nonempty with unsplit node',sum(int(r['weight']) for r in o if int(r['k']) and int(r['unsplit'])))
if __name__=='__main__':
    fit()
