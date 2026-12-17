"""Check the closed form inferred after the search against every archived start."""
import csv
from pathlib import Path
from scan import advance, rule, interior, save

ROOT=Path(__file__).resolve().parent


def predicted(name,i,a,b):
    # Bits 0,1,3 switch at distance 2, at distance 1, and in the mixed context.
    return (name=='B' and a==3 and i&8==0 and i&3==(1 if b%2 else 2))


def example(i,b):
    table=rule('B',i)
    x=((-3,1),(0,1),(b,-1))
    rows=[]
    for t in range(66):
        if t>=64:
            for d in (1,-1):
                y=tuple(sorted(x+((-24*d,d),)))
                z=x
                for _ in range(64):
                    y=advance(y,table,'B')
                    z=advance(z,table,'B')
                fmt=lambda u:' '.join(str(p)+('R' if v==1 else 'L') for p,v in u)
                outgoing=[(p,v) for p,v in y if p*v>=16 and (p,v) not in z]
                rows.append(dict(rule=i,a=3,b=b,time=t,probe='L' if d==1 else 'R',
                                 before=fmt(interior(x)),signal=fmt(outgoing),
                                 after=fmt(interior(y)),intact=int(interior(z)==interior(y))))
        x=advance(x,table,'B')
    return rows


if __name__=='__main__':
    with open(ROOT/'writes.csv') as f:
        found={(r['group'],int(r['rule']),int(r['a']),int(r['b'])) for r in csv.DictReader(f)}
    expected={(name,i,a,b) for name,n in [('A',32),('B',512)]
              for i in range(n) for a in range(3,13) for b in range(3,13) if predicted(name,i,a,b)}
    assert expected==found and len(found)==640
    save('examples.csv',example(1,3)+example(2,4))
    print('Exact match for 54,400 write decisions')
