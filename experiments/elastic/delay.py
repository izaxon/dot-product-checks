"""27M. Rank node pairs from the wave only. Evaluate separately on unseen links."""
from linear import *
idsM=range(277001,277013)
clocks={0:96,96:192,768:1536,1536:2048}
def lab(n,s):return f'lag_{n}_{s}'
def prepare():
    tasks=[]
    for n in ns:
        for seed in idsM:
            src=dump(lab(n,seed),graph(seed,n),initial(seed,n))
            tasks.append((lab(n,seed),src,'+',.0025,2048,4096,0))
    launch('lag',tasks,6,linear=True)
if __name__=='__main__' and 'go' in sys.argv:prepare()

def score(x,y):
    # No graph in this function. Upper triangle of the complete pair set.
    i,j=np.triu_indices(len(x),1)
    return abs(x[i]-y[j])**2+abs(x[j]-y[i])**2,abs(x[i]-x[j])**2
def classify(v,positive):
    hit=v[positive];miss=v[~positive]
    if not len(hit) or not len(miss):return '',''
    hsort=np.sort(hit)
    auc=float((np.searchsorted(hsort,miss,'left').sum()+np.searchsorted(hsort,miss,'right').sum())/(2*len(hit)*len(miss)))
    cutoff=np.partition(v,len(hit)-1)[len(hit)-1]
    below=(v<cutoff).sum()
    precision=((hit<cutoff).sum()+(len(hit)-below)*(hit==cutoff).sum()/(v==cutoff).sum())/len(hit)
    return auc,precision
def mask(Q,dist2=False):
    n=len(Q);A=np.zeros((n,n),bool)
    A[np.arange(n)[:,None],Q]=True
    if dist2:
        B=np.zeros_like(A)
        B[np.arange(n)[:,None,None],Q[Q]]=True
        A=B&~A
    return A[np.triu_indices(n,1)]
def evaluate(n,seed):
    name=lab(n,seed)
    dt=np.dtype([('z','<c16',(n,)),('neighbors','<i4',(n,3))])
    f=np.memmap(work/(name+'.bin'),dtype=dt,mode='r')
    assert len(f)==4097
    z,q=f['z'],f['neighbors']
    records=np.loadtxt(work/(name+'.txt'))
    checks=invariant(records)
    stamps=[0,96,192,384,768,1536,2048]
    keys=np.array(stamps)*2
    K,spread,energy=values(z[keys],q[keys])
    assert np.min(np.diff(K))>=-1e-5
    results=[];predictions=[]
    for idx,t in enumerate(stamps):
        G=getG(q[t*2]);m=metric(q[t*2])
        sp=spectrum(G,z[t*2])
        results.append(dict(n=n,seed=seed,t=t,count=int(records[2*t,1]),D=m['distance'],B=m['b3'],
                    triangles=m['triangles'],K=K[idx],spread=spread[idx],H=energy[idx],**sp))
    for t,t2 in clocks.items():
        shifted,same=score(z[2*t],z[2*t+1])
        old=mask(q[2*t+1]);new=mask(q[2*t2]);two=mask(q[2*t+1],True)
        assert not (two&old).any() and old.sum()==new.sum()==3*n//2
        for label,v in [('delayed',shifted),('plain',same)]:
            now,top=classify(v,old);future,ftop=classify(v,new)
            add,atop=classify(v[~old],new[~old])
            local,ltop=classify(v[two],new[two])
            predictions.append(dict(n=n,seed=seed,t=t,next=t2,mode=label,
                    auc=now,precision=top,future=future,ftop=ftop,
                    newCount=int((new&~old).sum()),newAUC=add,newPrecision=atop,
                    twoCount=int((new&two).sum()),twoCandidates=int(two.sum()),twoAUC=local,twoPrecision=ltop))
    return dict(n=n,seed=seed,**checks),results,predictions
def reportM(out,probes):
    for n in sorted(set(r['n'] for r in out)):
        ref=[r for r in out if r['n']==n and r['t']==0]
        a=[r for r in out if r['n']==n and r['t']==2048]
        print('shape',n,sum(r['D']>=1.1*x['D'] and r['B']<=.9*x['B'] for r,x in zip(a,ref)),
              sum(x['bipartite'] for x in a),round(float(np.median([r['D'] for r in ref])),4),
              *(round(float(np.median([r[k] for r in a])),4) for k in ['D','B','deficit','gap','veryHigh','veryLow','count']))
        for t in clocks:
            x,y=([r for r in probes if r['n']==n and r['t']==t and r['mode']==m] for m in ['delayed','plain'])
            def val(k):
                v=[r[k] for r in x if r[k]!='']
                return round(float(np.median(v)),4) if v else 'NA'
            print('lag',n,t,sum(r['auc']>=.8 and r['auc']>=s['auc']+.1 for r,s in zip(x,y)),
                  sum(r['newAUC']!='' and r['newAUC']>=.7 for r in x),
                  *(val(k) for k in ['auc','precision','newCount','newAUC','newPrecision','twoCount','twoAUC']))
def processM(sizes):
    out=[];probes=[];stats=[]
    for n in sizes:
        for seed in idsM:
            chk,results,pred=evaluate(n,seed)
            stats.append(chk);out+=results;probes+=pred
        print('checked',n,flush=True)
    if sizes==ns:
        save('long.csv',out);save('predict.csv',probes);save('long_checks.csv',stats)
    reportM(out,probes)
if __name__=='__main__' and 'go' not in sys.argv:
    processM(list(map(int,sys.argv[1:])) if len(sys.argv)>1 else ns)
