"""Sample unforced D,J histories and compute independent forward targets."""
from pathlib import Path
import sys,json
import numpy as np
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'matched_pairs'))
from pairs import originals,overlap,step,advance,energy,norm,evolution,F
from form import ch,K

horizons=[.25,.5,1.,2.,3.]

def history(y,sub):
    # Reconstruct the unforced interval [282,300]. No future drive in this interval.
    save=[];samples=[];h=.5/sub
    for i in range(36*sub+1):
        if i: y=step(ch.rhs,y,-h,1,K,1)
        if i%(sub//4)==0:
            C=overlap(y)
            samples.append(np.stack([C.real,C.imag],axis=-1))
        if i%sub==0 and i<=24*sub:save.append(y)
    return np.array(samples),[np.stack(x) for x in zip(*save)]

def forward(y,sub):
    f=np.array([F,-F,0.])[:,None,None]
    m=norm(y[0])
    H=energy(y,1)
    state=tuple(np.stack([b]*3) for b in y)+(0.,np.zeros((3,len(m))))
    work=drift=0.
    X=[]
    for i in range(1,6*sub+1):
        state=step(advance,state,.5/sub,f)
        if i in [round(t*2*sub) for t in horizons]:
            t,x=state[5:]
            drift=max(drift,abs(norm(state[0])-m).max())
            work=max(work,abs(energy(state[:5],np.exp(1j*f*t))-H-f[...,0]*x).max())
            X.append(np.stack([x[2],(x[0]-x[1])/2],axis=-1)/m[:,None])
    return np.stack(X,axis=1),work,drift

def simulate(folder,sub,out):
    seeds,y=originals(folder,sub)
    obs,states=history(y,sub)
    # Round-trip the longest history to bound backward integration error.
    start=tuple(a[-1] for a in states)
    for _ in range(24*sub):start=step(ch.rhs,start,.5/sub,1,K,1)
    err=max(abs(a-b).max() for a,b in zip(start,y))
    # Fit and tune on earlier seed groups only. Final ten seeds evaluated at 300.
    rows=[(i,j) for i in range(25) for j in range(20)]+[(0,j) for j in range(20,30)]
    hist=np.array([obs[i*4:i*4+49,j] for i,j in rows])
    targets=[]
    work=drift=0.
    for block in np.array_split(rows,6):
        result,w,d=forward(tuple(a[block[:,0],block[:,1]] for a in states),sub)
        work=max(work,w);drift=max(drift,d)
        targets.append(result)
    print(sub,seeds,'work, norm, roundtrip',work,drift,err,flush=True)
    np.savez(out,seeds=seeds,rows=rows,obs=hist,targets=np.concatenate(targets),
             work=work,drift=drift,roundtrip=err)

if __name__=='__main__':simulate(Path(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
