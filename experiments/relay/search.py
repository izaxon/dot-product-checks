"""Finite rule synthesis. Digits are two edge bits in Gray order 0,1,2,X."""
from collections import Counter, deque
from itertools import permutations
from pathlib import Path
import json

HERE = Path(__file__).parent
BIT = dict(zip("012X", ("00", "10", "11", "01")))
DIGIT = {v:k for k,v in BIT.items()}

def change(s,i,b):
    v = list(BIT[s[i]])
    v[b] = str(1-int(v[b]))
    return s[:i]+DIGIT["".join(v)]+s[i+1:]

def key(s,i,r):
    w = "".join(s[k%len(s)] for k in range(i-r,i+r+1))
    return min(w,w[::-1])

def enabled(s,r,table):
    for i in range(len(s)):
        b = table.get(key(s,i,r))
        if b is not None:
            yield i,b

def successors(s,r,table):
    for i,b in enabled(s,r,table):
        t = change(s,i,b)
        assert sum(a!=b for x,y in zip(s,t) for a,b in zip(BIT[x],BIT[y])) == 1
        yield t

def attempts():
    # Keep empty space on either side of the three changed sites.
    for order in permutations([(0,0),(0,1),(1,1),(2,0)]):
        trace = ["210"]
        for i,b in order:
            trace.append(change(trace[-1],i,b))
        assert trace[-1]=="021"
        yield order,trace

def infer(order,trace,r):
    table = {}
    for w,(i,b) in zip(trace,order):
        s = w+"0"*14
        for j in range(len(s)):
            k = key(s,j,r)
            value = b if i==j else None
            if table.setdefault(k,value)!=value:
                return None
    if table["0"*(2*r+1)] is not None:
        return None
    return dict(sorted((k,b) for k,b in table.items() if b is not None))

def check(r,table):
    flips=0
    for n in (8,11,17,64):
        z="0"*n
        assert not list(enabled(z,r,table))
        for d in (1,-1):
            s = "21"+z[2:] if d==1 else "12"+z[2:]
            origin=s
            for j in range(10*n):
                target=s[-d:]+s[:-d]
                for i in range(4):
                    s, = successors(s,r,table)
                    flips+=1
                assert s==target
            assert s==origin
    return flips

def goal(s):
    return s.count("0")==len(s)-4 and "1221" in s+s[:3]

def meet(r,table):
    s="21"+"0"*6+"12"+"0"*6
    edges={}
    distance={s:0}
    queue=deque([s])
    while queue:
        v=queue.popleft()
        edges[v]=[] if goal(v) else list(successors(v,r,table))
        for w in edges[v]:
            if w not in distance:
                if len(distance)>=100000:
                    return dict(states=len(distance),capped=True)
                distance[w]=distance[v]+1
                queue.append(w)
    # Kahn's algorithm checks for cycles, not just paths converging.
    indeg=Counter(w for row in edges.values() for w in row)
    queue=deque(v for v in edges if not indeg[v])
    seen=0
    while queue:
        v=queue.popleft()
        seen+=1
        for w in edges[v]:
            indeg[w]-=1
            if not indeg[w]:
                queue.append(w)
    dead=sorted(v for v,a in edges.items() if not a and not goal(v))
    return dict(states=len(edges),capped=False,cycle=seen!=len(edges),
                targets=sum(map(goal,edges)),stops=len(dead),
                examples=dead[:4],maxDistance=max(distance.values()))

def main():
    summary=[]
    rules=[]
    for r in (1,2,3):
        for connected in (True,False):
            pool=[(o,t) for o,t in attempts() if not connected or "X" not in "".join(t)]
            valid=0
            for order,trace in pool:
                table=infer(order,trace,r)
                if table is None:
                    continue
                valid+=1
                if not connected:
                    rules.append(dict(r=r,table=table,trace=trace,flips=check(r,table),
                       seed={x:len(list(enabled(x+"0"*15,r,table))) for x in "1X"},
                       meeting=meet(r,table)))
            summary.append(dict(r=r,connected=connected,orders=len(pool),passed=valid))
    rules.sort(key=lambda v:(v["r"],len(v["table"]),list(v["table"].items())))
    assert len({(v['r'],tuple(v['table'].items())) for v in rules})==len(rules)
    data=dict(summary=summary,rules=rules)
    (HERE/"search.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    print(summary)
    for v in rules:
        print(v)
if __name__=="__main__":
    main()
