"""25W exploratory construction. Pair outcomes ARE part of this design."""
import sys,json
from pathlib import Path
from itertools import product
HERE=Path(__file__).parent
sys.path.insert(0,str(HERE.parent/"unified"))
from synthesize import diff,compile_rule
from verify import ALPHA,events,singles

def w(a,b):
    return (ALPHA.index(a)^ALPHA.index(b)).bit_count()+int(a==b!="0")
def H(s):
    return sum(w(a,b) for a,b in zip(s,s[1:]+s[:1]))

def rows(n):
    path=["210","X10","X20","X21","021"]
    turn=["21","X1","X2","02","12"]
    yield "0"*n,set(),"empty"
    e=[diff(a,b) for a,b in zip(path,path[1:])]
    f=[diff(a,b) for a,b in zip(turn,turn[1:])]
    for p in range(4):yield path[p].ljust(n,"0"),{e[p]},"solo"
    for g,p,q in product(range(2,n-4),range(4),range(4)):
        busy=int(p>0)+int(q>0)
        if g<=busy:continue
        L=path[p][:2+(p>0)]
        R=path[q][:2+(q>0)][::-1]
        s=(L+"0"*(g-busy)+R).ljust(n,"0")
        a=set()
        if p or g>1+busy:a.add(e[p])
        if q or g>1+busy:a.add((3+g-e[q][0],e[q][1]))
        yield s,a,"travel"
    for p,q in product(range(5),repeat=2):
        if p==q==4:continue
        s=(turn[p]+"0"+turn[q][::-1]).ljust(n,"0")
        a=set()
        if p<4:a.add(f[p])
        if q<4:a.add((4-f[q][0],f[q][1]))
        yield s,a,"bounce"

def check(rule,n):
    bad=[];count=0
    for s,a,k in rows(n):
        actual=set()
        h=H(s)
        assert h==dict(empty=0,solo=4,travel=8,bounce=8)[k]
        for t,key,i in events(s,rule):
            assert H(t)==h
            actual.add((i,rule["table"][key]))
        if bool(actual)!=bool(a) or actual-a:bad.append([s,k])
        count+=1
    return dict(n=n,rows=count,errors=len(bad),example=bad[:1])

if __name__=="__main__":
    for r in range(1,8):
        result=compile_rule(list(rows(24)),r)
        print(r,result.get("missing"),result.get("size"),result.get("example"))
        if result["missing"]:continue
        rule=dict(r=r,table=result["table"])
        print(rule)
        c=[check(rule,n) for n in range(9,29)]
        print(c[:7])
        (HERE/"test.json").write_text(json.dumps(c,indent=2)+"\n")
        (HERE/"rule.json").write_text(json.dumps(rule,indent=2)+"\n")
        break
