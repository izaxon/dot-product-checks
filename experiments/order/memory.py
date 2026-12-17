"""Prespecified sign check on new 25E graphs."""
import csv
from math import comb
from statistics import mean
from score import root,save

with open(root/'memory.csv',encoding='utf-8') as file:
    rows=[{k:int(v) for k,v in r.items()} for r in csv.DictReader(file)]
assert len(rows)==1536
def score(group):
    return mean((r['correct']-r['wrong'])*8/r['n'] for r in group)
output=[]
for n in [512,1024]:
    group=[r for r in rows if r['n']==n]
    assert all(r['correct']+r['wrong']+r['unknown']==n//8 for r in group)
    scores=[]
    for seed in range(250600,250648):
        seq=[r for r in group if r['seed']==seed]
        assert [r['t'] for r in seq]==list(range(2*n-15,2*n+1))
        scores.append(score(seq))
    positive=sum(x>0 for x in scores)
    tail=sum(comb(48,k) for k in range(positive,49))/2**48
    out=dict(n=n,positive=positive,zero=scores.count(0),tail=tail,score=mean(scores),
             accuracy=(1+mean(scores))/2,last=score([r for r in group if r['t']==2*n]),
             passed=positive>=34 and mean(scores)>0)
    for k in ['correct','wrong','unknown']:
        out[k]=mean(r[k]*8/n for r in group)
    for phase in range(8):
        out[f'phase{phase}']=score([r for r in group if r['t']%8==phase])
    print(out)
    output.append(out)
save('recall',output)
