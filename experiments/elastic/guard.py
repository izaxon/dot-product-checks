"""Numerical sensitivity of 28A and 27P to rejecting nearly zero speed changes."""
from single import trials,study
from transfer import pairs,measure_case
from common import *

def guarded():
    jobs=[]
    for n,seed,h,name in trials():
        jobs.append(('safe'+name,(work/(name+'.in')).as_posix(),'P',h,160,320,1))
    for n,seed,norm,h,name in pairs():
        if norm and h==.0025:
            jobs.append(('safe'+name,(work/(name+'.in')).as_posix(),'P',h,192.5,385,0))
    launch('guard',jobs,10,mixed=True)

if __name__=='__main__':
    if 'go' in sys.argv:guarded()
    if 'single' in sys.argv:
        rows=[study(n,seed,h,'safe'+name) for n,seed,h,name in trials()]
        assert min(x['minGain'] for x in rows)>0
        save('guard_single.csv',rows)
        for h in (.0025,.00125):
            for n in (256,512,1024):
                a=[r for r in rows if r['h']==h and r['n']==n]
                print(n,h,len(a),sum(x['delta']>=.1-1e-14 for x in a),np.median([x['delta'] for x in a]),sum(x['observed'] for x in a))
    if 'pairs' in sys.argv:
        rows=[measure_case(n,seed,norm,h,'safe'+name) for n,seed,norm,h,name in pairs() if norm and h==.0025]
        save('guard_transfer.csv',rows)
        for n in (256,1024,2048):
            a=[r for r in rows if r['n']==n]
            print(n,*(sum(x[k]>=.95 for x in a) for k in ['score','late','future']),np.median([x['score'] for x in a]))
