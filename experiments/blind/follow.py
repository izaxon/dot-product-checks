"""Exploratory independent check on other sizes for the two selected rules."""
import json,csv
from pathlib import Path
from collections import deque,Counter
from functools import lru_cache

HERE=Path(__file__).parent
RULES=json.loads((HERE/"rules.json").read_text())
A="01X2"

def rotate(s):
    # Quotient by translation, but never by reflection.
    return min((s[i:]+s[:i] for i,x in enumerate(s) if x!="0"),default=s)

def decoder(r):
    @lru_cache(None)
    def read(w):
        result=set()
        for word in (w,w[::-1]):
            bits=sum(A.index(x)<<(2*i) for i,x in enumerate(word))
            for mask,val,b in r["terms"]:
                if bits&mask==val:result.add(b)
        return tuple(sorted(result))
    def moves(s):
        p=s[-4:]+s+s[:4]
        for i,x in enumerate(s):
            for b in read(p[i:i+9]):
                yield s[:i]+A[A.index(x)^(1<<b)]+s[i+1:]
    return moves

def check(n,r,cap=60000):
    moves=decoder(r)
    g=(n-4)//2
    z=lambda w:rotate(w.ljust(n,"0"))
    single={z(w.strip("0")) for a in r["trace"] for w in (a,a[::-1])}
    assert len(single)==8
    for s in single:
        t,=moves(s)
        assert rotate(t) in single
    start=z("21"+"0"*g+"12")
    q=deque([start]);seen={start}
    prev={};deg=Counter();graph={}
    while q:
        s=q.popleft()
        options=[rotate(t) for t in moves(s)]
        graph[s]=options
        if not options:deg["dead"]+=1
        for t in options:
            prev.setdefault(t,[]).append(s)
            if t not in seen:
                seen.add(t);q.append(t)
                if len(seen)>cap:
                    return [r["id"],n,g,cap,"cap",deg["dead"],"","",""]
    # Every state must be able to reach a closed travelling pulse.
    back={s:0 for s in single&seen}
    q=deque(back)
    while q:
        t=q.popleft()
        for s in prev.get(t,[]):
            if s not in back:
                back[s]=back[t]+1;q.append(s)
    # Can a scheduler avoid it indefinitely?
    live=seen-single
    count={s:sum(t in live for t in graph[s]) for s in live}
    q=deque(s for s in live if not count[s])
    while q:
        t=q.popleft();live.remove(t)
        for s in prev.get(t,[]):
            if s in live:
                count[s]-=1
                if count[s]==0:q.append(s)
    assert single<=seen and start not in single
    return [r["id"],n,g,len(seen),"full",deg["dead"],len(seen)-len(back),int(start in live),max(back.values(),default=-1)]

if __name__=="__main__":
    with (HERE/"sizes.csv").open("w",newline="") as f:
        out=csv.writer(f,lineterminator="\n")
        out.writerow(["id","n","gap","states","status","dead","cannotReachSingle","avoidable","maxShortest"])
        for n in [*range(11,21),24,31,64]:
            for i in [12,19]:
                data=check(n,RULES[i-1])
                print(data,flush=True)
                out.writerow(data)
