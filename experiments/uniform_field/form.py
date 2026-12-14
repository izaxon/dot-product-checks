"""Keep the selection rule from #17. Form a separate series of 256 new starts."""
from pathlib import Path
import sys,json
import numpy as np
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'energy_center'))
from restore import restore,ch,start,step,window,G,K,F

def form(sub,first):
    seeds=np.arange(first,first+64)
    z=start(32,seeds)[0]
    state=(z,)+tuple(np.zeros(z.shape) for _ in range(4))
    E=ch.energy(state,1,K,1)
    low=np.ones(len(seeds))
    for t in range(600):
        for j in range(sub):
            state=step(ch.rhs,state,.5/sub,1,K,1)
        if t>=559:
            P=abs(state[0])**2
            low=np.minimum(low,window(P).max(-1))
    r=abs(P@np.exp(2j*np.pi*np.arange(32)/32))
    use=(low>=.5)&(r>=.35)
    drift=abs(ch.energy(state,1,K,1)-E).max()
    print(sub,first,seeds[use],drift,flush=True)
    return dict(seeds=seeds[use],low=low,r=r,drift=drift,**dict(zip('zqpuv',[a[use] for a in state])))

if __name__=='__main__':
    sub,first=map(int,sys.argv[1:3])
    data=restore(sub) if first==400 else form(sub,first)
    np.savez(Path(sys.argv[3])/f'formed-{first}-{sub}.npz',**data)
