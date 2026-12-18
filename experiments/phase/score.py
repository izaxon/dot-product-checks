"""Evaluate the prespecified end-of-window rule on losslessly stored turns."""
import csv
from collections import Counter
from pathlib import Path
root = Path(__file__).resolve().parent
T = 2048

def decode(s):
    out = []
    for span in s.split("/") if s else []:
        a, *b = map(int, span.split("-"))
        out.extend(range(a, b[0]+1) if b else [a])
    assert out == sorted(set(out)) and all(1 <= t <= T for t in out)
    return out

def tail(a, b, horizon=T):
    # Search backward for the longest admissible common suffix.
    if min(len(a),len(b)) < 5 or a[-2:] != b[-2:]:
        return []
    gap = a[-1]-a[-2]
    if a[-1]+2*gap <= horizon or gap < 2:
        return []
    n = 2
    while n < min(len(a),len(b)):
        step = a[-n]-a[-n-1]
        if a[-n-1] != b[-n-1] or step < 2 or step*2 != gap:
            break
        gap = step
        n += 1
    return a[-n:] if n >= 5 else []

def score(row):
    s = int(row['s'])
    result = {k:row[k] for k in ('kind','s','p','valid','contact')}
    if not int(row['valid']):
        return dict(result,outcome='occupied',firstDiff='',start='',length='',bothChanged='',soloPass='',strict='')
    a,b,u,v = (decode(row[k]) for k in ('a','b','soloA','soloB'))
    assert (1 in a)==(1 in u) and (1 in b)==(1 in v)
    target = [2**k-s for k in range(1,13) if s<2**k<=s+T]
    d = tail(a,b)
    if d:
        outcome = 'recover' if a != b else ('intact' if a==target else 'shift')
    elif a != b:
        outcome = 'different'
    elif not a:
        outcome = 'silent'
    elif len(a)==T:
        outcome = 'constant'
    else:
        outcome = 'otherEqual'
    both = a!=u and b!=v
    solo = bool(tail(u,v))
    strict = outcome=='recover' and both and not solo and row['contact']==''
    return dict(result,outcome=outcome,firstDiff=min(set(a)^set(b),default=''),
                start=d[0] if d else '',length=len(d),bothChanged=int(both),
                soloPass=int(solo),strict=int(strict))

if __name__ == '__main__':
    with (root/'turns.csv').open() as f:
        rows = [score(r) for r in csv.DictReader(f)]
    assert len(rows)==33+512+284
    assert len({(r['kind'],r['s'],r['p']) for r in rows})==len(rows)
    with (root/'scores.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    for kind in ['base','pause','split']:
        group=[r for r in rows if r['kind']==kind]
        if kind=='base':
            assert all(r['outcome']=='intact' for r in group)
        for label,part in [('all',group),('free',[r for r in group if r['contact']=='' and r['valid']=='1'])]:
            print(kind,label,len(part),Counter(r['outcome'] for r in part),'strict',sum(r['strict']==1 for r in part))
        for s in sorted({int(r['s']) for r in group}) if kind=='split' else []:
            print(s,Counter(r['outcome'] for r in group if int(r['s'])==s))
