"""26E: 64 nodes in the unreduced R equation. Reuse 25Z as positive controls."""
from measure import *
def cases():
    for g in json.loads((here.parent/'spectralgap'/'graphs.json').read_text()):
        if g['degree']!=3:continue
        seed=g['seed']
        angles=.01*np.random.default_rng(seed).normal(size=32)
        original=np.r_[angles,angles+np.pi]
        shuffled=np.random.default_rng(seed+300000).permutation(original)
        independent=np.random.default_rng(seed+400000).uniform(0,2*np.pi,64)
        pair=g['edges']+[[i+32,j+32] for i,j in g['edges']]+[[i,i+32] for i in range(32)]
        rng=np.random.default_rng(seed+500000)
        while True:
            G=nx.random_regular_graph(4,64,seed=int(rng.integers(2**31)))
            if nx.is_connected(G):break
        for kind,edges in [('double',pair),('random',sorted(sorted(e) for e in G.edges()))]:
            for mode,theta in [('ordered',original),('shuffled',shuffled),('iid',independent)]:
                yield dict(seed=seed,kind=kind,mode=mode,theta=theta.tolist(),edges=edges)
def prepare():
    data=list(cases())
    (here/'abgraphs.json').write_text(json.dumps(data,separators=(',',':'))+'\n')
    with (here/'abjobs.txt').open('w') as f:
        for i,g in enumerate(data):
            print(i,128,*g['theta'],*(v for e in g['edges'] for v in e),file=f)
def analyze(matched=False):
    prefix="match" if matched else "ab"
    rows=[]
    for index,g in enumerate(json.loads((here/(prefix+'graphs.json')).read_text())):
        G=nx.Graph(g['edges'])
        assert len(G)==64 and nx.is_connected(G) and set(dict(G.degree).values())=={4}
        i,j=np.array(g['edges']).T
        for tag in ('fx' if matched else 'fcx'):
            z=np.fromfile(here/f'{prefix}{index}{tag}.bin',dtype=np.complex128).reshape(801,64)
            assert np.max(abs(z[0]-np.exp(1j*np.array(g['theta']))/8))<1e-14
            s=abs(z[:,i]-z[:,j])**2
            w,q=weights(s)
            E=(w*s+q*q/24).sum(axis=1)
            p=abs(z)**2
            peak=np.sort(p,axis=1)[:,-14:].sum(axis=1)
            rows.append(dict(id=index,seed=g['seed'],kind=g['kind'],mode=g['mode'],dt=dict(f=.005,c=.01,x=.0025)[tag],
                       peak=peak.max(),longest=run((peak>=.5)[:,None]).max(),initialEnergy=E[0],
                       energyError=np.max(abs(E-E[0]))/max(1,E[0]),normError=np.max(abs(p.sum(axis=1)-1)),
                       meanError=np.max(abs(z.mean(axis=1)-z[0].mean()))))
    save('matched.csv' if matched else 'ablation.csv',rows)
if __name__=='__main__':
    if 'prepare' in sys.argv:prepare()
    else:analyze()
