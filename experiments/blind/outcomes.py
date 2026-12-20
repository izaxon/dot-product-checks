"""Exact absorption probabilities and example paths for rule 25 (post hoc)."""
from follow import RULES,HERE,decoder,rotate,A,deque,json
from fractions import Fraction as F

def solve(rows):
    # Sparse Gauss-Jordan elimination with four RHS and exact arithmetic.
    n=len(rows)
    for i in range(n):
        pivot=rows[i][i]
        rows[i]={k:v/pivot for k,v in rows[i].items() if v}
        for j,r in enumerate(rows):
            if i==j or not r.get(i):continue
            val=r[i]
            for k,v in rows[i].items():
                r[k]=r.get(k,0)-val*v
    for i,r in enumerate(rows):
        assert {k:v for k,v in r.items() if k<n and v}=={i:1}
    return [rows[0].get(i,0) for i in range(n,n+4)]

def main():
    rule=RULES[24]
    moves=decoder(rule)
    initial="0000210000120000"
    start=rotate(initial)
    terminal={}
    for i in range(2):
        for x in rule["trace"]:
            terminal[rotate((x[::-1] if i else x).ljust(16,"0"))]=i
    terminal["0"*16]=2
    terminal[rotate("22".ljust(16,"0"))]=3
    for t,kind in terminal.items():
        dest=list(map(rotate,moves(t)))
        assert (len(dest)==1 and terminal[dest[0]]==kind) if kind<2 else not dest
    # Retain shortest labelled paths even though the linear system uses rotations.
    q=deque([(initial,[])]);seen={start};graph={};samples={}
    while q:
        s,path=q.popleft()
        k=rotate(s)
        if k in terminal:
            samples.setdefault(terminal[k],path)
            continue
        graph[k]=[]
        for v in moves(s):
            t=rotate(v);graph[k].append(t)
            if t not in seen:
                (i,)=[i for i in range(16) if v[i]!=s[i]]
                b=(A.index(v[i])^A.index(s[i]))-1
                seen.add(t);q.append((v,path+[2*i+b]))
        assert graph[k]
    index={s:i for i,s in enumerate(graph)};n=len(index)
    rows=[]
    for s,a in graph.items():
        row={index[s]:F(len(a))}
        for t in a:
            j=index[t] if t in index else n+terminal[t]
            row[j]=row.get(j,0)+(-1 if j<n else 1)
        rows.append(row)
    probs=solve(rows)
    assert sum(probs)==1 and probs[0]==probs[1] and min(probs)>0
    data=dict(initial=initial,transient=n,rule=rule,
        cases=[dict(chance=str(p),percent=round(100*float(p),4),steps=samples[i]) for i,p in enumerate(probs)])
    print(data)
    (HERE/"outcomes.json").write_text(json.dumps(data,indent=2)+"\n")
if __name__=="__main__":main()
