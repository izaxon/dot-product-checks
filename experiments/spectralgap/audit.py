"""Cross-check saved 25X-Z outputs without repeating the integrations."""
import csv,json
from statistics import median
from pathlib import Path
import networkx as nx
here=Path(__file__).parent
bridge=here.parent/"bridgefield"
def rows(name,folder=here):
    with (folder/(name+".csv")).open() as f:
        return [{k:float(v) if v and k not in ("variant","model") else v
                 for k,v in row.items()} for row in csv.DictReader(f)]
def stats(rs,key):
    vs=[r[key] for r in rs]
    return (min(vs),median(vs),max(vs))

xs=json.loads((bridge/"graphs.json").read_text())
assert len(xs)==16 and sum(g["starts"] for g in xs)==3200
for g in xs:
    G=nx.Graph(g["edges"])
    assert len(G)==64 and nx.is_connected(G) and min(dict(G.degree).values())>=3
    assert not any(nx.triangles(G).values()) and g["opens"]==0 and g["minDelta"]>=1
keys={(g["seed"],g["variant"]) for g in xs}
ps=rows("probes",bridge)
assert len(ps)==len(keys)==16 and {(p["seed"],p["variant"]) for p in ps}==keys
for p in ps:
    assert p["wrongAdj"]==p["wrongDistance"]==0 and p["blockError"]<1e-5
    assert p["constructive"]>.998 and p["destructive"]<-.998 and p["linearLimit"]<1e-9
for key in ["blockError","scalarError","scalarZero","constructive","destructive","linearLimit"]:
    print(key,stats(ps,key))
for dt in (.01,.005):
    for model in ("R","L"):
        rs=[x for x in rows("field",bridge) if x["model"]==model and x["dt"]==dt]
        assert len(rs)==16 and {(x["seed"],x["variant"]) for x in rs}==keys
        assert all(max(x["energyError"],x["normError"])<1e-5 and x["peak"]<.5 and not x["passed"] for x in rs)
        print(model,dt,stats(rs,"peak")[2],stats(rs,"cycleFraction")[1])
fine,coarse,spec,cert=map(rows,["fine","coarse","spectrum","certificate"])
gs=json.loads((here/"graphs.json").read_text())
assert len(fine)==32 and len({(x["seed"],x["degree"]) for x in fine})==32
for f,c,s,r,g in zip(fine,coarse,spec,cert,gs,strict=True):
    assert len({(x["seed"],x["degree"]) for x in [f,c,s,r,g]})==1
    G=nx.Graph(g["edges"])
    assert nx.is_connected(G) and len(G)==32 and set(dict(G.degree).values())=={g["degree"]}
    assert f["dt"]==.005 and c["dt"]==.01
    assert (f["run"]>=161)==(c["run"]>=161)
    if f["degree"]==2:assert (f["ring"]>=161)==(c["ring"]>=161)
    assert s["projectionError"]<1e-3 and bool(s["unstable"])==(s["gap"]<s["critical"])
    assert bool(r["certified"])==(g["degree"]>=4)
    if r["certified"]:
        assert r["initialDbound"]<1/256 and r["initialExcessBound"]<r["barrier"]
        assert f["maxD"]<1/256 and f["peak"]<.31 and s["gap"]>=r["gapLower"]
for d in (2,3,4,6):
    rs=[x for x in fine if x["degree"]==d]
    sub=[x for x in spec if x["degree"]==d]
    print(d,stats(sub,"gap"),stats(rs,"peak"),sum(x["run"]>=161 for x in rs),
          sum(x["ring"]>=161 for x in rs) if d==2 else "-",sum(x["certified"] for x in sub))
    if d>=4:print("minimum margin",min(x["barrier"]-x["initialExcessBound"] for x in cert if x["degree"]==d))
for rs in [fine,coarse]:
    print(rs[0]["dt"],stats(rs,"energyError")[2],stats(rs,"normError")[2])
    assert max(max(x["normError"],x["energyError"]) for x in rs)<1e-6
loc=rows("locality")
assert len(loc)==len({(x["seed"],x["jitter"]) for x in loc})==16
for r in loc:
    assert r["fixed"]<=r["connected"]<=r["unrestricted"] and r["localPeak"]<=r["peak"]+1e-12
    if not r["jitter"]:
        other=next(x for x in coarse if x["degree"]==3 and x["seed"]==r["seed"])
        assert r["unrestricted"]==other["run"] and abs(r["peak"]-other["peak"])<1e-5
for j in (0,.001):
    print("fixed",j,[int(r["seed"]) for r in loc if r["jitter"]==j and r["fixed"]>=161])
