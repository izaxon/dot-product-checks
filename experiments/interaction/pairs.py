"""Spatially disjoint packets on an initially uniform network, and stationary controls."""
from model import *
ds=[8,9,10,12,14,16,20,24,30,40,48]
def solve(n,sub,kind,frames=100):
    z=packet(n,None if kind=='relaxed' else 3)
    u=pair(z,ds)
    u=np.concatenate((u,np.array([[z,0*z]])))
    q=eq(sources(u)) if kind=='relaxed' else None
    Z,Q,R=evolve(u,frames=frames,sub=sub,q=q)
    E=energy(Z,Q,R)
    P=abs(Z)**2
    X,r=center(P)
    X-=X[:1].copy()
    J=flux(Z,Q)
    F=.25*(J[:-1]+J[1:])*.5
    I=np.concatenate((np.zeros_like(J[:1]),F.cumsum(axis=0)))
    # Isolated packet in the last run. Translate or reflect by symmetry for packet B.
    out=dict(drift=float(np.ptp(E,axis=0).max()),norm=float(abs(P[:,:-1].sum(-1)-1).max()),
      solo=float(abs(X[:,-1,0]).max()),reflection=float(abs(X[:,:-1,0]+X[:,:-1,1]).max()),
      U=(at_rest(u[:-1])-2*at_rest(z[None,:])).tolist(),profile=z.tolist(),
      change=float(abs(P[:,-1,0]-z*z).max()),cases=[])
    for j,d in enumerate(ds):
        x=X[:,j,0]-X[:,-1,0]
        v=P[:,j,0]
        tv=.5*abs(v-P[:,-1,0]).sum(-1)
        # Within three sites of the original A center.
        local=abs(v-P[:,-1,0])[:,dist(n)<=3].sum(-1)
        def onset(th):
            a=np.flatnonzero(local>=th)
            return float(a[0]/4) if len(a) else None
        # Use squared intensity to downweight weak tails as a separate position diagnostic.
        core=center(v**2)[0]
        case=dict(d=d,x=x.tolist(),core=core.tolist(),flow=I[:,j,0].tolist(),
             m7=window(v).max(-1).tolist(),tv=tv.tolist(),local=local.tolist(),
             onset=[onset(t) for t in (1e-5,1e-4,.001,.01)],minR=float(r[:,j,0].min()))
        if n==96 and sub==48 and d in (8,10,12,16,24):
            ids=np.arange(-10,d+11)%n
            case.update(P=np.round(P[:,j][:,:,ids],7).tolist(),w=np.round(1-.5*np.tanh(Q[:,j][:,ids]),6).tolist(),
                alone=np.round(P[:,-1,0][:,ids],7).tolist())
        out['cases'].append(case)
    print(n,sub,kind,'drift',out['drift'],'solo',out['solo'],'minR',min(k['minR'] for k in out['cases']),flush=True)
    for k in out['cases']:
        print(k['d'],np.round([a[40] for a in (k['x'],k['core'],k['flow'])],5),k['onset'],round(k['m7'][40],3))
    return out
if __name__=='__main__':
    sub,n=map(int,sys.argv[1:3])
    cases={key:solve(n,sub,key) for key in ('flat','relaxed')}
    (root/f'pairs{n}-{sub}.json').write_text(json.dumps(cases,allow_nan=False,separators=(',',':')))
