"""State-space validation from bits only. No compiler or phase information."""
from pathlib import Path
from collections import Counter,deque
import json

HERE=Path(__file__).parent
RULE=json.loads((HERE/"rule.json").read_text())
OLD=json.loads((HERE.parent/"relay"/"search.json").read_text())["rules"][0]
SIZES=(12,13,16,19,31,64)
ALPHA="01X2"   # integer index = inner bit + twice outer bit

def events(s,rule):
    r,table=rule["r"],rule["table"]
    padded=s[-r:]+s+s[:r]
    for i,x in enumerate(s):
        w=padded[i:i+2*r+1]
        k=min(w,w[::-1])
        if k in table:
            b=table[k]
            y=ALPHA[ALPHA.index(x)^(1<<b)]
            yield s[:i]+y+s[i+1:],k,i

def canonical(s):
    # Rotate only. Keep both mirror orientations distinct.
    return min(s[i:]+s[:i] for i,x in enumerate(s) if x!="0") if s.strip("0") else s

def singles(n,rule):
    assert not list(events("0"*n,rule))
    writes=0
    for d in (1,-1):
        s=("21" if d==1 else "12").ljust(n,"0")
        for _ in range(n):
            target=s[-d:]+s[:-d]
            for j in range(4):
                (s,_,_),=events(s,rule)
                writes+=1
            assert s==target
    return writes

def explore(n,rule):
    starts=[canonical(("21"+"0"*g+"12").ljust(n,"0")) for g in range(n-3)]
    goal,contact=starts[-1],starts[0]
    assert len(set(starts))==len(starts)
    pending=deque(starts)
    seen=set(starts)
    graph={}
    # A target is a sink when reached, but has outgoing edges as a start.
    while pending:
        s=pending.popleft()
        graph[s]=[]
        for t,k,i in events(s,rule):
            assert sum((ALPHA.index(x)^ALPHA.index(y)).bit_count() for x,y in zip(s,t))==1
            w=canonical(t)
            graph[s].append((w,k,s[i]=="X" and t[i]=="0"))
            if w not in seen:
                pending.append(w);seen.add(w)
                assert len(seen)<=100000
    return graph,starts,goal,contact

def analyse(n,rule):
    graph,starts,goal,contact=explore(n,rule)
    indeg=Counter(t for edges in graph.values() for t,k,e in edges if t!=goal)
    queue=deque(v for v in graph if indeg[v]==0)
    order=[]
    while queue:
        s=queue.popleft();order.append(s)
        for t,k,e in graph[s]:
            if t==goal:continue
            indeg[t]-=1
            if indeg[t]==0:queue.append(t)
    out=dict(n=n,starts=len(starts),states=len(graph),edges=sum(map(len,graph.values())),
             stops=sum(not x for x in graph.values()),cycle=len(order)!=len(graph))
    if out["cycle"] or out["stops"]:
        return dict(out,passed=False)
    # Summaries over every schedule to the next goal:
    # (length, number of complete head-on contacts, distance to contact,
    #  number of loose tips extinguished). Count paths with multiplicity.
    data={};paths={}
    for s in reversed(order):
        info=set();count=0
        for t,k,e in graph[s]:
            count+=1 if t==goal else paths[t]
            for d,c,h,f in ([(0,0,0,0)] if t==goal else data[t]):
                info.add((d+1,c+int(s==contact),0 if s==contact else h+1,f+int(e)))
        data[s]=info;paths[s]=count
    out.update(passed=all(data[s]=={(4*g+4,1,4*g,g)} for g,s in enumerate(starts)),
               interval=4*n-12,paths=str(paths[goal]),used=len({k for a in graph.values() for t,k,e in a}))
    return out

def one_sided(n,rule):
    # Look for one path with one pulse completely stationary throughout
    # the travel segment. No obligation to alternate is part of the rule.
    start="1221".ljust(n,"0")
    frontier={start}
    for _ in range(4*(n-4)):
        frontier={t for s in frontier for t,k,i in events(s,rule) if i not in (0,1)}
    return any(s=="12"+"0"*(n-4)+"21" for s in frontier)

def main():
    report=[]
    for n in SIZES:
        row=analyse(n,RULE)
        row["singleWrites"]=singles(n,RULE)
        row["stationaryPossible"]=one_sided(n,RULE)
        print(row)
        report.append(row)
    baseline=analyse(16,OLD)
    print("25S all gaps",baseline)
    drops={}
    for k in RULE["table"]:
        smaller=dict(r=RULE["r"],table={w:b for w,b in RULE["table"].items() if w!=k})
        drops[k]=[n for n in SIZES if not analyse(n,smaller)["passed"]]
    print("dropped",Counter(map(len,drops.values())))
    data=dict(tests=report,baseline=baseline,failedSizesWhenRemoved=drops)
    (HERE/"checks.json").write_text(json.dumps(data,indent=2)+"\n")
    assert all(v["passed"] for v in report)
if __name__=="__main__":main()
