"""Additional same-time, equal-count comparison of the two phases of B2."""
from scan import advance, rule, plus, interior, exterior

if __name__=='__main__':
    gate=rule('B',2)
    def run(x,t):
        for _ in range(t):
            x=advance(x,gate,'B')
        return x
    # Second launch is one step farther upstream in each incoming channel.
    first=((-3,1),(0,1),(4,-1))
    other=((-4,1),(-1,1),(5,-1))
    assert run(other,1)==first
    signals=[]
    for start in [first,other]:
        x=run(start,64)
        print('before',x)
        assert interior(x)==interior(run(x,2)) and interior(x)!=interior(run(x,1))
        y=run(plus(x,1),64)
        signal=exterior(y)-exterior(run(x,64))
        signals.append(signal)
        print('signal',sorted(signal),'inside',interior(y))
    assert signals==[{(-42,-1)},{(-44,-1),(40,1),(43,1)}]
