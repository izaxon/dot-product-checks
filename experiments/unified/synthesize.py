"""Compile obligations into local decisions. The simulator never imports this file."""
from pathlib import Path
from itertools import product
from collections import Counter
import json

HERE=Path(__file__).parent
N=24
BITS=dict(zip("012X",("00","10","11","01")))
OLD=json.loads((HERE.parent/"relay"/"search.json").read_text())["rules"]
TRACES=sorted({tuple(row["trace"]) for row in OLD})
def diff(a,b):
    (e,)=((i,j) for i,(x,y) in enumerate(zip(a,b)) for j in range(2) if BITS[x][j]!=BITS[y][j])
    return e

def obligations(trace,n=N):
    yield "0"*n, set(), "empty"
    edits=[diff(a,b) for a,b in zip(trace,trace[1:])]
    for p,(i,j) in enumerate(edits):
        yield trace[p].ljust(n,"0"),{(i,j)},"single"
    # Anchors for each pulse are its two original positions. A nonzero
    # phase commits one empty slot, even before that slot's bit is lit.
    for g,p,q in product(range(n-3),range(4),range(4)):
        busy=int(p>0)+int(q>0)
        if not g or g<busy:continue
        L=trace[p][:2+(p>0)]
        R=trace[q][:2+(q>0)][::-1]
        s=(L+"0"*(g-busy)+R).ljust(n,"0")
        events=set()
        if p or g>busy:events.add(edits[p])
        if q or g>busy:
            i,j=edits[q]
            events.add((3+g-i,j))
        yield s,events,"pair"
    for w in product("12",repeat=4):
        if "".join(w)=="1221":continue
        yield "".join(w).ljust(n,"0"),{(i,1) for i,x in enumerate(w) if x!="1221"[i]},"turn"

def compile_rule(rows,r):
    unsafe=set()
    demands=[]
    for s,allowed,kind in rows:
        opts=set()
        padded=s[-r:]+s+s[:r]
        for i in range(len(s)):
            w=padded[i:i+2*r+1]
            k=min(w,w[::-1])
            for b in (0,1):
                if (i,b) in allowed:opts.add((k,b))
                else:unsafe.add((k,b))
        if allowed:demands.append((s,kind,opts))
    # A decision is usable only if every occurrence permits this bit.
    needs=[(s,kind,a-unsafe) for s,kind,a in demands]
    failed=Counter(kind for s,kind,a in needs if not a)
    result=dict(r=r,uncovered=dict(failed),missing=sum(failed.values()))
    if failed:
        result["example"]=next(s for s,kind,a in needs if not a)
        return result
    choices=set().union(*(a for s,kind,a in needs))
    assert len({k for k,b in choices})==len(choices)
    # Remove rare entries first. Keep each nonempty obligation covered.
    subsets={frozenset(a) for s,kind,a in needs}
    counts=Counter(x for a in subsets for x in a)
    keeps=choices.copy()
    for x in sorted(choices,key=lambda e:(counts[e],e)):
        if all(a & (keeps-{x}) for a in subsets if x in a):
            keeps.remove(x)
    assert all(a&keeps for a in subsets)
    assert all(any(a&keeps=={x} for a in subsets) for x in keeps)
    result.update(before=len(choices),size=len(keeps),table=dict(sorted(keeps)))
    return result

def main():
    report=[]
    for t in TRACES:
        rows=list(obligations(t))
        for r in range(1,6):
            ans=compile_rule(rows,r)
            print(t[1:4],r,ans.get("missing"),ans.get("size"),ans.get("uncovered"))
            report.append(dict(trace=t,**ans))
    pool=[x for x in report if not x["missing"]]
    if pool:
        v=min(pool,key=lambda x:(x["r"],x["size"],x["trace"]))
        print("selected",v)
        (HERE/"rule.json").write_text(json.dumps({k:v[k] for k in ("r","table")},indent=2)+"\n")
    for x in report:x.pop("table",None)
    (HERE/"search.json").write_text(json.dumps(report,indent=2)+"\n")
if __name__=="__main__":main()
