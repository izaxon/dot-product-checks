"""27K. Predict a sign partition from two complex wave snapshots."""
from common import *
sizesK=[128,256,512,1024];idsK=range(275001,275013)
types=dict(A='equal',B='alternate',C='sphere')
def key(n,seed,kind,h):return f'blind{n}_{seed}_{kind}_{h}'
def jobsK():
    for n in sizesK:
        for seed in idsK:
            G=graph(seed,n)
            for kind,mode in types.items():
                src=dump(key(n,seed,kind,'start'),G,initial(seed,n,mode))
                for h in ([.0025,.00125] if seed<=275003 and kind=='A' else [.0025]):
                    yield key(n,seed,kind,h),src,'+',h,192.5,385,0
def decode(x,y):
    # This function gets no graph or ground-truth labels.
    d=y-x
    total=np.sum(d*d)
    angle=np.angle(total)/2
    t=np.real(d*np.exp(-1j*angle))
    return t>0,abs(total)/np.linalg.norm(d)**2
if __name__=='__main__' and 'go' in sys.argv:launch('blind',jobsK(),5)

def agree(a,b):
    score=float(np.mean(a==b))
    return max(score,1-score)
def hits(sign,links):
    i,j=np.array(sorted(links)).T
    return int(np.count_nonzero(sign[i]!=sign[j]))
def eval_one(n,seed,kind,h):
    z,Q,r=data(key(n,seed,kind,h),n)
    assert len(z)==386
    assert np.max(abs(z[0]-initial(seed,n,types[kind])))<1e-12
    before,coh0=decode(z[0],z[1])
    sign,coh=decode(z[192],z[193])
    late,cohLate=decode(z[384],z[385])
    base,s,final=[getG(Q[i]) for i in [0,193,384]]
    assert edges(base)==edges(graph(seed,n))
    assert abs(H(z[0],base)-H(z[384],final))<1e-5
    future=edges(final);new=future-edges(s);k=int(sign.sum())
    item=dict(n=n,seed=seed,kind=kind,h=h,**invariant(r),positives=k,balance=min(k,n-k)/n,
              coherence0=coh0,coherence=coh,coherenceLate=cohLate,
              shuffle=2*k*(n-k)/(n*(n-1)),scoreInitial=hits(before,edges(base))/len(future),
              scoreOld=hits(sign,edges(base))/len(future),scoreNow=hits(sign,edges(s))/len(future),
              scoreFuture=hits(sign,future)/len(future),right=hits(sign,future),links=len(future),
              newCount=len(new),newRight=hits(sign,new) if new else 0,newScore=hits(sign,new)/len(new) if new else '',
              agreeLate=agree(sign,late),exactNow=int(nx.is_bipartite(s)),exactFuture=int(nx.is_bipartite(final)))
    return item,sign,future
def analyze(ns):
    out=[]
    for n in ns:
        for seed in idsK:
            batch={kind:eval_one(n,seed,kind,.0025) for kind in types}
            if seed<=275003:batch['fine']=eval_one(n,seed,'A',.00125)
            for label,(item,sign,future) in batch.items():
                item.update(agreeA=agree(batch['A'][1],sign),
                        fromA=hits(batch['A'][1],future)/len(future),sameLinksA=len(future&batch['A'][2])/len(future))
                out.append(item)
    return out
def report(rows):
    for n in sorted(set(r['n'] for r in rows)):
        for t in types:
            a=[r for r in rows if r['n']==n and r['kind']==t and r['h']==.0025]
            total=sum(x['newCount'] for x in a)
            print(n,t,sum(x['scoreFuture']>=.95 for x in a),sum(x['exactFuture'] for x in a),
                  *(round(float(np.median([r[k] for r in a])),5) for k in ['coherence','scoreFuture','agreeLate','scoreOld','fromA','agreeA']),
                  total,round(sum(x['newRight'] for x in a)/max(1,total),4))
if __name__=='__main__' and 'go' not in sys.argv:
    if len(sys.argv)>1:report(analyze([int(a) for a in sys.argv[1:]]))
    else:
        out=analyze(sizesK);report(out);save('blind.csv',out)
