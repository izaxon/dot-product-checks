"""Identify the instantaneous spatial response without reading the edge list."""
from field import GRAPHS,N,start,geometry,weights,rhs,step,write,np

def dist(adj):
    d=np.where(adj,1,2*N)
    np.fill_diagonal(d,0)
    for k in range(N):d=np.minimum(d,d[:,k,None]+d[k,None,:])
    return d

def probe(z,measure,delta):
    # measure returns i dz/dt. Each reset changes a single scalar.
    packets=np.vstack((np.eye(N),1j*np.eye(N)))*1e-6
    cols=(measure(z+packets)-measure(z-packets))/(2e-6)
    cols=cols.reshape(2,N,N).transpose(2,1,0)
    blocks=-np.stack([cols.real,cols.imag],axis=2)
    blocks[np.arange(N),np.arange(N)]=0
    mask=np.linalg.norm(blocks,axis=(2,3))>.1
    blocks*=mask[:,:,None,None]
    scalar=.5*np.trace(blocks,axis1=-2,axis2=-1)
    x=np.stack((delta.real,delta.imag),axis=-1)
    diff=x[:,None,:]-x[None,:,:]
    observed=.5*(measure(z+delta)-measure(z-delta))
    def error(pred):
        value=pred[:,0]+1j*pred[:,1]
        return np.linalg.norm(observed-value)/np.linalg.norm(observed)
    return (mask,error(np.einsum("ijab,ijb->ia",blocks,diff)),
             error(np.einsum("ij,ija->ia",scalar,diff)),blocks)

def interference(D,i,j):
    # Two distinct neighbours of node 0. Unit-normalized cross term
    # relative to the sum of the two single-source intensities.
    u=np.zeros(N,complex);v=u.copy()
    u[i]=v[j]=1e-4
    init=np.stack([u,v,u+v,u-v])
    result=[]
    for linear in (False,True):
        z=init.copy()
        for k in range(40):
            z=step(z,.0025,lambda x:-1j*rhs(x,D,linear))
        a,b,c,d=abs(z[:,0])**2
        result.append(np.array([c/(a+b)-1,d/(a+b)-1]))
    return *result[0],np.max(abs(result[0]-result[1]))

def main():
    data=[]
    for g in GRAPHS:
        i,j,D,A=geometry(g["edges"])
        z=start(g["seed"]);measure=lambda x:rhs(x,D)
        random=np.random.default_rng(g["seed"]+30000)
        delta=random.normal(size=N)+1j*random.normal(size=N)
        delta*=1e-5/np.linalg.norm(delta)
        mask,err,scalar,B=probe(z,measure,delta)
        _,_,zero,_=probe(z*0,measure,delta)
        T=dist(A>0);U=dist(mask)
        adj=A>0;np.fill_diagonal(adj,False)
        # Compare with the exact edge derivative as an independent check.
        u=z[i]-z[j];s=abs(u)**2;w,q=weights(s)
        wp=-3*(1-np.tanh(q)**2)**2/(1+2*q*np.tanh(q))
        r=np.stack([u.real,u.imag],axis=1)
        expected=w[:,None,None]*np.eye(2)+2*wp[:,None,None]*r[:,:,None]*r[:,None,:]
        check=np.max(abs(B[i,j]-expected))
        nodes=np.flatnonzero(adj[0])[:2]
        plus,minus,linErr=interference(D,*nodes)
        data.append(dict(seed=g["seed"],variant=g["variant"],edges=len(i),wrongAdj=int(np.sum(adj!=mask)),
          wrongDistance=int(np.sum(T!=U)),diameter=int(U.max()),meanHops=U.sum()/(N*(N-1)),
          blockError=err,scalarError=scalar,scalarZero=zero,blockCheck=check,
          constructive=plus,destructive=minus,linearLimit=linErr))
    write("probes.csv",data)
    for k in list(data[0])[3:]:
        a=[r[k] for r in data]
        print(k,min(a),np.median(a),max(a))
if __name__=="__main__":main()
