"""Exact lower bound on constraint ranks over the rationals using reduction
modulo 101. The upper bound follows from telescoping and constant densities."""
from follow import RULES,HERE
from itertools import product
from collections import Counter
import csv

def constraints(rule):
    clauses=[]
    for mask,value,b in rule["terms"]:
        # Existentially forget positions farther than two from the update.
        # Only one clause needs to fire, and all its tests are compatible.
        clauses.append(((mask>>4)&1023,(value>>4)&1023,b))
    for cells in product(range(4),repeat=5):
        a=sum(x<<(2*i) for i,x in enumerate(cells))
        d=sum(x<<(2*i) for i,x in enumerate(reversed(cells)))
        for b in (0,1):
            if not any(t==b and (a&m==v or d&m==v) for m,v,t in clauses):continue
            nxt=a^(1<<(4+b))
            row=Counter((nxt>>k)&63 for k in (0,2,4))
            row.subtract((a>>k)&63 for k in (0,2,4))
            yield {i:v%101 for i,v in row.items() if v}

def rank(rule):
    basis={}
    for row in constraints(rule):
        while row:
            i=min(row)
            if i not in basis:
                a=pow(row[i],-1,101)
                basis[i]={j:v*a%101 for j,v in row.items()}
                break
            c=row[i]
            for j,v in basis[i].items():
                row[j]=(row.get(j,0)-c*v)%101
                if not row[j]:del row[j]
        if len(basis)==48:break
    return len(basis)
if __name__=="__main__":
    results=[(r["id"],rank(r)) for r in RULES]
    print(Counter(k for i,k in results))
    with (HERE/"energy.csv").open("w",newline="") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(["id","rankMod101"]);w.writerows(results)
