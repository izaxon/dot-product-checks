"""Direct test from physical bits. The observer never supplies a phase to the rule."""
import json,sys
from pathlib import Path
from collections import Counter,deque
HERE=Path(__file__).parent
sys.path.insert(0,str(HERE.parent/"unified"))
from verify import ALPHA,canonical,events,singles

def energy(s):
    return sum((ALPHA.index(x)^ALPHA.index(y)).bit_count()+int(x==y!="0")
               for x,y in zip(s,s[1:]+s[:1]))
def test(n,rule):
    starts=[canonical(("21"+"0"*g+"12").ljust(n,"0")) for g in range(1,n-4)]
    goal=starts[-1];contact=starts[0]
    assert goal==canonical("12021".ljust(n,"0"))
    graph={}
    todo=deque(starts)
    while todo:
        s=todo.popleft()
        if s in graph:continue
        assert energy(s)==8
        edges=[]
        for t,k,i in events(s,rule):
            assert energy(t)==8
            assert sum((ALPHA.index(x)^ALPHA.index(y)).bit_count() for x,y in zip(s,t))==1
            u=canonical(t);edges.append(u)
            if u not in graph:todo.append(u)
        graph[s]=edges
        assert edges and len(graph)<100000
    indeg=Counter(t for a in graph.values() for t in a if t!=goal)
    todo=deque(s for s in graph if indeg[s]==0);order=[]
    while todo:
        s=todo.popleft();order.append(s)
        for t in graph[s]:
            if t==goal:continue
            indeg[t]-=1
            if indeg[t]==0:todo.append(t)
    assert len(order)==len(graph)
    info={};paths={}
    for s in reversed(order):
        info[s]=set();paths[s]=0
        for t in graph[s]:
            paths[s]+=1 if t==goal else paths[t]
            for a,b,c in ([(0,0,0)] if t==goal else info[t]):
                info[s].add((a+1,b+(s==contact),0 if s==contact else c+1))
    for g,s in enumerate(starts,1):
        assert info[s]=={(4*(g-1)+8,1,4*(g-1))},(g,info[s])
    return dict(n=n,distances=len(starts),states=len(graph),edges=sum(map(len,graph.values())),
                interval=4*(n-4),paths=str(paths[goal]),solo=singles(n,rule))
if __name__=="__main__":
    rule=json.loads((HERE/"rule.json").read_text())
    for word,b in rule["table"].items():
        i=rule["r"]
        changed=word[:i]+ALPHA[ALPHA.index(word[i])^(1<<b)]+word[i+1:]
        assert energy(word)==energy(changed)
    data=[test(n,rule) for n in [13,14,16,19,24,31,64,127]]
    print(data)
    (HERE/"all.json").write_text(json.dumps(data,indent=2)+"\n")
