"""Phase sensitivity, native coherent packets and control with blocked transport."""
from model import *
def run(sub):
    n=96
    z=packet(n,3)
    ds=[8,10,12,16]
    phases=np.linspace(0,np.pi,5)
    u=pair(z,np.repeat(ds,len(phases)))
    u[:,1]*=np.exp(1j*np.tile(phases,len(ds)))[:,None]
    assert np.max(abs(u[:,0]*u[:,1]))==0
    def fixed(y):
        dz,b,c=rhs(y)
        return dz,0*b,0*c
    out={}
    for name in ('label','wave','fixed'):
        x=u if name=='label' else u.sum(axis=1,keepdims=True)
        Z,Q,R=evolve(x,sub=sub,frames=80,f=fixed if name=='fixed' else rhs)
        P=(abs(Z)**2).sum(-2)/2
        E=energy(Z,Q,R)
        pos=np.arange(n)
        d=np.repeat(ds,len(phases))
        metric=abs((pos-d[:,None]/2+n/2)%n-n/2)
        near=(P*(metric<=1)).sum(-1)
        radius=(P*metric).sum(-1)
        approach=radius[:1]-radius
        core=((P**2)*metric).sum(-1)/(P**2).sum(-1)
        core=core[:1]-core
        def tab(v):return v.reshape(len(v),len(ds),len(phases))
        out[name]=dict(mid=tab(near).tolist(),core=tab(core).tolist(),approach=tab(approach).tolist(),
            phaseError=float(np.ptp(P.reshape(len(P),len(ds),len(phases),n),axis=2).max()),
            drift=float(np.ptp(E,axis=0).max()))
        print(name,'contraction T=10',tab(approach)[40].round(4),'mid',tab(near)[40].round(5),flush=True)
    # Decompose one coherent field linearly on the geometry induced by its sum.
    # This is a path diagnostic. Only the sum determines the actual intensity.
    def coherent(y):
        z,q,p=y
        dz=rhs(y)[0]
        b,c=rhs((z.sum(axis=1,keepdims=True),q,p))[1:]
        return dz,b,c
    Z,Q,R=evolve(u,sub=sub,frames=80,f=coherent)
    P=abs(Z)**2
    X=center(P)[0]
    A=X[:,:,0]-X[:1,:,0]
    B=X[:,:,1]-X[:1,:,1]
    ref=np.array(out['wave']['mid'])
    O=abs(Z.sum(axis=2))**2/2
    mid=tab((O*(metric<=1)).sum(-1))
    out['reconstructionError']=float(abs(ref-mid).max())
    out['closing']=tab(A-B).tolist()
    out['velocity']=tab((flux(Z,Q)[:,:,0]-flux(Z,Q)[:,:,1])).tolist()
    print('tagged closing t10,t20',tab(A-B)[[40,80]].round(3))
    # No path for waves between the two connected components. Cut the rail edges on both sides.
    mask=np.ones(n)
    mask[[4,52]]=0
    def cut(y):
        z,q,p=y
        f=np.tanh(q)
        diff=(z-np.roll(z,-1,-1))*mask
        v=(1-.5*f[...,None,n:])*diff
        dz=-1j*(v-np.roll(v,1,-1)-f[...,None,:n]*z)
        s=np.concatenate([abs(z)**2,.25*abs(diff)**2],axis=-1).sum(axis=-2)
        return dz,2*p,2*(G*(1-f*f)*s-q)
    x=pair(z,[8,8])
    x[1,1]=0
    Z,Q,R=evolve(x,sub=sub,frames=80,f=cut)
    out['cutError']=float(abs(Z[:,0,0]-Z[:,1,0]).max())
    return out
if __name__=='__main__':
    sub=int(sys.argv[1])
    (root/f'phase{sub}.json').write_text(json.dumps(run(sub),allow_nan=False,separators=(',',':')))
