"""Shared file format, random inputs and independent snapshot checks for experiment 27."""
import numpy as np
import networkx as nx
import csv,sys,os,json,subprocess
from pathlib import Path
here=Path(__file__).resolve().parent
os.chdir(here)
sys.path.insert(0,str(here.parent/'bridgefield'))
from field import weights,step
work=Path('work')
work.mkdir(exist_ok=True)
def save(name,rows):
    with open(name,'w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        out.writeheader();out.writerows(rows)
def read(name):
    with open(name) as f:return list(csv.DictReader(f))
def gen(seed,n,stream):
    return np.random.default_rng([seed,n,stream])
def graph(seed,n):
    rng=gen(seed,n,0)
    while True:
        ed=np.sort(rng.permutation(np.repeat(np.arange(n),3)).reshape(-1,2),axis=1)
        if (ed[:,0]==ed[:,1]).any():continue
        g=nx.from_edgelist(ed.tolist())
        if g.size()==3*n//2 and nx.is_connected(g):return g
def initial(seed,n,mode='equal'):
    if mode=='sphere':
        rng=gen(seed,n,2)
        z=rng.normal(size=n)+1j*rng.normal(size=n)
        return z/np.linalg.norm(z)
    return np.exp(2j*np.pi*gen(seed,n,1 if mode=='equal' else 3).random(n))/np.sqrt(n)
def dump(name,G,z):
    p=work/(name+'.in')
    with p.open('w') as f:
        print(len(z),file=f)
        for a in z:print(a.real,a.imag,file=f)
        for e in sorted(sorted(e) for e in G.edges):print(*e,file=f)
    return p.as_posix()
def launch(label,jobs,threads=8,budget=0,linear=False,mixed=False):
    jobs=list(jobs)
    file=work/(label+'.jobs')
    with file.open('w') as f:
        for name,src,model,h,T,count,log in jobs:print((work/name).as_posix(),src,model,h,T/count,count,int(log),budget,file=f)
    exe=here/(('mixed' if mixed else 'dotwave' if linear else 'evolve')+('.exe' if os.name=='nt' else ''))
    with (work/(label+'.log')).open('w') as f:subprocess.run([str(exe),str(file),str(threads)],stdout=f,check=True)
    print(label,len(jobs),'completed',flush=True)
def data(name,n):
    dt=np.dtype([('z','<c16',(n,)),('neighbors','<i4',(n,3))])
    f=np.fromfile(work/(name+'.bin'),dtype=dt)
    rows=np.loadtxt(work/(name+'.txt'),ndmin=2)
    assert len(rows)==len(f) and np.isfinite(rows).all() and np.isfinite(f['z']).all()
    return f['z'].copy(),f['neighbors'].copy(),rows
def getG(adj):
    n=len(adj)
    assert np.all(adj>=0) and np.all(adj<n)
    G=nx.Graph()
    G.add_nodes_from(range(n))
    G.add_edges_from((i,int(j)) for i,row in enumerate(adj) for j in row)
    assert G.size()==3*n//2 and not nx.number_of_selfloops(G) and nx.is_connected(G)
    assert all(len(G[i])==3 and G[i].keys()==set(row) for i,row in enumerate(adj))
    return G
def eij(G):return np.array(sorted(sorted(p) for p in G.edges)).T
def edges(G):return set(tuple(sorted(e)) for e in G.edges)
def H(z,G):
    i,j=eij(G)
    s=abs(z[i]-z[j])**2
    w,q=weights(s)
    return (w*s+q*q/24).sum()
def rhs(z,G):
    i,j=eij(G)
    u=z[i]-z[j]
    v=weights(abs(u)**2)[0]*u
    out=np.zeros_like(z)
    np.add.at(out,i,-1j*v);np.add.at(out,j,1j*v)
    return out
def eventlog(name):
    p=work/(name+'.events')
    if not p.stat().st_size:return np.zeros((0,8))
    return np.loadtxt(p,ndmin=2)
def invariant(rows):
    assert np.max(rows[:,3:6])<1e-5 and np.max(rows[:,6])<1e-9 and np.max(rows[:,7])<1e-10
    return dict(events=int(rows[-1,1]),steps=int(rows[-1,2]),errH=max(rows[:,3]),errM=max(rows[:,4]),
                errSum=max(rows[:,5]),jump=max(rows[:,6]),slopeDiff=max(rows[:,7]),
                ties=int(rows[-1,8]),returns=int(rows[-1,9]))
