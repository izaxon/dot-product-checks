"""Generate an offline reader from recorded observations, without dependencies."""
import csv,json
from statistics import mean
from score import root,sizes

def read(name):
    with open(root/(name+'.csv'),encoding='utf-8') as file:
        return list(csv.DictReader(file))

data={}
for n in sizes:
    raw=read('raw'+str(n))
    seq=[]
    for t in (0,1,2,3,4,8,n,None):
        group=[r for r in raw if (int(r['t'])==t if t is not None else int(r['t'])>2*n-16)]
        vals=[mean(int(r['equal'])*32/n for r in group if r['arm']==a) for a in 'CD']
        seq.append([str(t) if t is not None else 'Slut',*vals])
    summary=[r for r in read('summary') if int(r['n'])==n]
    memory=read('memory')
    samples=[]
    if n>=512:
        for i in range(250600,250648):
            obs=[r for r in memory if int(r['seed'])==i and int(r['n'])==n]
            assert len(obs)==16
            samples.append(mean((int(r['correct'])-int(r['wrong']))*8/n for r in obs))
    data[n]=dict(seq=seq,summary=summary,samples=samples,unknown=next((float(r["unknown"]) for r in read("recall") if int(r["n"])==n),None))
page=(root/'view.html.in').read_text(encoding='utf-8')
(root.parents[1]/'docs'/'natets-minne.html').write_text(page.replace('OBSERVATIONS',json.dumps(data,separators=(',',':'))),encoding='utf-8')
