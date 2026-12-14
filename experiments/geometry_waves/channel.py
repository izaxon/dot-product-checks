"""Two disconnected wave domains linked only by local springs between rungs."""
from pathlib import Path
import json,sys
import numpy as np
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'interaction'))
from model import G, packet, step, window
K=4.
def diff(a):return a-np.roll(a,-1,-1)
def div(a):return a-np.roll(a,1,-1)

def rhs(state,bonds,k,mu):
    z,q,p,u,v=state # q = rungs, u = duplicated rail edges
    f=np.tanh(q)
    b=np.tanh(u)
    dz=diff(z)*bonds
    Lz=div((1-.5*b)*dz)-f*z
    return (-1j*Lz,2*p,2*(G*(1-f*f)*abs(z)**2-mu**2*q-div(k*diff(q))),
            2*v,2*(.25*G*(1-b*b)*abs(dz)**2-u))

def energy(state,bonds,k,mu):
    z,q,p,u,v=state
    wave=(2-np.tanh(q))*abs(z)**2+(1-.5*np.tanh(u))*abs(diff(z)*bonds)**2
    elastic=mu**2*q*q+p*p+k*diff(q)**2+2*(u*u+v*v)
    return (wave+elastic/(2*G)).sum(-1)

def onset(s,threshold):
    ix=np.flatnonzero(s>=threshold)
    return int(ix[0])/8 if len(ix) else None

def run(sub=24,n=192,mu=1.,cut=False,frames=192):
    # A and B centers are mirror images about the broken bond between -1 and 0.
    ds=[11,15,19,23,31,39,47,63]
    origin=n//2
    pos=np.arange(n)-origin
    bonds=np.ones(n)
    bonds[[origin-1,n-1]]=0
    k=K*(bonds if cut else np.ones(n))
    w=packet(n,3)
    a=np.stack([np.roll(w,origin-(d+1)//2) for d in ds])
    b=a[:,::-1]
    z=np.stack([a+b,b,a]).astype(complex)
    s=(z,)+tuple(np.zeros(z.shape) for _ in range(4))
    E0=energy(s,bonds,k,mu)
    history=[]
    drift=leak=mirror=0.
    for j in range(frames+1):
        if j:
            for _ in range(sub):s=step(rhs,s,.125/sub,bonds,k,mu)
        P=abs(s[0])**2
        drift=max(drift,abs(energy(s,bonds,k,mu)-E0).max())
        leak=max(leak,abs(P[...,origin:].sum(-1)-np.array([[1],[1],[0]])).max(),
                 abs(P[1,:,:origin]).max(),abs(P[2,:,origin:]).max())
        mirror=max(mirror,abs(P[0]-P[0,:,::-1]).max(),abs(P[1]-P[2,:,::-1]).max())
        history.append((P[:2,:,origin:],s[1][:2,:,origin:]))
    P,Q=(np.array(t) for t in zip(*history))
    tv=.5*abs(P[:,0]-P[:,1]).sum(-1)
    shift=(P[:,1]-P[:,0])@np.arange(origin)
    obj=dict(n=n,mu=mu,sub=sub,cut=cut,drift=float(drift),normError=float(leak),
             symmetry=float(mirror),cases=[])
    for j,d in enumerate(ds):
        c=d//2
        pulse=Q[:,0,j,c]-Q[:,1,j,c]
        core=abs(P[:,0,j,c-3:c+4]-P[:,1,j,c-3:c+4]).sum(-1)
        win=np.lib.stride_tricks.sliding_window_view(P[:,0,j],7,axis=-1).sum(-1).max(-1)
        info=dict(distance=d,tv=tv[:,j].tolist(),shift=shift[:,j].tolist(),
                  pulse=pulse.tolist(),core=core.tolist(),m7=win.tolist(),
                  arrival=[onset(abs(pulse),h) for h in (1e-5,1e-4,.001,.01)],
                  detected=[onset(core,h) for h in (1e-5,1e-4,.001,.01)])
        if d in (15,31,47) and n==192 and sub==24 and not cut and mu==1:
            stop=c+16
            info.update(waves=P[:,:2,j,:stop].round(8).tolist(),geo=Q[:,:2,j,:stop].round(7).tolist())
        obj['cases'].append(info)
        print(d,info['arrival'],info['detected'],np.round(shift[[64,96,128,160,192],j],5),
            np.round(tv[[96,160,192],j],4),round(min(win),3))
    print('drift, norm, mirror',drift,leak,mirror)
    return obj

if __name__=='__main__':
    sub,n,mu,cut=map(int,sys.argv[1:])
    data=run(sub,n,mu,bool(cut))
    (root/f'channel-{sub}-{n}-{mu}-{cut}.json').write_text(json.dumps(data,separators=(',',':'),allow_nan=False))
