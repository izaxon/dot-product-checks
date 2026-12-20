"""26A-B. Analyze saved trajectories and exact linear controls."""
from pathlib import Path
import numpy as np
import networkx as nx
import json,csv,sys
here=Path(__file__).parent
sys.path.insert(0,str(here.parent/'bridgefield'))
from field import weights
gs=json.loads((here/'graphs.json').read_text())
N=32
def save(name,rows):
    with (here/name).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        out.writeheader();out.writerows(rows)
def run(mask):
    assert mask.ndim==2
    t=np.arange(1,len(mask)+1)[:,None]
    return t-np.maximum.accumulate(np.where(mask,0,t),axis=0)
def geometry(g):
    G=nx.Graph(g['edges'])
    d=nx.floyd_warshall_numpy(G,nodelist=list(range(N))).astype(int)
    return G,d
def windows(p,d):
    # Maximize over tied last-shell nodes only.
    out=[]
    for r in d:
        k=np.sort(r)[6]
        count=7-int(sum(r<k))
        out.append(p[...,r<k].sum(axis=-1)+np.sort(p[...,r==k],axis=-1)[...,-count:].sum(axis=-1))
    return np.stack(out,axis=-1)
def connected(G):
    return np.array(sorted({tuple(sorted((a,b,c))) for b in G for a in G[b] for c in G[b] if a<c}))
def pairs(G,d,p):
    groups=connected(G)
    a,b=np.triu_indices(len(groups),1)
    dist=d[groups[a,:,None],groups[b,None,:]].min(axis=(1,2))
    a,b=a[dist>=3],b[dist>=3]
    assert len(a)
    totals=p[:,groups].sum(axis=-1)
    m=np.minimum(totals[:,a],totals[:,b])
    seq=run(m>=.25)
    if seq.max()>=41:t,j=np.argwhere(seq==41)[0]
    elif seq.max():t,j=np.argwhere(seq==1)[0]
    else:t,j=np.unravel_index(m.argmax(),m.shape)
    return dict(pairRun=seq.max(),pairPeak=m.max(),pairTime=t/2,pairMin=m[t,j],
                A='-'.join(map(str,groups[a[j]])),B='-'.join(map(str,groups[b[j]])))
def initial(g):return np.exp(1j*np.array(g['theta']))/np.sqrt(N)
def trajectory(k,g,model):
    z0=initial(g)
    i,j=np.array(g['edges']).T
    if model.startswith('R'):
        z=np.fromfile(here/('wave'+str(k)+model[-1]+'.bin'),dtype=np.complex128).reshape(801,N)
        w=None
    else:
        w=weights(abs(z0[i]-z0[j])**2)[0] if model=='F' else np.ones(len(i))
        D=np.eye(N)[i]-np.eye(N)[j]
        eig,V=np.linalg.eigh((D.T*w)@D)
        z=(np.exp(-.5j*np.outer(np.arange(801),eig))*(V.T@z0))@V.T
    assert np.max(abs(z[0]-z0))<1e-12
    s=abs(z[:,i]-z[:,j])**2
    if w is None:
        w,q=weights(s)
        E=(w*s+q*q/24).sum(axis=1)
    else:E=s@w
    return z,dict(energyError=np.max(abs(E-E[0]))/max(1,E[0]),
                  normError=np.max(abs((abs(z)**2).sum(axis=1)-1)),
                  meanError=np.max(abs(z.mean(axis=1)-z0.mean())))
def evaluate(k,g,model):
    G,d=geometry(g)
    z,errs=trajectory(k,g,model)
    p=abs(z)**2
    top=np.sort(p,axis=1)[:,-7:].sum(axis=1)
    full=g['kind']=='all'
    W=top[:,None] if full else windows(p,d)
    best=W.max(axis=1);idx=W.argmax(axis=1)
    seq=run((best>=.5)[:,None])[:,0]
    if seq.max()>=161:t=int(np.flatnonzero(seq==161)[0])
    elif seq.max():t=int(np.flatnonzero(seq==1)[0])
    else:t=int(best.argmax())
    assert np.all(best<=top+1e-12)
    moved=''
    if not full and seq.max()>=161:
        path=idx[t-160:t+1]
        moved=int(d[path[0],path].max()>=3 and d[path[1:],path[:-1]].max()<=1)
    pair=pairs(G,d,p) if not full else dict.fromkeys(['pairRun','pairPeak','pairTime','pairMin','A','B'],'')
    row=dict(id=k,seed=g['seed'],kind=g['kind'],model=model,gap=g['gap'],peak=best.max(),
        longest=seq.max(),fixed=run(W>=.5).max() if not full else '',fraction=(best>=.5).mean(),
        anyPeak=top.max(),anyRun=run((top>=.5)[:,None]).max(),kickTime=t/2,
        center=idx[t] if not full else '',moved=moved,**pair,**errs)
    return row
if __name__=='__main__':
    rows=[evaluate(k,g,m) for k,g in enumerate(gs) for m in ['Rf','Rc','L','F']]
    save('free.csv',rows)
    for k in ['all','cubic','mixed']:
        for m in ['Rf','Rc','L','F']:
            a=[r for r in rows if r['kind']==k and r['model']==m]
            print(k,m,*(f'{key}={np.max([r[key] for r in a]):.5g}' for key in
                ['peak','longest','anyRun','normError','energyError','meanError']+(['pairRun'] if k!='all' else [])),
                'fraction',np.median([r['fraction'] for r in a]))
