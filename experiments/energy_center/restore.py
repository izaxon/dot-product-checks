"""Recreate the full states of the seven persistent packets from experiment 17."""
from pathlib import Path
import sys,json
import numpy as np
root=Path(__file__).resolve().parent
previous=root.parent/'free_fall'
sys.path.insert(0,str(previous))
import orientation as o
import channel as ch
from ladder import start,step,window
from orientation import K,G,F

def restore(sub):
    profiles=json.loads((previous/f'starts{sub}.json').read_text())['profiles']
    seeds=[r['seed'] for r in profiles]
    z=start(32,seeds)[0]
    state=(z,)+tuple(np.zeros(z.shape) for _ in range(4))
    E=ch.energy(state,1,K,1)
    for i in range(600*sub):
        state=step(ch.rhs,state,.5/sub,1,K,1)
    centers=window(abs(state[0])**2).argmax(-1)
    assert centers.tolist()==[r['center'] for r in profiles]
    index=(centers[:,None]+np.arange(-16,16))%32
    state=tuple(np.take_along_axis(a,index,axis=-1) for a in state)
    reference=np.array([np.array(r['real'])+1j*np.array(r['imag']) for r in profiles])
    error=float(abs(reference-state[0]).max())
    drift=float(abs(ch.energy(state,1,K,1)-E).max())
    assert error<1e-8
    print(sub,seeds,error,drift)
    return dict(seeds=seeds,error=error,drift=drift,**dict(zip('zqpuv',state)))

if __name__=='__main__':
    np.savez(sys.argv[2],**restore(int(sys.argv[1])))
