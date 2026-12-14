"""Spontaneously generated profiles, common-field release, and long wavelengths."""
from orientation import *
from channel import energy
def release(sub,width):
    cases=json.loads((root/f'starts{sub}.json').read_text())['profiles']
    n=97
    grid=np.arange(n)-n//2
    z=np.zeros((len(cases),n),complex)
    for i,c in enumerate(cases):
        j=np.arange(-16,16) if width==32 else np.arange(-width//2+1,width//2+1)
        z[i,n//2+j]=(np.array(c['real'])+1j*np.array(c['imag']))[16+j]
    z/=np.linalg.norm(z,axis=1,keepdims=True)
    def overlap(a):return (a[:,:-1].conj()*a[:,1:]).sum(-1)
    z*=np.exp(-1j*grid*np.angle(overlap(z))[:,None])
    D=2*overlap(z).real
    center=abs(z)**2@grid
    # Subtract the original center and lay the same linear potential around it.
    X=grid-center[:,None]
    X=np.sign(X)*np.clip(np.minimum(abs(X),46-abs(X)),0,None)
    q=np.arctanh(np.array([1.,-1.])[:,None,None]*F*X)
    state=np.stack([z,z]),q,0*q,0*q,0*q
    E=energy(state,1,K,0)
    repeats=sub//4
    first=[]
    history=[]
    current=[]
    drift=0.
    for i in range(repeats*16+1):
        if i:state=step(rhs,state,.125/repeats,1,K,0)
        if i%repeats==0 or i in (1,2):
            P=abs(state[0])**2
            dif=.5*((P[0]-P[1])*X).sum(-1)
            if i in (1,2):first.append(2*dif/(i*.125/repeats)**2/F)
            if i%repeats==0:
                history.append(dif)
                current.append(window(P).max(-1).min(0))
            drift=max(drift,abs(energy(state,1,K,0)-E).max())
    measured=(4*first[0]-first[1])/3
    print(sub,width,'D',D.round(5),'measured',measured.round(5),'min M',np.min(current,axis=0).round(2),
          'shift',history[-1].round(5),'drift',drift)
    return dict(seeds=[c['seed'] for c in cases],width=width,drift=float(drift),
            speed=float(abs(2*overlap(z).imag).max()),D=D.tolist(),measured=measured.tolist(),
            shift=np.array(history).tolist(),m7=np.array(current).tolist())
def smooth():
    out=[]
    for width in (3,5,9,17,33,65,129,257):
        a=np.hanning(width+2)[1:-1]
        a/=np.linalg.norm(a)
        D=2*a[1:]@a[:-1]
        assert abs(D-2+np.sum(np.diff(np.r_[0,a,0])**2))<2e-14
        out.append(dict(width=width,D=float(D),relError=1-D/2))
    print('smooth',np.round([v['D'] for v in out],6))
    return out
if __name__=='__main__':
    data={str(s):[release(s,w) for w in (7,11,32)] for s in (48,96)}
    data['smooth']=smooth()
    (root/'profiles.json').write_text(json.dumps(data,allow_nan=False,indent=1))
