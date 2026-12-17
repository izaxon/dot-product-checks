"""Post-test. Predict which original K4 vertices will never split."""
from itertools import permutations
from collections import Counter
from score import read,save

def untouched(x,v):
    others=set(range(4))-{v}
    if any(x[u,v] for u in others):
        return False
    a={}
    for i in others:
        j,k=others-{i}
        if x[j,i]!=x[k,i]:
            return False
        a[i]=x[j,i]
    p={i:a[i]^x[v,i] for i in others}
    for i in others:
        j,k=others-{i}
        if not a[i] and p[j]!=p[k]:
            return False
    return True

def number(i,j):
    return 3*i+j-int(j>i)

def audit():
    # Expand all measured representatives back to their labelled states.
    observed={}
    for row in read('orbits'):
        pattern=int(row['mask'])
        times=list(map(int,row['first'].split('/')))
        assert max(times)<=3
        assert sum(t==-1 for t in times)==int(row['unsplit'])
        states=set()
        for p in permutations(range(4)):
            mapped=sum(1<<number(p[i],p[j]) for i,j in permutations(range(4),2)
                       if pattern>>number(i,j)&1)
            mask=sum(1<<p[i] for i in range(4) if times[i]==-1)
            assert observed.setdefault(mapped,mask)==mask
            states.add(mapped)
        assert len(states)==int(row['weight'])
    assert len(observed)==4096
    counts=Counter()
    for m in range(4096):
        x={(i,j):m>>number(i,j)&1 for i,j in permutations(range(4),2)}
        bits=sum(1<<v for v in range(4) if untouched(x,v))
        assert bits==observed[m]
        counts[m.bit_count(),bits.bit_count()]+=1
    save("permanent",[dict(k=k,**{f'unsplit{h}':counts[k,h] for h in range(5)}) for k in range(13)])
    print("Nonempty seeds by number of permanent singletons:",
          [sum(counts[k,h] for k in range(1,13)) for h in range(5)])
if __name__=="__main__":
    audit()
