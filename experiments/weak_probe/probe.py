"""One current sample, then optional compensation using fixed local rotations."""
import sys,json
from pathlib import Path
import numpy as np
from math import erf,sqrt
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root.parent/'memory'))
from blind import build
from observe import step,advance,energy,norm,overlap,F,ch,K

# Each rotation acts on one bright neighbour and one initially empty site.
# The same schedule is applied to both hypotheses, regardless of the observation.
schedules={'bare':[1,0,0],'undo':[1,-1,0],'echo':[1,-2,1]}
angles=np.r_[0.,np.logspace(-7,-1,25)]

def rotate(y,theta,sites):
    z=y[0].copy()
    a,b=z[...,sites-1],z[...,sites]
    c,s=np.cos(theta),np.sin(theta)
    z[...,sites-1]=c*a-s*b
    z[...,sites]=s*a+c*b
    return (z,*y[1:])

def distance(y):
    # Axis 0 is probe strength, row zero unperturbed.
    z,q,p,u,v=y
    c=(z[0].conj()*z).sum(-1)
    wave=np.sqrt(norm(z-z[0]*(c/abs(c))[...,None]))
    tv=.5*abs(abs(z)**2-abs(z[0])**2).sum(-1)
    geom=np.sqrt(sum(((a-a[0])**2).mean(-1) for a in (q,p,u,v)))
    return np.stack([wave,tv,geom],-1)

def assemble(zero,amplitudes):
    ys=[build(8 if zero else 5,float(a),zero) for a in amplitudes]
    return tuple(np.concatenate(b) for b in zip(*ys))

def run(zero=True,scheme='echo',theta=angles,amps=(.3,),h=.1,sub=40,local=False,coeff=None):
    base=assemble(zero,amps)
    dark=np.flatnonzero(base[0][0]==0)
    if local:dark=dark[:1]
    y=tuple(np.repeat(a[None],len(theta),axis=0) for a in base)
    m=norm(y[0]);E0=energy(y,1)
    work=np.zeros_like(E0);budget=np.zeros_like(E0)
    peak=distance(y)
    early=np.zeros_like(m);path=np.zeros_like(m)
    emax=nmax=0.
    dt=h/sub
    # Read once just before the first compensating rotation.
    factors=schedules[scheme] if coeff is None else coeff
    intervals=[sub]+[sub//(len(factors)-2)]*(len(factors)-2)
    assert sum(intervals)==2*sub and min(intervals)>=10
    for j,factor in enumerate(factors):
        before=energy(y,1)
        y=rotate(y,theta[:,None,None]*factor,dark)
        cost=energy(y,1)-before
        work+=cost
        budget+=abs(cost)
        peak=np.maximum(peak,distance(y))
        if j==len(intervals):break
        ring=(*y,0.,early)
        for i in range(intervals[j]):
            ring=step(advance,ring,dt,np.array(0.))
            y=ring[:5]
            early=ring[6]
            if i%(sub//10)==sub//10-1:
                peak=np.maximum(peak,distance(y))
        if j==0:J=overlap(y).imag
        nmax=max(nmax,abs(norm(y[0])-m).max())
        emax=max(emax,abs(energy(y,1)-E0-work).max())
    residual=distance(y)
    state=(*y,0.,np.zeros_like(m))
    count=round(1/dt)
    for i in range(count):
        state=step(advance,state,1/count,np.array(F))
        deltax=state[6]/m
        path=np.maximum(path,abs(deltax-deltax[0]))
    x=state[6]/m
    nmax=max(nmax,abs(norm(state[0])-m).max())
    emax=max(emax,abs(energy(state[:5],np.exp(1j*F*state[5]))-E0-work-F*state[6]).max())
    return dict(n=y[0].shape[-1],pairs=len(dark),coeff=list(factors),scheme=scheme,h=h,theta=theta.tolist(),
                amps=list(amps),J=J.tolist(),X=x.tolist(),residual=residual.tolist(),
                peak=peak.tolist(),after=distance(state[:5]).tolist(),
                early=(early/m).tolist(),path=path.tolist(),work=work.tolist(),budget=budget.tolist(),norm=nmax,balance=emax)

def accuracy(delta,sigma):return .5*(1+erf(abs(delta)/(2*sqrt(2)*sigma)))

def summary(r,sigma=1e-6):
    x=np.array(r['X']);j=np.array(r['J'])
    dx=abs(x-x[0]).max(-1);sep=abs(x[0,0]-x[0,1])
    i=next(i for i,row in enumerate(j) if accuracy(row[0]-row[1],sigma)>=.99)
    print(r['n'],r['scheme'],r['pairs'],'X0',x[0],'angle',r['theta'][i],'J',j[i],
          'accuracy',accuracy(j[i,0]-j[i,1],sigma),'dx/sep',dx[i]/sep,
          'peak',np.max(r['peak'][i],axis=0),'res',np.max(r['residual'][i],axis=0),
          'err',r['balance'],flush=True)

if __name__=='__main__':
    sub=int(sys.argv[1])
    out={}
    for zero in [True,False]:
        for name in [*schedules,'local']:
            r=run(zero,'echo' if name=='local' else name,sub=sub,local=name=='local')
            summary(r)
            out[str(r['n'])+name]=r
    (root/f'sweep{sub}.json').write_text(json.dumps(out,allow_nan=False,separators=(',',':')))
