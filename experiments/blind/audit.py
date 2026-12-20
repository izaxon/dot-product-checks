"""Audit the local examples and four-flip test independently of JavaScript."""
from follow import RULES,HERE,A,decoder
from fractions import Fraction
from itertools import permutations
import csv,json,sys
sys.path.insert(0,str(HERE.parent/"unified"))
import verify as control

def exact(moves):
    choices=[]
    for order in permutations(range(4)):
        s="2112".ljust(16,"0")
        p=Fraction(1)
        for i in order:
            t=s[:i]+str(3-int(s[i]))+s[i+1:]
            opts=list(moves(s))
            if t not in opts:break
            p/=len(opts);s=t
        else:choices.append(p)
    return len(choices),sum(choices)

def rows(name):
    with (HERE/name).open() as f:return list(csv.DictReader(f))

def main():
    data=rows("results.csv")
    paths=json.loads((HERE/"paths.json").read_text())
    assert len(data)==len(paths)==len(RULES)==124
    probs=[]
    for r,x,y in zip(RULES,data,paths):
        assert r["id"]==int(x["id"])==y["id"]
        moves=decoder(r)
        k,p=exact(moves);probs.append(p)
        assert k==int(x["ways"]) and abs(p-float(x["p"]))<1e-12
        assert (p==1)==(x["all"]=="true")
        assert not list(moves("0"*24))
        for d in (1,-1):
            s=("21" if d==1 else "12").ljust(24,"0")
            for j in range(24):
                t=s[-d:]+s[:-d]
                for i in range(4):s,=moves(s)
                assert t==s
        for key,w in (("cw","21"),("ccw","12"),("empty","")):
            if key not in y:continue
            for n in (16,64):
                s="000021000012".ljust(n,"0")
                for f in y[key]:
                    i,b=divmod(f,2)
                    assert 2<=i<=13
                    t=s[:i]+A[A.index(s[i])^(1<<b)]+s[i+1:]
                    assert t in moves(s)
                    s=t
                assert s.strip("0")==w
    full=[x for x in data if x["cap"]=="0"]
    for s in rows("sizes.csv"):
        assert s["status"]=="full" and int(s["cannotReachSingle"])==int(s["dead"])==0
        if s["n"]=="16":assert data[int(s["id"])-1]["states"]==s["states"]
    ctrl=control.analyse(16,control.RULE)
    assert ctrl["passed"] and ctrl["interval"]==52
    def total(k):return sum(int(x[k]) for x in data)
    summary=dict(rules=len(data),possible=sum(p>0 for p in probs),certain=sum(p==1 for p in probs),
        best=str(max(probs)),mean=str(sum(probs)/len(probs)),complete=len(full),
        completeWithStop=sum(int(x["dead"])>0 for x in full),completeWithCycle=sum(int(x["cyclic"])>0 for x in full),
        completeWithClosedCycle=sum(int(x["closed"])>0 for x in full),
        reachedContact=total("contact"),reachedOutgoing=total("out"),capped=total("cap"),
        runs=len(data)*64,counts={k:total(k) for k in ("stopped","near","weakHits","arrive","exit","zero")},
        pathsSingle=sum("cw" in y for y in paths),pathsEmpty=sum("empty" in y for y in paths),
        pathsEither=sum("empty" in y or "cw" in y for y in paths),control25T=ctrl)
    print(summary)
    (HERE/"summary.json").write_text(json.dumps(summary,indent=2)+"\n")
if __name__=="__main__":main()
