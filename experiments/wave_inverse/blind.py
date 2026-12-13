"""Decoder. Receives node probabilities, observation schedule and source only."""
import numpy as np
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parent

def schedule(n,rows=840,columns=36,stride=2):
    # Three observations per coarse grid time except at t=0 (p is even).
    h=2.8/n
    grid=stride*np.arange(rows+columns-1)
    times=np.unique(abs(grid[:,None]+np.array([0,h,-h])))
    shifts=(np.arange(rows)[:,None,None]+np.array([1,-1])*np.arange(columns)[None,:,None])
    targets=np.abs(stride*shifts[...,None]+np.array([0,h,-h]))
    indices=np.searchsorted(times,targets)
    assert np.array_equal(times[indices],targets)
    return times,indices,h

def decode(P,src,verbose=False,**options):
    n=P.shape[-1]
    times,indices,h=schedule(n,**options)
    assert P.shape==(len(times),n)
    m=n*(n-1)//2+1
    H=P[indices].mean(axis=2)
    X=H[:,:,0,:].reshape(len(H),-1)
    Y=H[:,:,1:,:].mean(axis=2).reshape(len(H),-1)
    U,S,V=np.linalg.svd(X,full_matrices=False)
    if S[m-1]<1e-14*S[0]:raise ValueError('Insufficient signal rank')
    D=((U[:,:m].T@Y)@V[:m].T)/S[:m]
    values,W=np.linalg.eig(D)
    if np.max(abs(values.imag))>1.e-5:raise ValueError('Unresolved modes')
    order=np.argsort(-values.real)
    nu=np.arccos(values.real[order].clip(-1,1))/h
    # Rescale the cosine columns by their first entry cos(0)=1.
    C=U[:,:m]@W.real[:,order]
    C=C/C[0]
    B=np.linalg.lstsq(C,X[:,:n],rcond=None)[0]
    B=B[1:]
    nu=nu[1:]
    strength=B[:,src]
    score=abs(n*np.sum(B**2,axis=1)-2*strength)/(n*np.sum(B**2,axis=1)+2*abs(strength)+1e-30)
    chosen=np.sort(np.argsort(score)[:n-1])
    v=B[chosen].T
    v=v/np.linalg.norm(v,axis=0)
    L=(v*nu[chosen])@v.T
    adjacency=(L<-.5).astype(int)
    Lhat=np.diag(adjacency.sum(axis=1))-adjacency
    sorted_scores=np.sort(score)
    diagnostic=dict(rank=int(np.sum(S>S[0]*1.e-12)),last=float(S[m-1]/S[0]),
                    next=float(S[m]/S[0]),maxScore=float(sorted_scores[n-2]),
                    nextScore=float(sorted_scores[n-1]),
                    minGap=float(np.min(np.diff(nu))),minSignal=float(min(strength)),
                    orthogonality=float(np.max(abs(v.T@v-np.eye(n-1)))),
                    rounding=float(np.max(abs(L-Lhat))))
    if verbose:print(diagnostic,flush=True)
    return adjacency,diagnostic

def edges(A):
    return np.argwhere(np.triu(A,1)).tolist()

if __name__=='__main__':
    with np.load(ROOT/'trace.npz') as data:
        assert np.array_equal(data['times'],schedule(data['P'].shape[1])[0])
        A,report=decode(data['P'],int(data['source']),True)
    (ROOT/'answer.json').write_text(json.dumps(dict(edges=edges(A),diagnostics=report),indent=1))
