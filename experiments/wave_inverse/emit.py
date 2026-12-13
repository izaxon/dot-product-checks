"""Synthetic instrument. No adjacency, amplitudes or spectrum in the trace."""
from blind import np,json,ROOT,schedule

def get_graph():
    g=json.loads((ROOT.parent/'network'/'networks.json').read_text())['shell']
    n=g['metrics']['n']
    A=np.zeros((n,n),dtype=int)
    for i,j in g['edges']:A[i,j]=A[j,i]=1
    return A

def instrument(A,t,source):
    L=np.diag(A.sum(axis=1))-A
    lam,V=np.linalg.eigh(L)
    return (abs(np.exp(-1j*np.outer(t,lam))@(V*V[source]).T)**2).reshape(t.shape+(len(A),))

if __name__=='__main__':
    A=get_graph()
    t,_,_=schedule(len(A))
    P=instrument(A,t,0)
    print(P.shape,len(np.unique(t)),flush=True)
    np.savez(ROOT/'trace.npz',P=P,source=0,times=t)
