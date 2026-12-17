"""Exhaustive rule sieves and an independent site-by-site inverse on rings."""
from itertools import permutations, product
from traps import ROOT, step
import json


def eca(rule, x):
    return tuple((rule >> (4*x[i-1]+2*c+x[(i+1)%len(x)])) & 1 for i,c in enumerate(x))


def binary():
    rules = list(range(256))
    sizes = {}
    for n in range(3,9):
        states = list(product((0,1), repeat=n))
        rules = [r for r in rules if len({eca(r,x) for x in states})==2**n]
        sizes[n]=len(rules)
    assert rules==[15,51,85,170,204,240]
    return dict(counts=sizes,survivors=rules)


def mirror(s):
    return (s&4) | ((s&1)<<1) | ((s&2)>>1)


def gate(s):
    # Low bits 1 and 2 are left and right, high bit 4 is memory.
    l,r,m = s&1,(s>>1)&1,s>>2
    b = m & (l^r)
    return (l^b) | ((r^b)<<1) | ((m^(l&r))<<2)


def gates():
    tests = [
        ('number',lambda f: all((i&3).bit_count()==(x&3).bit_count() for i,x in enumerate(f))),
        ('quiet',lambda f: f[0]==0 and f[4]==4),
        ('mirror',lambda f: all(f[mirror(i)]==mirror(f[i]) for i in range(8))),
        ('pass',lambda f: f[1]==1 and f[2]==2),
        ('non_destructive',lambda f: all(f[i]&4==i&4 for i in [1,2,5,6])),
        ('read',lambda f: f[5]&3 != f[1]&3),
        ('write',lambda f: f[3]&4==4)]
    candidates=list(permutations(range(8)))
    counts={'all':len(candidates)}
    for name,predicate in tests:
        candidates=[f for f in candidates if predicate(f)]
        counts[name]=len(candidates)
    assert candidates==[tuple(map(gate,range(8)))]
    f=candidates[0]
    assert all(f[f[x]]==x for x in range(8))
    # Mobius transform of three truth tables over GF(2).
    anf=list(f)
    for bit in (1,2,4):
        for i in range(8):
            if bit&i:
                anf[i]^=anf[i^bit]
    assert anf==[0,1,2,4,4,3,3,0]
    return dict(counts=counts,table=f,anf=anf)


def unpack(w,n):
    return tuple(sum(((v>>i)&1)<<k for k,v in enumerate(w)) for i in range(n))


def turn(x):
    return tuple(mirror(s) for s in x[::-1])


def forward(x):
    return tuple(gate((s&4)|(x[i-1]&2)|(x[(i+1)%len(x)]&1)) for i,s in enumerate(x))


def inverse(x):
    a=tuple(map(gate,x))
    return tuple((s&4)|(a[i-1]&1)|(a[(i+1)%len(x)]&2) for i,s in enumerate(a))


def ring(n):
    k=(1<<n)-1
    for u,v,m in product(range(k+1),repeat=3):
        x=unpack((u,v,m),n)
        y=forward(x)
        assert inverse(y)==x and forward(turn(x))==turn(y)
        assert sum((s&3).bit_count() for s in y)==u.bit_count()+v.bit_count()
        # A padded copy of the ring supplies the two wrap-around bits.
        a,b,c = step(((u<<1)|((u&1)<<(n+1)), (v<<1)|(v>>(n-1)), m<<1), (1<<(n+2))-1)
        assert unpack((a>>1,b>>1,c>>1),n)==y
    return 8**n


if __name__=='__main__':
    data=dict(binary=binary(),gates=gates(),rings={n:ring(n) for n in range(3,7)})
    out=json.dumps(data,indent=2)
    print(out)
    (ROOT/'bounds.json').write_text(out+'\n',encoding='utf-8')
