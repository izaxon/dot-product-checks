"""26A-B. Match graphs before simulating the wave."""
from pathlib import Path
import numpy as np
import networkx as nx
import json
here=Path(__file__).parent
n=32
def gap(g):
    a=nx.to_numpy_array(g,nodelist=list(range(n)))
    return float(np.linalg.eigvalsh(np.diag(a.sum(axis=1))-a)[1])
def mixed(rng):
    deg=rng.permutation([2]*16+[4]*16)
    stubs=np.repeat(np.arange(n),deg)
    while True:
        e=rng.permutation(stubs).reshape(-1,2)
        if (e[:,0]==e[:,1]).any():continue
        g=nx.from_edgelist(e.tolist())
        if g.size()==48 and nx.is_connected(g):return g
def build():
    graphs=[]
    for seed in range(260001,260017):
        rng=np.random.default_rng(seed+100000)
        theta=np.random.default_rng(seed).uniform(0,2*np.pi,n).tolist()
        while True:
            c=nx.random_regular_graph(3,n,seed=int(rng.integers(2**31)))
            if nx.is_connected(c):break
        target=gap(c)
        m=min((mixed(rng) for _ in range(128)),key=lambda g:abs(gap(g)-target))
        for name,g in [('cubic',c),('mixed',m),('all',nx.complete_graph(n))]:
            if name=='all' and seed>260008:continue
            graphs.append(dict(seed=seed,kind=name,gap=gap(g),theta=theta,
                               edges=sorted(sorted(e) for e in g.edges())))
        print(seed,target,gap(m),flush=True)
    (here/'graphs.json').write_text(json.dumps(graphs,separators=(',',':'))+'\n')
def prepare():
    graphs=json.loads((here/'graphs.json').read_text())
    with (here/'jobs.txt').open('w') as f:
        for i,g in enumerate(graphs):
            print(i,len(g['edges']),*g['theta'],*(v for e in g['edges'] for v in e),file=f)
if __name__=='__main__':
    build()
    prepare()
