"""Exploratory extension. Six flips, connected lit subgraph only."""
from search import HERE, key, change, successors, meet, json
from collections import Counter

def find(r):
    start="0"*9+"21"+"0"*10
    target=start[-1]+start[:-1]
    result=[]
    def visit(s,table,left,trace):
        if not left:
            assert s==target
            rule=dict(sorted((k,v) for k,v in table.items() if v is not None))
            result.append(dict(r=r,trace=[w[6:12] for w in trace],table=rule,
                               meeting=meet(r,rule)))
            return
        keys=[key(s,i,r) for i in range(len(s))]
        count=Counter(keys)
        for i,k in enumerate(keys):
            if count[k]>1 or table.get(k,0) is None:
                continue
            for b in range(2):
                t=change(s,i,b)
                if "X" in t or t in trace:
                    continue
                # On 0--1--2, each allowed flip changes the length by one.
                if sum(abs(int(a)-int(c)) for a,c in zip(t,target))>left-1:
                    continue
                update=table.copy()
                if all(update.setdefault(w,b if i==j else None)==(b if i==j else None)
                       for j,w in enumerate(keys)):
                    visit(t,update,left-1,trace+[t])
    visit(start,{"0"*(2*r+1):None},6,[start])
    return result

def check(rule,n):
    r,table=rule["r"],rule["table"]
    for d in (1,-1):
        s=("21" if d==1 else "12")+"0"*(n-2)
        for _ in range(n):
            target=s[-d:]+s[:-d]
            for j in range(6):
                opts=list(successors(s,r,table))
                if len(opts)!=1 or "X" in opts[0]:
                    return False
                s=opts[0]
            if s!=target:
                return False
    return True

if __name__=="__main__":
    data=[]
    for r in (1,2,3):
        rules=find(r)
        print("radius",r,len(rules))
        for rule in rules:
            rule["failedLengths"]=[n for n in range(6,33) if not check(rule,n)]
            print(rule)
        data+=rules
    (HERE/"detour.json").write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
