"""Exploratory second synthesis: reuse the same outer-bit tests at a turn
and in free flight. Fit only on the 24-site ring. No runtime phase input."""
from verify import HERE,RULE,ALPHA,events,explore,analyse,singles,SIZES,one_sided
from itertools import product, permutations, combinations
import json

def bits(w):
    return int("".join(format(ALPHA.index(c),"02b") for c in w),2)
def shape(mask,val):
    return "".join(str((val>>i)&1) if mask>>i&1 else "-" for i in reversed(range(18)))
def contexts(st):
    return {s[i:i+9] for v in st for s in (v+v,v[::-1]+v[::-1]) for i in range(len(v))}

def cover(group,neg):
    # Enumerate orientations, then project onto the positions identical
    # across all positives. Any weaker test still accepts that group.
    candidates=set()
    a=bits(group[0])
    for words in product(*[(w,w[::-1]) for w in group[1:]]):
        mask=(1<<18)-1
        for w in words:mask&=~(a^bits(w))
        if not all((a^b)&mask for b in neg):continue
        # Find a short safe conjunction among these bit positions.
        pos=[1<<i for i in range(18) if mask>>i&1]
        bad={mask&(a^b) for b in neg}
        for size in range(1,len(pos)+1):
            good=[sum(c) for c in combinations(pos,size) if all(sum(c)&v for v in bad)]
            if good:
                candidates.update((m,m&a) for m in good)
                break
    return sorted(candidates,key=lambda x:(x[0].bit_count(),x))

def train(n=24):
    g,_,goal,contact=explore(n,RULE)
    q=[contact];turn=set()
    while q:
        s=q.pop()
        if s==goal or s in turn:continue
        turn.add(s)
        q.extend(t for t,k,f in g[s])
    travel=set(g)-turn
    moving={k for s in travel for t,k,f in g[s]}
    solo={w.ljust(n,"0") for w in ("210","X10","X11","X21")}
    solo_keys=sorted({k for w in solo for t,k,i in events(w,RULE) if RULE["table"][k]==1})
    base=contexts(travel|solo|{"0"*n})
    found=[]
    for order in permutations(range(4)):
        s="2112".ljust(n,"0")
        turns=set();keys=set()
        for i in order:
            turns.add(s)
            w=(s[-4:]+s+s[:4])[i:i+9]
            keys.add(min(w,w[::-1]))
            s=s[:i]+str(3-int(s[i]))+s[i+1:]
        tab={k:RULE["table"][k] for k in moving}|{k:1 for k in keys}
        samples=base|contexts(turns)
        neg={bits(w) for w in samples if tab.get(min(w,w[::-1]))!=1}
        groups=[[k] for k in solo_keys]
        for k in sorted(keys):
            available=[x for x in groups if cover([x[0],k],neg)]
            if not available:break
            available[0].append(k)
        else:
            if min(map(len,groups))<2:continue
            parts=[p for x in groups for p in ([x] if cover(x,neg) else [[x[0],k] for k in x[1:]])]
            masks=[cover(x,neg)[0] for x in parts]
            def match(k):
                return any(bits(w)&m==v for m,v in masks for w in (k,k[::-1]))
            exact={k:b for k,b in sorted(tab.items()) if not match(k)}
            assert not keys & exact.keys() and not set(solo_keys)&exact.keys()
            found.append(dict(order=order,groups=parts,
                masks=[shape(m,v) for m,v in masks],exact=exact))
    return found

if __name__=="__main__":
    solutions=train()
    print(len(solutions))
    for x in solutions:print(x["order"],x["groups"],x["masks"],len(x["exact"]))
    if solutions:(HERE/"shared.json").write_text(json.dumps(solutions[0],indent=2)+"\n")
