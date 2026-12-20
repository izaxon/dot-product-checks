"""26C-D. Integrate autonomous and replay copies at the very same RK stages."""
from measure import *
from field import step
def setup():
    tasks=[];seeds={}
    for r in csv.DictReader((here/'free.csv').open()):
        if r['model']!='Rf' or r['kind']=='all':continue
        k=int(r['id']);g=gs[k];G,d=geometry(g)
        z,_=trajectory(k,g,'Rf')
        a=int(r['center']);s=z[round(2*float(r['kickTime']))]
        b=max(sorted(G[a]),key=lambda i:abs(s[i]))
        f=np.zeros(N);f[a]=-.5;f[b]=.5
        tasks.append((k,'kick',s,f,f))
        A,B=[np.isin(np.arange(N),list(map(int,r[name].split('-')))).astype(float) for name in ['A','B']]
        for t,label in [(round(2*float(r['pairTime'])),'pair'),(0,'start')]:
            tasks.append((k,label+'AB',z[t],A,B))
            tasks.append((k,label+'BA',z[t],B,A))
    return tasks

def test(tasks,h):
    size=len(tasks)
    k,mode,orig,f,observer=map(np.asarray,zip(*tasks))
    # Columns 0,1,2 are independent, 3 and 4 replay column 0's weights.
    z=orig[:,None,:]*np.exp(1j*h*f[:,None,:]*np.array([0,1,-1,1,-1])[None,:,None])
    i,j=np.array([gs[x]['edges'] for x in k]).transpose(2,0,1)
    first=np.arange(size)[:,None,None]
    second=np.arange(5)[None,:,None]
    ii=(first*5+second)*N+i[:,None,:]
    jj=(first*5+second)*N+j[:,None,:]
    # Cubic interpolation. Re-evaluate weights directly at each measurement.
    K=65536
    table=weights(np.arange(-1,2*K+3)/K)[0]
    def fast(s):
        x=s*K;t=x.astype(np.int32);a=x-t
        b,c=table[t+1],table[t+2];u=table[t]
        return b+a*(c-b+(a-1)*((c-2*b+u)*.5+(a+1)*(table[t+3]-3*c+3*b-u)/6))
    def rhs(z,check=False):
        a,b=z.ravel()[ii],z.ravel()[jj]
        delta=a-b
        s=abs(delta[:,:3])**2
        w=fast(s)
        if check:
            direct,q=weights(s)
            assert np.max(abs(w-direct))<1e-13
            energy=(w*s+q*q/24).sum(axis=-1)
        w=w[:,[0,1,2,0,0]]
        flux=delta*w
        def add(u):return np.bincount(ii.ravel(),u.ravel(),minlength=z.size)-np.bincount(jj.ravel(),u.ravel(),minlength=z.size)
        dz=(add(flux.imag)-1j*add(flux.real)).reshape(z.shape)
        if check:return dz,energy
        return dz
    C=np.where(mode=='kick')[0]
    d=[geometry(gs[q])[1] for q in k[C]]
    keep=np.ones((len(C),5),bool)
    series=[];energies=[];norms=[]
    for frame in range(201):
        dz,E=rhs(z,True)
        energies.append(E)
        p=abs(z)**2
        norms.append(p.sum(axis=2))
        if frame%10==0:
            for j0,j1 in enumerate(C):keep[j0]&=windows(p[j1],d[j0]).max(axis=-1)>=.5
        obs=p.copy()
        obs[C]=2*(z[C].conj()*dz[C]).real
        obs=(obs*observer[:,None,:]).sum(axis=2)
        series.append((obs[:,[1,3]]-obs[:,[2,4]])/(2*h))
        if frame<200:
            for _ in range(round(.1/h)):z=step(z,h/2,rhs)
    A=np.array(series)
    E=np.array(energies)
    err=np.max(abs(E-E[0])/np.maximum(1,E[0]),axis=(0,2))
    norm=np.max(abs(np.array(norms)-1),axis=(0,2))
    assert np.isfinite(A).all() and max(norm.max(),err.max())<1e-5
    rows=[]
    for n,(index,label,*_) in enumerate(tasks):
        base=dict(id=index,mode=label,h=h,energyError=err[n],normError=norm[n])
        diff=abs(A[:,n,0]-A[:,n,1])
        if label!='kick':
            assert diff[0]<1e-11
        for model,b in enumerate(['R','P']):
            sig=A[:,n,model]
            if label=='kick':
                c=np.where(C==n)[0][0]
                head=sig[0];tail=np.trapezoid(sig[160:],dx=.05)/2;total=np.trapezoid(sig,dx=.05)
                passed=head>0 and tail>=.25*head and total>0
                together=keep[c,[0,1+2*model,2+2*model]].all()
                rows.append(dict(**base,model=b,head=head,tail=tail,total=total,transport=int(passed),
                            together=int(together),contrast=diff.max(),peak=abs(sig).max()))
            else:
                rows.append(dict(**base,model=b,head='',tail='',total='',transport='',together='',
                            contrast=diff.max(),peak=abs(sig).max()))
    return rows
if __name__=='__main__':
    tasks=setup()
    result=[]
    for h in [.01,.005]:
        for start in range(0,len(tasks),40):
            print(h,start,flush=True)
            result+=test(tasks[start:start+40],h)
    save('response.csv',result)
