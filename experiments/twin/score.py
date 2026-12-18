"""Summarize paired interventions without treating symmetries as replicates."""
import csv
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

def summarize():
    p,c=read("prism"),read("catalog")
    assert len(p)==1736 and len(c)==1752
    for r in p+c:
        assert bool(r['overlap'])==bool(set(r['areaA'].split('/'))&set(r['areaB'].split('/')))
        assert not r['firstContact'] or int(r['overlap'])<=int(r['firstContact'])
        for k in ('A','B'):
            assert bool(int(r['d'+k]))==bool(r['first'+k])
            assert not r['first'+k] or 2<=int(r['first'+k])<=128
    out=[]
    def group(name,rows):
        for label,test in [('all',lambda r:True),('separate',lambda r:not r['firstContact']),
                           ('disjoint',lambda r:not r['overlap'])]:
            b=list(filter(test,rows))
            freq=[0,0,0,0]
            for r in b:
                freq[int(bool(r['firstA']))+2*int(bool(r['firstB']))]+=1
            out.append(dict(group=name,filter=label,n=len(b),none=freq[0],Aonly=freq[1],
                            Bonly=freq[2],both=freq[3],sameTarget=sum(bool(r['sameTarget']) for r in b),
                            opposite=sum(bool(r['opposite']) for r in b)))
            if name in ['prism','t0','delayed','catalog'] or label=='disjoint':
                print(name,label,len(b),freq)
    group("prism",p)
    for t in (0,1,4,12,28,60):
        b=[r for r in p if int(r['lead'])==t]
        assert len(b)==(306 if t==0 else 2*(3*(6+2*t)-1))
        group('t'+str(t),b)
    delay=[r for r in p if int(r['lead'])]
    group("delayed",delay)
    group("catalog",c)
    for label in sorted({r['label'] for r in c}):
        group(label,[r for r in c if r['label']==label])
    save("summary",out)
    combos=[]
    for name,q in [('delayed',delay),('disjoint',[r for r in delay if not r['overlap']])]:
        valid=[r for r in q if r['old']]
        for r in q:
            assert bool(r['old'])==(r['dOld']!='' and r['dTotal']!='')
        record=dict(group=name,eligible=len(valid),noOriginal=len(q)-len(valid),
                    old=sum(bool(r['firstOld']) for r in valid),
                    new=sum(bool(r['firstB']) for r in valid),
                    total=sum(bool(r['firstTotal']) for r in valid),
                    onlyNew=sum(not r['firstOld'] and bool(r['firstB']) for r in valid))
        print(record)
        combos.append(record)
    save("baseline",combos)

if __name__=="__main__":
    summarize()
