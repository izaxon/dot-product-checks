"""Dense signed rotations and two complementary standing waves."""
from ring import np,sys,readout,save,ANGLE,T,SIGMA,hidden

H=np.ones((1,1))
for _ in range(4):H=np.block([[H,H],[H,-H]])
L=np.eye(32)-.5*(np.roll(np.eye(32),1,0)+np.roll(np.eye(32),-1,0))
R=np.linalg.pinv(L)
scale=4*T*np.sin(ANGLE)*np.cos(ANGLE)

def experiment(sub,seed=2301,n=96):
    rng=np.random.default_rng(seed)
    q=hidden(rng.uniform(-.4,.4,(n,16)))
    full=rng.uniform(-.4,.4,(n,32))
    maxe=maxm=0.
    def sample(y,patterns,offset):
        nonlocal maxe,maxm
        js,e,m=readout(np.repeat(y,len(patterns),axis=0),np.tile(patterns,(len(y),1)),sub,offset)
        maxe=max(maxe,e);maxm=max(maxm,m)
        return js.reshape(len(y),-1)
    # Give a single-site rotation exactly the same injected intensity as 16 weak rotations.
    local_angle=np.arcsin(4*np.sin(ANGLE))
    obs=sample(q,H,1)
    single=sample(q,np.eye(16)*local_angle/ANGLE,1)
    pair=np.vstack([H,-H])
    wide=np.stack([sample(full,pair,offset) for offset in [0,1]],axis=1)
    def rms(x):return float(np.sqrt(np.mean(x*x)))
    out=dict(energy=maxe,norm=maxm,n=n,seed=seed,measurements=[],localAngle=local_angle)
    noises=[rng.standard_normal(x.shape) for x in (obs,single,wide)]
    f=np.tanh(full)
    for sigma in [0.,SIGMA/10,SIGMA,2*SIGMA,5*SIGMA]:
        j,s,w=[x+sigma*e for x,e in zip([obs,single,wide],noises)]
        inv=lambda x:np.arctanh(np.clip(x,-.95,.95))
        qhat=inv(j@H/scale)
        point=inv(s*16/(4*T*np.sin(local_angle)*np.cos(local_angle)))
        diff=(w[:,:,:16]-w[:,:,16:])/2
        lap=(diff@H/scale).transpose(0,2,1).reshape(n,32)
        centered=lap@R
        anchored=inv(centered-centered[:,0:1]+f[:,0:1])
        known_mean=inv(centered+f.mean(1,keepdims=True))
        row=dict(sigma=sigma,coded=rms(qhat-q[:,1::2]),local=rms(point-q[:,1::2]),
                 centered=rms(centered-(f-f.mean(1,keepdims=True))),mean=rms(known_mean-full),
                 anchor=rms(anchored-full),assumeZero=rms(inv(centered)-full))
        print(row,flush=True)
        if sigma==SIGMA:
            out['example']=dict(q=q[0,1::2].tolist(),qhat=qhat[0].tolist(),point=point[0].tolist(),
                                full=full[0].tolist(),anchored=anchored[0].tolist(),j=j[0].tolist())
        out['measurements'].append(row)
    save('dense'+str(sub),out)

if __name__=='__main__':experiment(int(sys.argv[1]))
