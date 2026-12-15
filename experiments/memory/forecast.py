"""Direct ridge forecasts. Select memory and regularization on five validation seeds."""
from observe import np,sys,json,root,Path,horizons,F

methods={'J0':([1],[1]),'DJ0':([0,1],[1]),'J':([1],[2,5,9,17,33,49]),
         'D':([0],[2,5,9,17,33,49]),'DJ':([0,1],[2,5,9,17,33,49])}
penalties=10.**np.arange(-12,2)
noise=[0.,.0001,.001]

def choose(obs,y,groups,key,sigma):
    # Independent zero-mean measurement errors with variance sigma^2 per input.
    # Ridge training and validation use the exact expected squared loss.
    cols,lengths=methods[key]
    train=groups<15
    val=(groups>=15)&(groups<20)
    mu=y[train].mean(0)
    mse=np.full(y.shape[1],np.inf)
    winners=[None]*len(mse)
    for count in lengths:
        X=obs[:,:count,cols].reshape(len(y),-1)
        center=X[train].mean(0)
        scale=X[train].std(0)
        Z=(X-center)/scale
        z=Z[train]
        U,d,V=np.linalg.svd(np.vstack([z/np.sqrt(len(z)),np.diag(sigma/scale)]),full_matrices=False)
        B=U[:len(z)].T@(y[train]-mu)/np.sqrt(len(z))
        for lam in penalties:
            w=V.T@((d/(d*d+lam))[:,None]*B)
            variance=(sigma**2)*np.sum((w/scale[:,None])**2,axis=0)
            score=((Z[val]@w+mu-y[val])**2).mean(0)+variance
            for j in np.flatnonzero(score<mse):
                mse[j]=score[j]
                winners[j]=(count,float(lam),center,w[:,j]/scale,variance[j])
    result=[]
    test=groups>=20
    for j,(count,lam,center,b,var) in enumerate(winners):
        X=obs[test][:,:count,cols].reshape(test.sum(),-1)
        pred=(X-center)@b+mu[j]
        result.append(dict(points=count,penalty=lam,variance=var,
                           prediction=pred.tolist(),validationRMSE=np.sqrt(mse[j])))
    return result

def evaluate(folder,sub,replica=False):
    with np.load(folder/f'seen{sub}.npz') as raw:
        seeds,rows,obs,y=[raw[k] for k in ('seeds','rows','obs','targets')]
        out={k:float(raw[k]) for k in ('work','drift','roundtrip')}
    if replica:
        extra=[]
        for first in range(720,976,64):
            with np.load(folder/f'new{first}-{sub}.npz') as raw:
                extra.append(dict(raw))
        def join(k):return np.concatenate([a[k] for a in extra])
        seeds=np.r_[seeds[:20],join('seeds')]
        rows=np.vstack([rows[:500],np.array([[0,j] for j in range(20,len(seeds))])])
        obs=np.concatenate([obs[:500],join('obs')])
        y=np.concatenate([y[:500],join('targets')])
        out=dict(low=join('low').tolist(),r=join('r').tolist(),
                 work=max(float(a['work']) for a in extra),drift=max(float(a['drift']) for a in extra))
    idx=rows[:,1]
    test=idx>=20
    Y=y.reshape(len(y),-1)
    last=obs[test,0,:]
    t=np.array(horizons)
    locked=np.stack([last[:,1,None]*t,last[:,0,None]*2*np.sin(t*F/2)**2/F],axis=-1)
    out.update(seeds=seeds.tolist(),t=t.tolist(),truth=Y[test].T.tolist(),locked=locked.reshape(test.sum(),-1).T.tolist(),
               mean=Y[idx<15].mean(0).tolist(),scores=[])
    for sigma in noise:
        out['scores'].append(dict(sigma=sigma,models={key:choose(obs,Y,idx,key,sigma) for key in methods}))
    return out

def errors(out,k=0):
    y=np.array(out['truth'])
    def rmse(a):return np.sqrt(((y-a)**2).mean(1))
    e=dict(mean=rmse(np.array(out['mean'])[:,None]),locked=rmse(out['locked']))
    t=np.array(out['t'])
    gains=np.stack([t,2*np.sin(t*F/2)**2/F],axis=1).ravel()
    e['locked']=np.hypot(e['locked'],out['scores'][k]['sigma']*gains)
    for name,r in out['scores'][k]['models'].items():
        e[name]=np.sqrt(rmse([v['prediction'] for v in r])**2+np.array([v['variance'] for v in r]))
    return e

if __name__=='__main__':
    sub=int(sys.argv[2])
    replica='--replica' in sys.argv
    out=evaluate(Path(sys.argv[1]),sub,replica)
    prefix='replica' if replica else 'forecast'
    for k,sigma in enumerate(noise):
        e=errors(out,k)
        print('noise',sigma,'columns',list(e))
        print(np.stack(list(e.values()),axis=-1).round(8))
        print('lengths', [v['points'] for v in out['scores'][k]['models']['DJ']])
    (root/f'{prefix}{sub}.json').write_text(json.dumps(out,allow_nan=False,separators=(',',':')))
