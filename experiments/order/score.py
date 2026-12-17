"""Paired, graph-level analysis of 25E. Standard library only."""
import csv
from math import comb,log2
from statistics import mean,median
from pathlib import Path
from collections import defaultdict

root=Path(__file__).parent
sizes=[128,256,512,1024]
seeds=range(250500,250524)
arms="ABCD"
fields="score mean b4 b8 squares retained writes".split()

def save(name,rows):
    with open(root/(name+".csv"),"w",encoding="utf-8",newline="") as file:
        w=csv.DictWriter(file,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

def analyse():
    data=defaultdict(list)
    summaries,phase,comparison,paired=[],[],[],[]
    med={}
    local,scale=True,True
    for n in sizes:
        with open(root/f"raw{n}.csv",encoding="utf-8") as file:
            rows=list(csv.DictReader(file))
        assert len(rows)==24*4*23
        for row in rows:
            r={k:float(v) for k,v in row.items() if k not in ["arm","seed"]}
            assert r["n"]==n and r["equal"]==r["kept"]+r["lost"]
            r["score"]=r["equal"]/(n//32)
            data[n,int(row["seed"]),row["arm"]].append(r)
        print(n,"max tries",max(int(r["tries"]) for r in rows))
        late={}
        for arm in arms:
            runs=[data[n,s,arm] for s in seeds]
            for s,run in zip(seeds,runs):
                assert [r["t"] for r in run]==[0,1,2,3,4,8,n,*range(2*n-15,2*n+1)]
                assert run[0]==data[n,s,"A"][0]
                if arm in "CD":
                    assert run[1]["score"]==int(arm=="C")
                late[arm,s]={k:mean(r[k] for r in run[-16:]) for k in fields}
                paired.append(dict(n=n,seed=s,arm=arm,**late[arm,s]))
            for i in range(8):
                selected=[r for run in runs for r in run[-16:] if r["t"]%8==i]
                assert len(selected)==48
                phase.append(dict(n=n,arm=arm,phase=i,**{k:mean(r[k] for r in selected) for k in fields}))
            vals=[late[arm,s] for s in seeds]
            med[n,arm]=median(r["mean"] for r in vals)
            bits=log2(comb(3*n,n//8))
            out=dict(n=n,arm=arm,restricted=bits-{"A":bits,"B":n//8,"C":3*n//32,"D":3*n//32}[arm],
                     first=mean(run[1]["score"] for run in runs),**{k:mean(r[k] for r in vals) for k in fields},
                     medianD=med[n,arm],endWrites=mean(run[-1]["writes"] for run in runs))
            summaries.append(out)
            print(arm,*[round(out[k],5) for k in ["first","score","medianD","b4","b8","squares","retained","endWrites","restricted"]])
        for a,b in ("CA","BA","CB","CD"):
            pair=[(late[a,s],late[b,s]) for s in seeds]
            diff=[x["score"]-y["score"] for x,y in pair]
            d=[x["mean"]/y["mean"]-1 for x,y in pair]
            balls=[x["b4"]/y["b4"]-1 for x,y in pair]
            count=sum(x>=.05 and y<=-.05 for x,y in zip(d,balls))
            pos=sum(x>0 for x in diff)
            comparison.append(dict(n=n,pair=a+b,gap=mean(diff),positive=pos,meanRelD=mean(d),
                                   meanRelB4=mean(balls),minRelD=min(d),maxRelD=max(d),both=count))
            print(a+b,round(mean(diff),5),pos,round(mean(d)*100,4),round(mean(balls)*100,4),count)
            if n>=512 and a+b=="CD":
                local &= mean(diff)>=.25 and pos>=20
            if n>=512 and a+b=="CA":
                scale &= count>=20
    slopes={a:log2(med[1024,a]/med[512,a]) for a in arms}
    print("slopes",slopes,"gap",slopes["C"]-slopes["A"])
    print("local",local,"geometry",scale and slopes["C"]-slopes["A"]>=.1)
    for name,rows in [("summary",summaries),("phase",phase),("comparison",comparison),("paired",paired)]:
        save(name,rows)

if __name__=="__main__":
    analyse()
