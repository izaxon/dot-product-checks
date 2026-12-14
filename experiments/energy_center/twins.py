"""Paired releases. Compare three first moments and a local flux prediction."""
from restore import root,sys,json,np,o,step,G,F

def split(a):
    return sum((a[i]+np.roll(a[i],1,axis))/2 for i,axis in enumerate((-1,-2)))

def density(state):
    z,q,p,u,v=state
    P=abs(z)**2
    W=(2-np.tanh(q))*P+split((1-.5*np.tanh(u))*abs(o.edges(z))**2)
    B=(p*p+o.K*split(o.edges(q)**2))/(2*G)+split((u*u+v*v)/G)
    return P,W+B

def release(n,field):
    c=n//2
    x=np.arange(n)-c
    z=np.zeros((2,5,n,n),complex)
    z[:,:4,c-2:c+3,c-2:c+3]=o.patterns()[1:]
    X=np.sign(x)*np.minimum(abs(x),c-abs(x))
    q=np.arctanh(np.ones_like(z.real)*field*np.array([1,-1])[:,None,None,None]*X)
    u=0*o.edges(q)
    return x,(z,q,0*q,u,0*u)

def paired(a):return .5*(a[0]-a[1])
def total(a):return a.sum((-2,-1))
def right(a):return np.roll(a,-1,-1)

def predict(state,field):
    # At rest, differentiate the sum of currents in the original (nonrotating) frame.
    z,q,p,u,v=state
    z=z.real
    def A(y):return o.divergence(o.edges(y))+(2-np.tanh(q))*y
    h=A(z)
    dd=-A(h)
    qdd=2*o.model(state,True)[2]
    wave=(h-right(h))*(h+right(h))+(z-right(z))*(dd+right(dd))
    net=o.K/(2*G)*(q-right(q))*(qdd+right(qdd))
    def signal(a):
        s=paired(total(a))/field
        return s[:-1]-s[-1]
    return signal(wave),signal(net)

def simulate(sub,n=49,field=F):
    x,y=release(n,field)
    E=o.H(y)
    e=E[0,:-1]-E[0,-1]
    a,b=predict(y,field)
    early=[]
    trace=[]
    norm=drift=edge=0.
    dt=.1/sub
    for i in range(30*sub+1):
        if i:y=step(o.model,y,dt,True)
        if i not in (1,2) and i%sub:continue
        P,H=density(y)
        np.testing.assert_allclose(total(H),o.H(y),atol=2e-13,rtol=0)
        norm=max(norm,abs(total(P)[:,:4]-1).max())
        drift=max(drift,abs(total(H)-E).max())
        edge=max(edge,P[...,[0,-1]].max())
        def center(w):return total(paired(w)*x)
        m=center(H)
        values=np.stack([center(P)[:-1],(m[:-1]-m[-1])/e,m[:-1]/E[0,:-1]])
        if i==0:initial=values
        shift=values-initial
        if i in (1,2):early.append(2*shift/(i*dt)**2/field)
        if i%sub==0:trace.append(shift)
    acc=(4*early[0]-early[1])/3
    print(sub,'acc/F',acc,'wave,net',a,b,'prediction',(a+b)/e,'drift',drift,'edge',edge)
    return dict(sub=sub,n=n,field=field,energy=e.tolist(),background=E[0,-1],
                wave=a.tolist(),net=b.tolist(),response=acc.tolist(),
                trace=np.array(trace).tolist(),drift=drift,norm=norm,edge=edge)

if __name__=='__main__':
    sub=int(sys.argv[1])
    sweep={}
    for stiffness in (0,1,4):
        o.K=stiffness
        sweep[stiffness]=simulate(sub)
    (root/f'twins{sub}.json').write_text(json.dumps(sweep,allow_nan=False))
