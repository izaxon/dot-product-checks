"""Cross-check instantaneous selection, graph metrics and step dependence."""
from confirm import *
from check import apply_event
from linear import dotjobs
def compare():
    jobs=[]
    # One fresh seed per size through 512, including the two-way baseline.
    for n in ns[:-1]:
        seed=274001
        src=dump('half'+str(n),graph(seed,n),initial(seed,n))
        for m in ['-','+','U']:jobs.append((title(n,seed,m,.00125),src,m,.00125,96,48,0))
    launch('halve',jobs,3)
    out=[]
    for n in ns[:-1]:
        for m in ['-','+','U']:
            a=analyze(n,274001,m);b=analyze(n,274001,m,.00125)
            za,qa,_=data(title(n,274001,m,.0025),n)
            zb,qb,_=data(title(n,274001,m,.00125),n)
            out.append(dict(n=n,model=m,events=a['events'],fineEvents=b['events'],
                finalGraphOverlap=len(edges(getG(qa[-1]))&edges(getG(qb[-1])))/(n*1.5),
                fieldDifference=np.linalg.norm(za[-1]-zb[-1]),spread=a['late'],fineSpread=b['late'],
                power=a['veryHigh'],finePower=b['veryHigh'],errH=b['errH'],errM=b['errM'],jump=b['jump']))
    save('halve.csv',out)
def exact(z,G,linear):
    neigh=np.array([sorted(G[x]) for x in range(len(G))])
    d=z[:,None]-z[neigh]
    s=abs(d)**2
    if linear:w=1;q=0
    else:w,q=weights(s)
    A=(w*d).sum(axis=1)
    return (w*s+q*q/24).sum()/2,np.linalg.norm(A)**2
def local(z,G,e):
    a,b,c,d=map(int,e[1:5])
    def rest(i,j):return sum(z[x] for x in G[i] if x!=j)
    x=rest(a,b)-rest(d,c)
    y=rest(b,a)-rest(c,d)
    return 2*((z[c]-z[b]).conjugate()*x+(z[d]-z[a]).conjugate()*y).real
def inspect():
    output=[];n=32
    dtype=np.dtype([('z','<c16',(n,)),('q','<i4',(n,3))])
    for linear in (False,True):
        jobs=[]
        for seed in range(278001,278005):
            for m in ['-','+']:
                name='linearCheck'+str(int(linear))+m+str(seed)
                src=dump(name,graph(seed,n),initial(seed,n))
                jobs.append((name,src,m,.0025,8,4,2))
        launch('verify'+str(int(linear)),jobs,4,linear=linear)
        for name,src,m,*_ in jobs:
            trace=np.loadtxt(work/(name+'.events'),ndmin=2)
            events=np.fromfile(work/(name+'.states'),dtype=dtype)
            states,adj,r=data(name,n)
            graph0=getG(adj[0]);sign=1 if m=='+' else -1
            worst=orth=diff=0.;smallest=float('inf')
            assert len(trace)==len(events)>0
            for event,state in zip(trace,events):
                z=state['z']
                H0,K0=exact(z,graph0,linear)
                if linear:
                    pred=local(z,graph0,event)
                    a,b,c,d=map(int,event[1:5])
                    orth=max(orth,abs(((z[a]-z[d]).conjugate()*(z[b]-z[c])).real))
                apply_event(graph0,event)
                assert edges(graph0)==edges(getG(state['q']))
                H1,K1=exact(z,graph0,linear)
                assert sign*(K1-K0)>0
                smallest=min(smallest,sign*(K1-K0))
                worst=max(worst,abs(H1-H0))
                if linear:diff=max(diff,abs(pred-(K1-K0)))
            assert max(worst,orth,diff)<1e-10
            assert np.isclose(metric(adj[-1])['distance'],nx.average_shortest_path_length(graph0))
            output.append(dict(seed=name[-6:],linear=int(linear),model=m,total=len(trace),smallest=smallest,
                               energyGap=worst,dotError=orth if linear else '',localError=diff if linear else ''))
    save('verify.csv',output)
    print('full matrix checks',sum(x['total'] for x in output),'worst',max(x['energyGap'] for x in output))
if __name__=='__main__':
    if 'refine' in sys.argv:compare()
    else:inspect()
