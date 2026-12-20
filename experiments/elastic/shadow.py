"""27O numerical audit. Compare a real change with two controls on identical inputs."""
from impact import specs
from common import *

def rows():
    for n,seed,t,h,name,z,y,G,b,c,opts,err,reference in specs():
        if h==.0025:yield n,seed,t,name,z,y,G

def simulate():
    jobs=[]
    for n,seed,t,name,z,y,G in rows():
        path=work/(name+'reverse.in')
        with path.open('w') as f:
            print(n,file=f)
            for x in z:print(x.real,x.imag,file=f)
            for a,b in sorted(sorted(e) for e in G.edges)[::-1]:print(a,b,file=f)
        jobs.append((name+'reverse',path.as_posix(),'+',.0025,96,192,0))
        if seed>277003:
            for label,x in [('a',z),('b',y)]:
                alt=name.replace('0.0025','0.00125')+label
                jobs.append((alt,dump(alt,G,x),'+',.00125,96,192,0))
    launch('shadow',jobs,6,linear=True)

def compare(n,seed,t,name,z,y,G):
    a,b,c,d,e=[data(x,n) for x in [name+'a',name+'b',name+'reverse',
                                  name.replace('0.0025','0.00125')+'a',name.replace('0.0025','0.00125')+'b']]
    for run,x in zip([a,b,c,d,e],[z,y,z,z,y]):
        assert np.array_equal(run[0][0],x) and edges(G)==edges(getG(run[1][0]))
        invariant(run[2])
    scale=np.linalg.norm(z-y)
    def contrast(x,y):
        field=np.linalg.norm(x[0]-y[0],axis=1)
        distinct=(np.sort(x[1],axis=2)!=np.sort(y[1],axis=2)).any(axis=(1,2))
        end=len(edges(getG(x[1][-1]))-edges(getG(y[1][-1])))/G.size()
        # First sampled time, not an interpolation of the exact onset.
        def first(mask):return np.argmax(mask)/2 if any(mask) else ''
        return field[-1],end,first(distinct),first(field>=2*scale),field
    result=dict(n=n,seed=seed,t=t,delta=scale)
    store={}
    for label,x,y in [('real',a,b),('round',a,c),('step',a,d),('fine',d,e),('stepB',b,e)]:
        field,end,graphAt,twiceAt,curve=contrast(x,y)
        result.update({label+'Gain':field/scale,label+'Edges':end,label+'GraphAt':graphAt,label+'TwiceAt':twiceAt})
        store[label]=curve
    # Compare both numerical differences with the effect at the same time.
    reliable=(np.minimum(store['real'],store['fine'])>=2*scale)&(
        np.maximum.reduce([store['step'],store['stepB'],store['round']])<=.1*scale)
    result['resolvedAt']=np.argmax(reliable)/2 if any(reliable) else ''
    result['resolvedEnd']=int(reliable[-1])
    return result

if __name__=='__main__':
    if 'go' in sys.argv:simulate()
    a=[compare(*r) for r in rows()]
    save('shadow.csv',a)
    for n in (128,512,1024):
        for t in (0,96):
            s=[r for r in a if r['n']==n and r['t']==t]
            print(n,t,'fine-pass',sum(x['fineGain']>=2 and x['fineEdges']>=.1 for x in s),
                  'resolved',sum(x['resolvedAt']!='' for x in s),sum(x['resolvedEnd'] for x in s),
                  'median ratios',*[round(float(np.median([x[key+'Gain'] for x in s])),6) for key in ['real','fine','round','step']],
                  'round and step edge changes',*[sum(x[key+'Edges']>0 for x in s) for key in ['round','step']])
