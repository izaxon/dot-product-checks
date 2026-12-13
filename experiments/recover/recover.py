"""Use only n and a complete list of unordered, fully coupled triples."""
from pathlib import Path
import json
from blind import solve
from metric import fit,relations,dot,qform,det
from itertools import combinations

def invariants(v,g):
    # A nonzero minor mod a prime is nonzero over Q. Two independent
    # null vectors 1,lambda supply the matching upper bound on rank.
    P=1000000007
    lam=[dot(qform(p),g) for p in v]
    if len(set(lam))<2:raise ValueError()
    rows={}
    for i,j,k in sorted(relations(v)):
        a,b,c=lam[i],lam[j],lam[k]
        row=[0]*len(v)
        row[i]=b-c;row[j]=c-a;row[k]=a-b
        assert sum(row)==dot(row,lam)==0
        for t in range(len(v)):
            z=row[t]%P
            if not z:continue
            if t not in rows:
                factor=pow(z,-1,P)
                rows[t]=[u*factor%P for u in row]
                break
            row=[(x-z*y)%P for x,y in zip(row,rows[t])]
        if len(rows)==len(v)-2:break
    return len(rows)

def recover(n,triples):
    shapes,tree=solve(n,triples)
    answers=[]
    for v in shapes:
        row=fit(v,triples)
        if row['generic']==row['missing']:
            raise ValueError('Continuous metric ambiguity')
        for g,score in row['valid'].items():
            if score!=row['missing']:continue
            alternatives=[row['generic']]+[s for h,s in row['valid'].items() if h!=g]
            answers.append(dict(n=n,full=len(triples),all=row['total'],missing=row['missing'],
                            second=max(alternatives),rays=len(row['valid']),basis=v,gram=g,
                            invariantRank=invariants(v,g),search=tree))
    if len(answers)!=1:raise ValueError('Expected one solution, got '+str(len(answers)))
    return answers[0]

if __name__=='__main__':
    root=Path(__file__).parent
    data=json.loads((root/'input.json').read_text())
    out=[recover(**case) for case in data]
    (root/'recovered.json').write_text(json.dumps(out,indent=2))
    for row in out:print({k:v for k,v in row.items() if k!='basis'})
