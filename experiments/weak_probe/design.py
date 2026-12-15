"""Calibrate a fixed compensation sequence without seeing a measurement or future field."""
from probe import np,sys,json,root,step,ch,K,assemble,rotate,run,summary,angles

def fit(zero,sub,penalty=1e-9):
    # Finite differences of all final components, two possible starting states.
    eps=1e-5
    basis=np.vstack([np.eye(6),-np.eye(6)])
    base=assemble(zero,[.3])
    sites=np.flatnonzero(base[0][0]==0)
    y=tuple(np.repeat(a[None],12,axis=0) for a in base)
    for i in range(6):
        y=rotate(y,eps*basis[:,i,None,None],sites)
        if i==5:break
        for _ in range(sub if i==0 else sub//4):
            y=step(ch.rhs,y,.1/sub,1,K,1)
    mat=np.concatenate([a.reshape(12,-1) for a in (y[0].real,y[0].imag,*y[1:])],axis=1)
    A=(mat[:6]-mat[6:]).T/(2*eps)
    # First pulse fixed. Minimize linearized residual + penalty on remaining angles.
    c=np.linalg.lstsq(np.vstack([A[:,1:],np.sqrt(penalty)*np.eye(5)]),
                      np.r_[-A[:,0],np.zeros(5)],rcond=None)[0]
    return np.r_[1.,c]

def simulate(sub):
    out={}
    for zero in [True,False]:
        coeff=fit(zero,sub)
        print('coefficients',coeff)
        r=run(zero,'fit',sub=sub,coeff=coeff)
        summary(r)
        out[str(r['n'])+'fit']=r
    return out

if __name__=='__main__':
    sub=int(sys.argv[1])
    (root/f'fit{sub}.json').write_text(json.dumps(simulate(sub),separators=(',',':'),allow_nan=False))
