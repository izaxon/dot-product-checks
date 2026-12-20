"""Short runs with exact graph replay, relabeling, conjugation and a second integrator."""
from common import *
def event_edges(e):
    _,a,b,c,d,*_=e
    f=lambda i,j:tuple(sorted((int(i),int(j))))
    return {f(a,b),f(c,d)},{f(a,c),f(b,d)}
def apply_event(G,e):
    before=sum(nx.triangles(G).values())//3
    lost,gain=event_edges(e)
    assert lost<=edges(G) and not gain&edges(G)
    G.remove_edges_from(lost);G.add_edges_from(gain)
    assert nx.is_connected(G) and all(len(G[u])==3 for u in G)
    assert sum(nx.triangles(G).values())//3-before==int(e[5])
def replay(G,events,z,T):
    # Independent reference between recorded switches. Check graph legality and both energies.
    G=G.copy()
    t=0;worst=0
    for e in events:
        end=e[0]
        while t<end:
            h=min(.00025,end-t)
            z=step(z,h,lambda x:rhs(x,G));t+=h
        old=H(z,G)
        apply_event(G,e)
        worst=max(worst,abs(H(z,G)-old))
    while t<T:
        h=min(.00025,T-t)
        z=step(z,h,lambda x:rhs(x,G));t+=h
    return z,G,worst
def test():
    n=32;T=.12;h=.0005
    output=[]
    jobs=[]
    for seed in range(270101,270109):
        G=graph(seed,n)
        z=initial(seed,n)
        perm=gen(seed,n,7).permutation(n)
        for tag,g,x in [('base',G,z),('rotate',G,z*np.exp(.73j)),('perm',nx.relabel_nodes(G,dict(enumerate(perm))),z[np.argsort(perm)]),('constant',G,np.ones(n)/np.sqrt(n))]:
            src=dump('check'+tag+str(seed),g,x)
            for m in ['U','S']:
                jobs.append((tag+str(seed)+m,src,m,h,T,1,1))
        src=dump('fine'+str(seed),G,z)
        for m in ['U','S']:
            jobs.append(('fine'+str(seed)+m,src,m,h/2,T,1,1))
    launch('check',jobs)
    reverse=[]
    for seed in range(270101,270109):
        name=str(seed)+'U'
        x,g,_=data('base'+name,n)
        src=dump('reverse'+name,getG(g[-1]),x[-1].conj())
        reverse.append(('back'+name,src,'U',h/2,T,1,1))
    launch('reverse',reverse)
    for seed in range(270101,270109):
        G=graph(seed,n);z=initial(seed,n)
        perm=gen(seed,n,7).permutation(n)
        for m in ['U','S']:
            name=str(seed)+m
            x,adj,r=data('base'+name,n)
            ev=eventlog('base'+name)
            xref,Gref,gap=replay(G,ev,z,T)
            assert edges(getG(adj[-1]))==edges(Gref)
            if m=='S':assert (ev[:,7]<0).all()
            info=dict(seed=seed,model=m,count=len(ev),replay=np.max(abs(x[-1]-xref)),gap=gap)
            for tag in ['rotate','perm','constant','fine']+(['back'] if m=='U' else []):
                y,b,k=data(tag+name,n)
                invariant(k)
                trace=eventlog(tag+name)
                if tag=='constant':
                    assert not len(trace) and np.array_equal(y[0],y[-1]) and np.array_equal(b[0],b[-1])
                    continue
                assert len(trace)==len(ev)
                if tag=='back':
                    assert edges(getG(b[-1]))==edges(G)
                    for e,f in zip(trace,ev[::-1]):
                        assert event_edges(e)==event_edges(f)[::-1]
                    info['reverseTime']=np.max(abs(trace[:,0]+ev[::-1,0]-T))
                    err=np.max(abs(y[-1].conj()-z))
                else:
                    if tag=='perm':
                        assert edges(getG(b[-1]))==edges(nx.relabel_nodes(Gref,dict(enumerate(perm))))
                        err=np.max(abs(y[-1][perm]-x[-1]))
                    else:
                        assert edges(getG(b[-1]))==edges(Gref)
                        err=np.max(abs(y[-1]-x[-1]*(np.exp(.73j) if tag=='rotate' else 1)))
                info[tag]=err
            if m=='S':info.update(reverseTime='',back='')
            output.append(info)
    save('checks.csv',output)
    for k in list(output[0])[2:]:
        print(k,max(r[k] for r in output if r[k]!=''))
    assert all(max(v for k,v in r.items() if k not in ['model','seed','count'] and v!='')<1e-6 for r in output)
if __name__=='__main__':test()
