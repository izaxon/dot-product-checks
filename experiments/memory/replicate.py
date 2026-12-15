"""Prospective test. Record each history forward, before selecting or applying F."""
from observe import np,sys,json,Path,root,step,ch,K,forward,overlap
from form import start,window
from forecast import evaluate,errors

def record(first,sub,path):
    seeds=np.arange(first,first+64)
    z=start(32,seeds)[0]
    state=(z,)+tuple(np.zeros(z.shape) for _ in range(4))
    obs=[]
    low=np.ones(len(z))
    for i in range(1,600*sub+1):
        state=step(ch.rhs,state,.5/sub,1,K,1)
        if i>=560*sub and i%sub==0:
            P=abs(state[0])**2
            low=np.minimum(low,window(P).max(-1))
        if i>=588*sub and i%(sub//4)==0:
            C=overlap(state)
            obs.append(np.stack([C.real,C.imag],axis=-1))
    r=abs(P@np.exp(2j*np.pi*np.arange(32)/32))
    use=(low>=.5)&(r>=.35)
    print(first,sub,seeds[use],flush=True)
    y=tuple(a[use] for a in state)
    T,w,d=forward(y,sub) if use.any() else (np.empty((0,5,2)),0.,0.)
    np.savez(path/f'new{first}-{sub}.npz',seeds=seeds[use],low=low,r=r,
             obs=np.stack(obs[::-1],axis=1)[use],targets=T,work=w,drift=d)

if __name__=='__main__':
    record(int(sys.argv[1]),int(sys.argv[2]),Path(sys.argv[3]))
