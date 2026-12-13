"""Geometry and predictions from the reconstructed list. No original edges loaded."""
from itertools import combinations
import networkx as nx
import sys
from blind import ROOT,json,np
sys.path.insert(0,str(ROOT.parent/'network'))
from model import graph,bracket,run

def draw(A,L,F):
    # Cut out a vertex star. Map its cycle to a regular polygon.
    pole=int(A.sum(axis=1).argmax())
    cycle=[int(np.flatnonzero(A[pole])[0])]
    while len(cycle)<A[pole].sum():
        cycle.append(next(int(i) for i in np.flatnonzero(A[pole]*A[cycle[-1]]) if i not in cycle))
    inner=[i for i in range(len(A)) if i not in cycle+[pole]]
    angle=2*np.pi*np.arange(len(cycle))/len(cycle)
    z=np.zeros((len(A),2))
    z[cycle]=np.stack((np.cos(angle),np.sin(angle)),axis=1)
    z[inner]=np.linalg.solve(L[np.ix_(inner,inner)],A[np.ix_(inner,cycle)]@z[cycle])
    x=np.column_stack([z,-np.ones(len(A))])
    x[pole]=[0,0,1]
    def normal(y):return y/np.linalg.norm(y,axis=1)[:,None]
    x=normal(x)
    if np.linalg.det(x[F[0]])<0:x[:,0]*=-1
    # Improve visibility. Keep all oriented faces and increase log-volume.
    for _ in range(2200):
        d=np.linalg.det(x[F])
        assert d.min()>0
        g=np.zeros_like(x)
        for j in range(3):
            np.add.at(g,F[:,j],np.cross(x[F[:,(j+1)%3]],x[F[:,(j+2)%3]])/d[:,None])
        g-=(g*x).sum(axis=1)[:,None]*x
        if abs(g).max()<1.e-6:break
        step=.04
        while step>1e-14:
            y=normal(x+step*g)
            dy=np.linalg.det(y[F])
            if dy.min()>0 and np.log(dy).sum()>np.log(d).sum():break
            step*=.5
        if step<=1.e-14:break
        x=y
    # Check that the drawing covers the sphere once.
    a,b,c=x[F].transpose(1,0,2)
    total=2*np.arctan2(np.linalg.det(x[F]),1+(a*b+b*c+c*a).sum(axis=1)).sum()
    assert abs(total-4*np.pi)<1e-8
    print('min det',np.linalg.det(x[F]).min(), 'solid angle',total)
    return x

def main():
    recovered=json.loads((ROOT/'answer.json').read_text())['edges']
    A,L=graph(recovered)
    G=nx.from_numpy_array(A)
    assert nx.is_connected(G)
    n=len(A)
    links=[]
    for i in G:
        g=G.subgraph(G[i])
        assert nx.is_connected(g) and all(d==2 for j,d in g.degree())
        links.append(nx.cycle_basis(g)[0])
    assert max(map(len,nx.find_cliques(G)))==3
    T=bracket(A)
    F=np.array([(i,j,k) for i,j,k in np.argwhere(T==1) if i<min(j,k)])
    assert len(F)==np.trace(A@A@A)//6
    D=np.array(nx.floyd_warshall_numpy(G),int)
    chi=n-len(recovered)+len(F)
    K=6-A.sum(axis=1)
    assert K.sum()==6*chi
    coords=draw(A,L,F)
    _,prediction=run(A,L,T)
    out=dict(links=links,faces=F.tolist(),chi=chi,dimension=2,
             distances=D.tolist(),angleDefect60=K.tolist(),drawing=coords.tolist())
    print(n,len(recovered),len(F),chi,np.bincount(D[np.triu_indices(n,1)]),K.sum())
    (ROOT/'geometry.json').write_text(json.dumps(out,separators=(',',':')))
    (ROOT/'predicted.json').write_text(json.dumps(prediction,separators=(',',':')))

if __name__=='__main__':main()
