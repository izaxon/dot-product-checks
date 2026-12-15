"""Spatial differences from a separately prepared wave at either end of each link."""
from dense import np,sys,save,ANGLE,T,SIGMA
from ring import step,ch,K,norm,energy,overlap

def maps(seed,n):
    rng=np.random.default_rng(seed)
    rng.uniform(-.4,.4,(n,16))
    return rng.uniform(-.4,.4,(n,32))

def pair(q,site,theta,sub):
    z=np.zeros_like(q,dtype=complex)
    rows=np.arange(len(q))
    z[rows,site]=np.cos(theta)
    z[rows,(site+1)%32]=np.sin(theta)
    y=(z,q,0*q,0*q,0*q)
    h0=energy(y,1)
    for _ in range(sub):y=step(ch.rhs,y,T/sub,1,K,1)
    return overlap(y).imag,abs(energy(y,1)-h0).max(),abs(norm(y[0])-1).max()

def collect(q,sub,angle):
    seq=np.tile(np.arange(32),len(q)*2)
    theta=np.tile(np.repeat([angle,-angle],32),len(q))
    v=np.repeat(q,64,axis=0)
    out=[];maxe=maxm=0.
    for i in range(0,len(v),192):
        ix=slice(i,i+192)
        j,e,m=pair(v[ix],seq[ix],theta[ix],sub)
        out.append(j)
        maxe=max(e,maxe);maxm=max(m,maxm)
    return np.concatenate(out).reshape(len(q),2,32),maxe,maxm

def test(sub,n=96,seed=2301):
    q=maps(seed,n)
    D=np.roll(np.eye(32),-1,axis=0)-np.eye(32)
    R=np.linalg.pinv(D)
    f=np.tanh(q)
    records=[]
    for angle in [ANGLE,.002,.004]:
        js,e,m=collect(q,sub,angle)
        noise=np.random.default_rng(413).standard_normal(js.shape)
        def rms(x):return float(np.sqrt(np.mean(x*x)))
        inv=lambda x:np.arctanh(np.clip(x,-.95,.95))
        for sigma in [0.,1e-7,SIGMA,2*SIGMA,5*SIGMA]:
            y=js+sigma*noise
            g=(y[:,0]-y[:,1])/(2*T*np.sin(2*angle))
            centered=g@R.T
            anchored=inv(centered-centered[:,0:1]+f[:,0:1])
            row=dict(angle=angle,sigma=sigma,energy=e,norm=m,mean=rms(inv(centered+f.mean(1,keepdims=True))-q),
                     centered=rms(centered-(f-f.mean(1,keepdims=True))),assumeZero=rms(inv(centered)-q),
                     anchor=rms(anchored-q),p95=float(np.quantile(abs(anchored-q),.95)))
            print(angle,sigma,row['anchor'],row['assumeZero'],row['centered'],flush=True)
            row['example']=anchored[0].tolist()
            records.append(row)
    save('edges'+str(sub),records)
if __name__=='__main__':test(int(sys.argv[1]))
