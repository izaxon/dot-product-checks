"""Regression and adversarial checks using only the Python standard library."""
from recover import recover,relations,fit
from itertools import combinations
from pathlib import Path
from blind import canon
import json, random

root=Path(__file__).parent
sample=json.loads((root/'minimum.json').read_text())['example']
E={tuple(e) for e in sample['edges']}

def oracle(v):
    # Independent enumeration by brute-force signs, including both orientations.
    res=set()
    for i,j,k in combinations(range(len(v)),3):
        x,y=v[i];a,b=v[j];c,d=v[k]
        if x*b==a*y or len({x*x+y*y,a*a+b*b,c*c+d*d})<3:continue
        if any((x+s*a+t*c,y+s*b+t*d)==(0,0) for s in (-1,1) for t in (-1,1)):
            res.add((i,j,k))
    return res

def example(x,y):
    return [(x,y+1),(x,y),(x,y-1),(x,y-2),(x,y-3),(x,y-4),(0,1),(0,2)]

assert oracle(example(2,0))==E
for size in [2,3,4]:
    W=[(size*x,y) for x,y in [(1,3),(1,2),(1,1),(1,0),(-1,1),(-1,2),(0,1),(-2,2)]]
    assert oracle(W)==E-{(2,4,7)}
try:recover(8,E-{(2,4,7)})
except ValueError as ex:assert 'ambiguity' in str(ex)
else:raise AssertionError()
# A generic change keeps the additive triples while opening both hidden triples.
assert oracle(example(2.5,.25))==E|{(0,2,7),(1,3,7)}
# An equilateral triple has three equalities but counts only once.
assert fit([(1,0),(0,1),(1,1)],[])['valid'][(2,-1,2)]==1
ref=[5,4,5,8,13,20,1,4]
for seed in range(100):
    ids=list(range(8));random.Random(seed).shuffle(ids)
    answer=recover(8,[[ids[i] for i in t] for t in E])
    a,b,c=answer['gram']
    lengths=[a*x*x+2*b*x*y+c*y*y for x,y in answer['basis']]
    assert all(lengths[ids[i]]==lengths[ids[6]]*r for i,r in enumerate(ref))
    assert answer['invariantRank']==6
print('100 permutations and all counterexample checks passed')
