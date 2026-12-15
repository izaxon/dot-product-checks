"""Second reading from the same launches. Infer the missing constant by forward modelling."""
from edges import maps
from ring import np,sys,step,ch,K,norm,energy,overlap,SIGMA,ANGLE,T,save

def observe(q,sub,angle):
    seq=np.tile(np.arange(32),len(q)*2)
    theta=np.tile(np.repeat([angle,-angle],32),len(q))
    v=np.repeat(q,64,axis=0)
    out=[];maxe=maxm=0.
    for i in range(0,len(v),256):
        a=v[i:i+256]
        site=seq[i:i+256];phi=theta[i:i+256]
        z=np.zeros_like(a,dtype=complex)
        rows=np.arange(len(a))
        z[rows,site]=np.cos(phi)
        z[rows,(site+1)%32]=np.sin(phi)
        y=z,a,0*a,0*a,0*a
        h0=energy(y,1)
        samples=[]
        for j in range(7*sub):
            y=step(ch.rhs,y,T/sub,1,K,1)
            if j+1 in (sub,7*sub):
                samples.append(overlap(y).imag)
                maxe=max(maxe,abs(energy(y,1)-h0).max())
                maxm=max(maxm,abs(norm(y[0])-1).max())
        out.append(np.array(samples))
    return np.concatenate(out,axis=1).reshape(2,len(q),2,32),maxe,maxm

def infer(y,sub,angle):
    dif=(y[:,:,0]-y[:,:,1])/2
    D=np.roll(np.eye(32),-1,axis=0)-np.eye(32)
    R=np.linalg.pinv(D)
    initial=dif[0]@R.T/(T*np.sin(2*angle))
    inv=lambda x:np.arctanh(np.clip(x,-.95,.95))
    x=initial.copy()
    # Jointly refine the shape using early differences and the mean using the late trace.
    eps=.01
    paths=[]
    for _ in range(2):
        predictions=observe(inv(np.vstack([x-eps,x+eps])),sub,angle)[0]
        lo,hi=np.split((predictions[:,:,0]-predictions[:,:,1])/2,2,axis=1)
        response=(lo+hi)/2
        jac=(hi[1]-lo[1])/(2*eps)
        residual=dif-response
        correction=np.sum(jac*residual[1],axis=1)/np.sum(jac*jac,axis=1)
        x+=np.clip(correction,-.25,.25)[:,None]
        # Refresh the nonconstant part only once, without repeated fitting of noise.
        if not paths:x+=residual[0]@R.T/(T*np.sin(2*angle))
        paths.append(inv(x))
    return inv(initial),paths

def run(sub,angle,seed,n):
    q=maps(seed,n)
    obs,e,m=observe(q,sub,angle)
    obs[0]+=SIGMA*np.random.default_rng(413).standard_normal(obs[0].shape)
    obs[1]+=SIGMA*np.random.default_rng(414).standard_normal(obs[1].shape)
    a,paths=infer(obs,sub,angle)
    rms=lambda v:float(np.sqrt(np.mean(v**2)))
    out=dict(angle=angle,sub=sub,seed=seed,n=n,energy=e,norm=m,
             before=rms(a-q),errors=[rms(p-q) for p in paths],
             p95=float(np.quantile(abs(paths[-1]-q),.95)),
             shape=rms(q),true=q.tolist(),estimate=paths[-1].tolist())
    print({k:v for k,v in out.items() if k not in ['true','estimate']},flush=True)
    save('offset'+str(sub)+'-'+str(seed),out)

if __name__=='__main__':run(int(sys.argv[1]),ANGLE,int(sys.argv[2]),int(sys.argv[3]))
