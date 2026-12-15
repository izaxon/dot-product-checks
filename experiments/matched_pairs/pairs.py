"""Matched initial moments on the ring of experiment 19."""
from pathlib import Path
import sys,json
import numpy as np
root=Path(__file__).resolve().parent
prior=root.parent/'uniform_field'
sys.path.insert(0,str(prior))
from run import advance,current,right,weight,norm,energy,evolution,step,F

def overlap(y):
    z,q,p,u,v=y
    return 2*(weight(u)*z.conj()*right(z)).sum(-1)/norm(z)

def rate(y):
    z,q,p,u,v=y
    dz=evolution(y,np.array(1.))[0]
    dw=-(1-np.tanh(u)**2)*v
    return 2*(dw*z.conj()*right(z)+weight(u)*(dz.conj()*right(z)+z.conj()*right(dz))).sum(-1)/norm(z)

def wave(bent,n=32):
    j=np.arange(n)-n//2
    r=np.zeros(n)
    r[abs(j)<=2]=np.array([1.,3.,4.,3.,1.])/6
    z=r*np.exp(1j*np.pi*j**2/6)
    Z=np.stack([z,z.conj()])[:,None,:]
    q=np.arctanh(abs(Z)**2)*float(bent)
    return Z,q,0*q,0*q,0*q

def originals(folder,sub):
    records=[]
    for first in range(400,720,64):
        with np.load(folder/f'formed-{first}-{sub}.npz') as raw:
            records.append(dict(raw))
    def stack(k):return np.concatenate([r[k] for r in records])
    return stack('seeds').tolist(),tuple(stack(k) for k in 'zqpuv')

def reverse(state,index):
    return tuple(np.stack([a,-a if j==index else a]) for j,a in enumerate(state))

def curvature_gap(y):
    # For p reversal all other components coincide, including the first
    # derivative of z. Only the time derivative of tanh(q) enters delta z''.
    z,q,p,u,v=(b[0] for b in y)
    df=2*(1-np.tanh(q)**2)*(p-y[2][1])
    return 2j*(weight(u)*(right(df)-df)*z.conj()*right(z)).sum(-1)/norm(z)

def drive(s,f,mode):
    a=advance(s,f)
    if mode not in ('fixed','qOnly','uOnly'):return a
    return (a[0],*(v if mode==('qOnly' if i<=2 else 'uOnly') else 0*v
                   for i,v in enumerate(a[1:5],1)),*a[5:])

def crossing(y,mode,dt):
    # First 1% relative difference, interpolating consecutive samples.
    f=np.array([F,-F])[:,None,None,None]
    state=tuple(np.stack([b,b]) for b in y)+(0.,np.zeros((2,2,1)))
    last=0.
    for i in range(1,round(1.1/dt)+1):
        state=step(drive,state,dt,f,mode)
        A,B=(state[6][0,:,0]-state[6][1,:,0])/2
        value=2*abs(A-B)/(abs(A)+abs(B))
        if value>=.01:return (i-1+(.01-last)/(value-last))*dt
        last=value
    return None

def simulate(y,sub,field=F,mode='flat',duration=3):
    f=np.array([field,-field,0.])[:,None,None,None]
    m=norm(y[0])
    H=energy(y,1)
    C=overlap(y)
    B=rate(y)
    state=tuple(np.stack([b]*3) for b in y)+(0.,np.zeros((3,*m.shape)))
    dt=.1/sub
    drift=work=0.
    times=[];response=[];free=[]
    for i in range(round(10*duration*sub)+1):
        if i:state=step(drive,state,dt,f,mode)
        if i%sub and i not in (sub//10,sub//5,sub//2):continue
        z,q,p,u,v,t,X=state
        drift=max(drift,abs(norm(z)-m).max())
        work=max(work,abs(energy(state[:5],np.exp(1j*f*t))-H-f[...,0]*X).max())
        times.append(round(i*dt,6))
        response.append((X[0]-X[1])/(2*m))
        free.append(X[2]/m)
    return dict(times=times,field=field,D=C.real.tolist(),J=C.imag.tolist(),Ddot=B.real.tolist(),
                Jdot=B.imag.tolist(),H=H.tolist(),norm=drift,work=work,
                response=np.array(response).tolist(),free=np.array(free).tolist())

def run(sub,folder):
    seeds,y=originals(folder,96 if sub==40 else 48)
    data=dict(seeds=seeds,sub=sub)
    for name in ('bent','flat','fixed','qOnly','uOnly','v','p'):
        state=reverse(y,4 if name=='v' else 2) if name in ('p','v') else wave(name=='bent')
        result=simulate(state,sub,mode=name)
        if name in ('flat','bent','uOnly','qOnly'):result['crossing']=crossing(state,name,.02/sub)
        if name=='p':
            L=curvature_gap(state)
            result.update(Lreal=L.real.tolist(),Limag=L.imag.tolist())
        half=simulate(state,sub,F/2,name,duration=1)
        result['fieldCheck']=float(abs(2*np.array(half['response'])-np.array(result['response'][:len(half['times'])])).max())
        data[name]=result
        print(name,result['norm'],result['work'],result['fieldCheck'],flush=True)
    (root/f'pairs{sub}.json').write_text(json.dumps(data,separators=(',',':'),allow_nan=False))

if __name__=='__main__':run(int(sys.argv[1]),Path(sys.argv[2]))
