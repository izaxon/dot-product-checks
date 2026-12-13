"""Previous 29-vertex graph. Compare equal-density, random-phase starts."""
from ladder import root,np,json
import sys
sys.path.insert(0,str(root.parent/'feedback'))
import model as old
if __name__=='__main__':
    seeds=list(range(100,116))
    g=np.repeat([0.,4.,12.],len(seeds))[:,None]
    x=old.init([0]*len(g))
    phi=np.array([np.random.default_rng(s).uniform(0,2*np.pi,old.n) for s in seeds])
    x=(np.exp(1j*np.tile(phi,(3,1)))/np.sqrt(old.n),*x[1:])
    y=old.integrate(x,g,frames=160,sub=50,spacing=.25)
    P=abs(y[0])**2
    eff=1/(P**2).sum(axis=-1)
    peak=P.max(axis=-1)
    prob=peak[80:].mean(axis=0).reshape(3,-1)
    output=dict(seeds=seeds,drift=float(abs(P.sum(axis=-1)-1).max()),cases=[])
    for j,k in enumerate([0,4,12]):
        E=eff[80:,j*len(seeds):(j+1)*len(seeds)]
        d=dict(g=k,meanPeak=prob[j].tolist(),effective=E.mean(axis=0).tolist(),
               medianPeak=float(np.median(prob[j])),medianEffective=float(np.median(E.mean(axis=0))),
               improved=int((prob[j]>prob[0]).sum()))
        output['cases'].append(d)
        print(k,d['medianPeak'],d['medianEffective'],d['improved'],output['drift'])
    (root/'shell.json').write_text(json.dumps(output,indent=2))
