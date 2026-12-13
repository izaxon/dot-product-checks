"""Two packets on a larger ladder without inserting a packet as an input."""
from ladder import *
from survey import longest
def two(P):
    N=P.shape[-1]
    M=window(P)
    best=np.zeros(P.shape[:-1])
    indices=np.zeros(P.shape[:-1]+(2,),int)
    # Choose the pair of windows maximizing the smaller of the two masses.
    for d in range(12,N//2+1):
        m=np.minimum(M,np.roll(M,-d,axis=-1))
        value=m.max(axis=-1)
        ix=m.argmax(axis=-1)
        better=value>best
        best[better]=value[better]
        indices[better,0]=ix[better]
        indices[better,1]=(ix[better]+d)%N
    return best,indices

def run(sub):
    seeds=list(range(200,216))
    x=start(64,seeds)
    y=evolve(x,24,frames=800,sub=sub)
    P=abs(y[0])**2
    best,centers=two(P)
    out=[]
    for j,s in enumerate(seeds):
        i,k=longest(best[:,j]>=.25)
        out.append(dict(seed=s,first=i/2,last=k/2,duration=(k-i)/2,
                      peak=float(best[:,j].max()),mean=float(best[401:,j].mean())))
    print(sub,'durations',[r['duration'] for r in out],'min,max',best.min(),best.max(),flush=True)
    return dict(cases=out,drift=float(np.ptp(H(y,24),axis=0).max())),P,best,centers
if __name__=='__main__':
    a,_,_,_=run(48)
    b,P,m,I=run(96)
    j=int(np.argmax([min(i['duration'],k['duration']) for i,k in zip(a['cases'],b['cases'])]))
    print('chosen',b['cases'][j],I[400::40,j].tolist(),flush=True)
    out=dict(coarse=a,fine=b,index=j,P=np.round(P[:,j],9).tolist(),pair=m[:,j].tolist(),centers=I[:,j].tolist())
    (root/'double.json').write_text(json.dumps(out,separators=(',',':')))
