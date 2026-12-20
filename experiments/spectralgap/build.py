"""Offline overview. Drawing coordinates never reach a solver."""
from pathlib import Path
import networkx as nx
import csv,json
here=Path(__file__).parent
exp=here.parent
def read(p):return json.loads((exp/p).read_text())
def rows(f):
    with (here/f).open() as fp:return list(csv.DictReader(fp))
g=read("bridgefield/graphs.json")[1]
assert g["variant"]=="mixed" and g["seed"]==250801
pos=nx.spring_layout(nx.Graph(g["edges"]),seed=1,iterations=160,scale=175,center=(210,200))
xy=[[round(float(x),1) for x in pos[i]] for i in range(64)]
points=[]
for a,b,c in zip(rows("spectrum.csv"),rows("fine.csv"),rows("certificate.csv"),strict=True):
    assert a["seed"]==b["seed"]==c["seed"] and a["degree"]==b["degree"]==c["degree"]
    points.append([int(a["degree"]),int(a["seed"]),float(a["gap"]),float(b["peak"]),int(c["certified"])])
data=dict(points=points,crit=float(a["critical"]),xy=xy,edges=g["edges"],frames=read("bridgefield/frames.json"),
          rule=read("reflection/rule.json")["table"],
          terms=next(x["terms"] for x in read("conserve/frozen.json") if x["k"]=="P" and x["id"]==25))
page=(here/"page.html.in").read_text(encoding="utf-8").replace("RESULT_DATA",json.dumps(data,separators=(",",":")))
(here.parent.parent/"docs"/"energi-och-rum.html").write_text(page,encoding="utf-8",newline="\n")
