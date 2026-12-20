"""Finite base of the spacing argument, and independent follow-up measurements."""
from verify import RULE,HERE,ALPHA,events,analyse,explore,singles,one_sided,SIZES,json
from synthesize import obligations,TRACES
from collections import Counter

class MaskTable(dict):
    # Lazy expansion. Symmetric masks enable the outer bit.
    def __init__(self,src):
        super().__init__(src["exact"])
        self.tests=src["masks"]
    def hits(self,k):
        views=["".join(format(ALPHA.index(c),"02b") for c in w) for w in (k,k[::-1])]
        return {i for i,t in enumerate(self.tests)
                if any(all(a=="-" or a==b for a,b in zip(t,v)) for v in views)}
    def __contains__(self,k):
        if super().__contains__(k):return True
        if not self.hits(k):return False
        self[k]=1
        return True

def check(n):
    rows=0
    for s,a,kind in obligations(TRACES[2],n):
        opts={(i,RULE["table"][k]) for t,k,i in events(s,RULE)}
        assert bool(a)==bool(opts) and opts<=a
        rows+=1
    return rows

def landings(n):
    # Do not rotate here. Keep the actual location of the next encounter.
    front={"1221".ljust(n,"0"):1}
    for _ in range(4*(n-4)):
        after=Counter()
        for s,count in front.items():
            for t,k,i in events(s,RULE):after[t]+=count
        front=after
    assert all("2112" in s for s in front)
    return {s.index("2112"):v for s,v in sorted(front.items())}

def separate(n,rule):
    g,_,goal,contact=explore(n,rule)
    q=[contact];turn=set()
    while q:
        s=q.pop()
        if s==goal or s in turn:continue
        turn.add(s)
        q.extend(t for t,k,e in g[s])
    return [{k for s in a for t,k,e in g[s]} for a in (turn,set(g)-turn)]

def main():
    report={"obligations":{n:check(n) for n in range(11,25)},
            "short":[analyse(n,RULE) for n in (9,10)],
            "landings":{n:landings(n) for n in SIZES}}
    turn,move=separate(16,RULE)
    report["turnOnly"]=sorted(turn-move)
    print("full",len(turn),len(move),len(turn&move))
    source=json.loads((HERE/"shared.json").read_text())
    tab=MaskTable(source)
    alt=dict(r=4,table=tab)
    assert not any(tab.hits(k) for k in source["exact"])
    checks=[]
    for n in [11,*SIZES,24]:
        row=analyse(n,alt)
        row["singleWrites"]=singles(n,alt)
        row["stationaryPossible"]=one_sided(n,alt)
        print(n,row["passed"],row["stops"],row["paths"] if row["passed"] else None)
        assert row["passed"]
        a,b=separate(n,alt)
        solo={k for w in ("210","X10","X11","X21") for t,k,i in events(w.ljust(n,"0"),alt)}
        turnTests=set().union(*(tab.hits(k) for k in a))
        soloTests=set().union(*(tab.hits(k) for k in solo))
        assert not a&source["exact"].keys()
        assert turnTests==soloTests=={0,1,2}
        assert set(source["exact"])<=b
        checks.append(row)
    report["shared"]=checks
    (HERE/"proof.json").write_text(json.dumps(report,indent=2)+"\n")
    print("landings 16",report["landings"][16])
if __name__=="__main__":main()
