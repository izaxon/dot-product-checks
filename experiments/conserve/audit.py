"""Independent verification of the guarded truth tables and pair dynamics."""
import json,csv
from pathlib import Path
from collections import Counter,deque
from itertools import product
HERE=Path(__file__).parent
A="01X2"

def pair(a,b,k):
    return (a^b).bit_count()+int(k=="P" and a==b!=0)
def energy(s,k):
    if k=="B":return sum(x.bit_count() for x in s)
    return sum(pair(x,y,k) for x,y in zip(s,s[1:]+s[:1]))
def events(s,r):
    n=len(s);k=r["k"]
    moves=set()
    for i,d in product(range(n),[1,-1]):
        sites=range(-2,4) if k=="B" else range(-4,5)
        x=sum(s[(i+t*d)%n]<<(2*j) for j,t in enumerate(sites))
        for m,v,b in r["terms"]:
            if x&m!=v:continue
            u=list(s);u[i]^=1<<b
            if k=="B":
                j=(i+d)%n
                if not (s[i]&(1<<b)) or s[j]&(1<<b):continue
                u[j]^=1<<b
            if energy(u,k)==energy(s,k):moves.add(tuple(u))
    return moves

def canon(s):return min(s[i:]+s[:i] for i in range(len(s)))

def check(r):
    n=16;initial=canon((3,1)+(0,)*6+(1,3)+(0,)*6)
    graph={};todo=deque([initial])
    while todo:
        s=todo.popleft()
        if s in graph:continue
        targets=[canon(t) for t in events(s,r)]
        graph[s]=targets;todo.extend(t for t in targets if t not in graph)
    sides=["X"+a+"0"+b+"X" for a in "12" for b in "12"]
    trap={canon(tuple(map(A.index,x.ljust(n,"0")))) for x in sides}
    reaches=set(trap)
    while True:
        new={s for s,adj in graph.items() if any(t in reaches for t in adj)}-reaches
        if not new:break
        reaches.update(new)
    assert trap<=graph.keys() and set(graph)<=reaches
    assert all(len(graph[s])==2 and set(graph[s])<=trap for s in trap)
    # Is there a schedule that avoids the four-state trap?
    live=set(graph)-trap
    while True:
        new={s for s in live if any(t in live for t in graph[s])}
        if new==live:break
        live=new
    return dict(states=len(graph),edges=sum(map(len,graph.values())),avoid=bool(live))

def main():
    rows=list(csv.DictReader((HERE/"meet.csv").open()))
    rules=json.loads((HERE/"frozen.json").read_text())
    assert len(rows)==len(rules)==125
    for r in rules:
        s=(3,1)+(0,)*14
        for _ in range(3 if r["k"]=="B" else 4):s,=events(s,r)
        assert s==(0,3,1)+(0,)*13
    report={}
    for k in ("D","P","B"):
        data=[v for v in rows if v["k"]==k]
        group=[r for r in rules if r["k"]==k]
        report[k]=dict(raw=sum(len(r["ids"]) for r in group),distinct=len(group),
            dead=sum(int(v["dead"])>0 for v in data),cap=sum(int(v["cap"]) for v in data),
            recurring=sum(v["recurring"]=="1" for v in data),traps={})
        for v in data:
            r=next(r for r in group if str(r["id"])==v["id"])
            if int(v["dead"]):
                assert not events(tuple(map(A.index,v["example"])),r)
            else:
                test=check(r)
                assert test["states"]==int(v["states"]) and test["edges"]==int(v["edges"])
                report[k]["traps"][v["id"]]=test
    print(report)
    (HERE/"summary.json").write_text(json.dumps(report,indent=2)+"\n")
if __name__=="__main__":main()
