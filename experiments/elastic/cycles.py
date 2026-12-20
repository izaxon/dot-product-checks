"""27F. Capture, replay and analyze fast four-exchange sequences in S."""
from check import *
def local_pairs(e,G):
    a,b,c,d=map(int,e[1:5])
    x,=set(G[b])-{d,c}
    y,=set(G[c])-{a,b}
    return b,c,(d,a),(x,y)
def predicted(e,G,z):
    # Evaluate after the recorded swap. Red is the newly reversed comparison.
    b,c,(a,d),(x,y)=local_pairs(e,G)
    assert len({a,b,c,d,x,y})==6
    m=(z[b]+z[c])/2
    p=z[b]-z[c]
    def grad(u):
        v=z[u]-m
        return weights(abs(v)**2)[0]*v
    X=grad(a)-grad(d);Y=grad(x)-grad(y)
    def F(u,v):
        s=abs(z[u]-z[v])**2
        w,q=weights(s)
        return w*s+q*q/24
    gap=F(x,c)+F(y,b)-F(x,b)-F(y,c)
    speed=2*(X.conjugate()*Y).imag
    return dict(pivotGap=abs(p),comparison=gap,speed=speed,predicted=-gap/speed)
def direct_check(start,G,z,ev):
    # Detect each next event independently on all valid paths. Direct RK4 with
    # max step one seventh of the predicted interval. No interpolated table.
    first=ev[0,0]
    t=first;gapmax=0;zstart=z.copy()
    for prev,next_event in zip(ev[:-1],ev[1:]):
        h=predicted(prev,G,z)['predicted']/7
        assert h>0
        L=np.array(allpaths(G)).T
        a,b,c,d=L
        def deriv(v):return rhs(v,G)
        def delta(v):
            def F(i,j):
                s=abs(v[i]-v[j])**2
                w,q=weights(s)
                return w*s+q*q/24
            return F(a,c)+F(b,d)-F(a,b)-F(c,d)
        f=delta(z)
        # Disregard the just crossed surface at the starting instant.
        f[abs(f)<1e-14]=0
        for k in range(14):
            tmp=step(z,h,deriv);g=delta(tmp)
            hits=np.where((f>0)&(g<=0))[0]
            if len(hits):
                j,=hits
                assert np.array_equal(L[:,j],next_event[1:5])
                lo=0;hi=h
                for _ in range(35):
                    dt=(lo+hi)/2
                    if delta(step(z,dt,deriv))[j]>0:lo=dt
                    else:hi=dt
                z=step(z,hi,deriv);t+=hi
                apply_event(G,next_event)
                gapmax=max(gapmax,abs(t-next_event[0]))
                break
            z=tmp;t+=h;f=g
        else:raise AssertionError('no crossing')
    return gapmax,z
def allpaths(G):
    Q=[set(G[i]) for i in range(len(G))]
    for_b=[]
    for b in G:
        for c in Q[b]:
            if b>=c:continue
            for a in Q[b]-{c}:
                for d in Q[c]-{b}:
                    if a==d or a in Q[c] or d in Q[b]:continue
                    if a in Q[d] and min(a,d)<b:continue
                    for_b.append((a,b,c,d))
    return for_b
def repeats(trace):
    # Detect a recurring ordered exchange quartet at one pivot.
    E=trace[:,1:5].astype(int)
    if len(E)<5:return []
    rev=(E[:-2]==E[2:,[3,1,2,0]]).all(axis=1)
    step=(E[:-1,1:3]==E[1:,1:3]).all(axis=1)
    ok=np.r_[False,rev[:-2]&rev[1:-1]&step[:-3]&rev[2:],False]
    starts=np.where(~ok[:-1]&ok[1:])[0]
    ends=np.where(ok[:-1]&~ok[1:])[0]
    return [(int(a),int(b+4)) for a,b in zip(starts,ends)]
def main():
    jobs=[]
    for n,seed,h in [(128,270014,.005),(256,270011,.0025)]:
        src=dump('capture'+str(n),graph(seed,n),initial(seed,n))
        jobs.append(('cap'+str(n),src,'S',h,24,12,2))
    launch('capture',jobs,2,18000)
    out=[];results=[]
    dtype=lambda n:np.dtype([('z','<c16',(n,)),('q','<i4',(n,3))])
    restart=[]
    for n in [128,256]:
        tag='cap'+str(n)
        trace=eventlog(tag)
        d=np.memmap(work/(tag+'.states'),dtype=dtype(n),mode='r')
        assert len(trace)==len(d)==18000
        a,b=repeats(trace)[-1];assert b==18000 and a<=b-100
        k=b-100
        for j in range(k,b-1):
            z=d[j]['z'];G=getG(d[j]['q'])
            pred=predicted(trace[j],G,z)
            assert pred['predicted']>0
            dt=trace[j+1,0]-trace[j,0]
            out.append(dict(n=n,event=j+1,time=trace[j,0],path='-'.join(map(str,trace[j,1:5].astype(int))),
                         **pred,actual=dt,relative=abs(pred['predicted']/dt-1)))
        k=b-9
        T=trace[-1,0]-trace[k,0]
        G=getG(d[k]['q']);z=d[k]['z'].copy()
        src=dump('restart'+str(n),G,z)
        restart.append(('restart'+str(n),src,'S',T/50,1.05*T,1,1))
        worst,x=direct_check(k,G,z,trace[k:])
        results.append(dict(n=n,first=a+1,through=b,firstTime=trace[a,0],endTime=trace[b-1,0],
                    directTime=worst,directField=max(abs(x-d[-1]['z'])),meanDt=T/8))
        print(n,results[-1],max(x['relative'] for x in out if x['n']==n),flush=True)
    launch('restart',restart,2)
    for n,row in zip([128,256],results):
        log=eventlog('restart'+str(n));orig=eventlog('cap'+str(n))[-9:]
        print('restart',n,len(log),flush=True)
        assert np.array_equal(log[:,1:5],orig[1:,1:5])
        row['restartTime']=np.max(abs((orig[1:,0]-orig[0,0])-log[:,0]))
    save('cycles.csv',out);save('restart.csv',results)
def fresh():
    jobs=[]
    for seed in range(272001,272033):
        src=dump('clock'+str(seed),graph(seed,64),initial(seed,64))
        jobs.append(('clock'+str(seed),src,'S',.0025,12,6,1))
    launch('clock',jobs,8,50000)
    out=[]
    for seed,job in zip(range(272001,272033),jobs):
        name=job[0]
        events=eventlog(name)
        runs=repeats(events)
        a,b=max(runs,key=lambda v:v[1]-v[0],default=(0,0))
        out.append(dict(seed=seed,count=len(events),cap=int(len(events)>=50000),longest=b-a,
                        start=events[a,0] if b else '',end=events[b-1,0] if b else '',
                        medianDt=np.median(np.diff(events[a:b,0])) if b else ''))
    print('fresh',sum(x['longest']>=100 for x in out),max(x['longest'] for x in out),sum(x['cap'] for x in out))
    save('fresh.csv',out)
if __name__=='__main__':
    main()
    fresh()
