"""Post hoc spatial and symmetry stress test of the eight cubic bases."""
from test import np,step,weights,HERE,json,save,longest,a

def connected_sets(edges):
    adj=[set() for _ in range(32)]
    for i,j in edges:adj[i].add(j);adj[j].add(i)
    sets={(i,) for i in range(32)}
    for _ in range(6):
        sets={tuple(sorted(s+(j,))) for s in sets for j in set().union(*(adj[i] for i in s)).difference(s)}
    return np.array(sorted(sets))

def main():
    gs=[g for g in json.loads((HERE/"graphs.json").read_text()) if g["degree"]==3]
    starts=[];edges=[]
    for jitter in (False,True):
        for g in gs:
            u=a*np.exp(.01j*np.random.default_rng(g["seed"]).normal(size=32))
            v=-u*np.exp(.001j*np.random.default_rng(g["seed"]+100000).normal(size=32)) if jitter else -u
            offset=len(starts)*64
            starts.append(np.r_[u,v])
            for i,j in g["edges"]:
                edges.extend([(offset+i,offset+j),(offset+i+32,offset+j+32)])
            edges.extend((offset+j,offset+j+32) for j in range(32))
    x=np.array(starts).ravel()
    i,j=np.array(edges).T
    def rhs(z):
        u=z[i]-z[j]
        b=weights(abs(u)**2)[0]*u
        def add(t):return np.bincount(i,t,minlength=len(z))-np.bincount(j,t,minlength=len(z))
        return add(b.imag)-1j*add(b.real)
    def energy(x):
        s=abs(x[i]-x[j])**2
        w,q=weights(s)
        return np.bincount(i//64,w*s+q*q/24)
    H0=energy(x);err=0;norm=0;signals=[]
    for frame in range(801):
        if frame%200==0:print(frame,flush=True)
        s=abs(x.reshape(16,2,32))**2
        signals.append(s.sum(axis=1))
        err=max(err,np.max(abs(energy(x)-H0)/np.maximum(1,H0)))
        norm=max(norm,np.max(abs(s.sum(axis=(1,2))-1)))
        if frame<800:
            for _ in range(50):x=step(x,.01,rhs)
    print("errors",err,norm,flush=True)
    signals=np.array(signals)
    rows=[]
    for k,g in enumerate(gs):
        sets=connected_sets(g["edges"])
        for j in (k,k+8):
            seq=signals[:,j,:]
            local=np.array([v[sets].sum(axis=1).max() for v in seq])
            mask=np.zeros((len(sets),32))
            mask[np.arange(len(sets))[:,None],sets]=1
            keep=mask@seq.T>=.5
            duration=np.zeros(len(sets),int);fixed=0
            for t in range(801):
                duration=(duration+1)*keep[:,t]
                fixed=max(fixed,int(duration.max()))
            top=np.sort(seq,axis=1)[:,-7:].sum(axis=1)
            rows.append(dict(seed=g["seed"],jitter=0 if j==k else .001,sets=len(sets),peak=top.max(),
                unrestricted=longest(top>=.5),connected=longest(local>=.5),fixed=fixed,localPeak=local.max(),
                globalEnergyError=err,globalNormError=norm))
            print(g["seed"],j,rows[-1]["unrestricted"],rows[-1]["connected"],fixed)
    save("locality.csv",rows)
if __name__=="__main__":main()
