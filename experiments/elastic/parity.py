"""27P exploratory decomposition of new edges by their distance at readout."""
from transfer import pairs
from blind import decode,hits
from common import *

def get_edges(Q):
    return {(i,int(j)) for i,row in enumerate(Q) for j in row if i<j}

def measure(n,seed,norm,h,name):
    f=np.memmap(work/(name+'.bin'),dtype=[('z','<c16',(n,)),('q','<i4',(n,4))],mode='r')
    a,_=decode(f[192]['z'],f[193]['z'])
    b,_=decode(f[384]['z'],f[385]['z'])
    before=get_edges(f[193]['q']);after=get_edges(f[384]['q'])
    new=after-before;lost=before-after;kept=before&after
    G=nx.from_edgelist(sorted(before))
    pairs2=set()
    for i in G:
        for j in G[i]:
            for k in G[j]:
                if k>i and not G.has_edge(i,k):pairs2.add((i,k))
    def hit(e):return hits(a,e) if e else 0
    assert len(lost)==len(new)
    assert hit(new)-hit(lost)==hit(after)-hit(before)
    assert hit(kept)+hit(new)==hit(after)
    return dict(n=n,seed=seed,normalized=int(norm),h=h,start=len(before),cross=hit(before),
                removed=len(lost),removedCross=hit(lost),retained=len(kept),retainedCross=hit(kept),
                added=len(new),addedCross=hit(new),near=len(pairs2),nearCross=hit(pairs2),
                nearAdded=len(new&pairs2),nearAddedCross=hit(new&pairs2),farAdded=len(new-pairs2),
                farAddedCross=hit(new-pairs2),lateCross=hits(b,new) if new else 0,
                flip=min(int((a!=b).sum()),int((a==b).sum())))
if __name__=='__main__':
    rows=[measure(*args) for args in pairs()]
    save('parity.csv',rows)
    for n in (256,1024,2048,0):
        for norm in (0,1):
            a=[r for r in rows if r['normalized']==norm and r['h']==.0025 and (not n or r['n']==n)]
            print(n,norm,[(k,sum(x[k+'Cross'] for x in a),sum(x[k] for x in a)) for k in
                           ('removed','retained','added','near','nearAdded','farAdded')],
                  'late',sum(x['lateCross'] for x in a),'below half',sum(2*x['addedCross']<x['added'] for x in a))
