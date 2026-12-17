"""Exploratory result after the locked enumeration: verify exact return times."""
from math import lcm
from traps import orbit
from audit import move


def predicted(a,b):
    return (1 if a==b else 2)*(2*lcm(a,b)+a+b)


def check():
    # Start right after both pulses have reached the same empty inner site.
    # Outer mirrors are at 0 and a+b. The inner site has just been marked.
    for a in range(1,33):
        for b in range(1,33):
            initial=(({a},{a}),{0,a,a+b})
            x,m=initial
            for t in range(1,predicted(a,b)+1):
                x,m=move(x,m)
                if (x,m)==initial:
                    break
            assert (x,m)==initial and t==predicted(a,b), (a,b)
    # This family starts without any memory marks, 4 distinct pulses.
    for n in range(10,131,2):
        state=(4+(1<<(n-2)),1+(1<<(n-6)),0)
        k,p,_,_=orbit(state,n,'live') if n<=100 else long_orbit(state,n)
        assert k==2 and p==(n-4)**2-2
    print('1024 inner intervals and 61 blank initial configurations verified')


def long_orbit(state,n):
    from traps import step
    seen={}
    for t in range(20000):
        if state in seen:
            return state[0].bit_count()+state[1].bit_count(),t-seen[state],t,None
        seen[state]=t
        state=step(state,(1<<n)-1)
    raise AssertionError(n)


if __name__=='__main__':
    check()
