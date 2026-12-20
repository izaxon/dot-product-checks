"""27D. Sample uniformly among eligible exchanges without wave data."""
from measure import *
import random
def allowed(Q,a,b,c,d,strict):
    if a==d or a in Q[c] or d in Q[b]:return False
    if a in Q[d] and min(a,d)<b:return False
    # Compare old and new triangles directly, excluding the two lost edges.
    lost=len(Q[a]&Q[b])+len(Q[c]&Q[d])
    created=len((Q[a]-{b})&(Q[c]-{d}))+len((Q[b]-{a})&(Q[d]-{c}))
    return created>=lost+int(strict)
def candidates(Q,strict):
    return [(a,b,c,d) for b in range(len(Q)) for c in sorted(Q[b]) if b<c
            for a in sorted(Q[b]-{c}) for d in sorted(Q[c]-{b}) if allowed(Q,a,b,c,d,strict)]
def apply(Q,p):
    a,b,c,d=p
    for i,j,k in [(a,b,c),(b,a,d),(d,c,b),(c,d,a)]:
        Q[i].remove(j);Q[i].add(k)
def draw(Q,strict,rng):
    # Every oriented four-site proposal has probability 1/(12N).
    # Reject the reversed copy and the second witness on a four-cycle.
    if not strict:
        for i in range(128):
            b=rng.randrange(len(Q));c=rng.choice(sorted(Q[b]))
            if b>=c:continue
            a=rng.choice(sorted(Q[b]-{c}));d=rng.choice(sorted(Q[c]-{b}))
            if allowed(Q,a,b,c,d,strict):return a,b,c,d
    options=candidates(Q,strict)
    return rng.choice(options) if options else None
def twins(G):
    return sum(len(set(G[u])&set(G[v]))==2 for u,v in G.edges)
def main():
    out=[]
    for n in sizes:
        for seed in seeds:
            for model in ['T','I']:
                rng=random.Random(9000000*n+seed+int(model=='I')*1000000)
                z,adj,r=data(tag(n,seed,model,.0025,'equal'),n)
                Q=[set(map(int,x)) for x in adj[0]]
                actual=0;rows=[]
                for frame in range(13):
                    while actual<round(r[frame,1]):
                        p=draw(Q,model=='I',rng)
                        if not p:break
                        apply(Q,p);actual+=1
                    net=np.array([sorted(x) for x in Q])
                    G=getG(net);W=getG(adj[frame])
                    m=metric(net);w=metric(adj[frame])
                    rows.append(dict(nullD=m['distance'],nullB=m['b3'],nullTriangles=m['triangles'],
                                 nullTwins=twins(G),waveD=w['distance'],waveB=w['b3'],
                                 waveTriangles=w['triangles'],waveTwins=twins(W)))
                avg={k:float(np.mean([r0[k] for r0 in rows[-4:]])) for k in rows[0]}
                out.append(dict(n=n,seed=seed,model=model,target=int(r[-1,1]),actual=actual,
                    **avg,ratio=avg['waveD']/avg['nullD']))
        print('null',n,len(out),flush=True)
    save('null.csv',out)
    for model in ['T','I']:
        for n in sizes:
            g=[r for r in out if r['model']==model and r['n']==n]
            print(n,model,sum(r['actual']<r['target'] for r in g),sum(r['ratio']>=1.1 for r in g),
                  *(round(float(np.median([r[k] for r in g])),4) for k in ['nullD','waveD','ratio','nullTriangles','waveTriangles','nullTwins','waveTwins']))
if __name__=='__main__':main()
