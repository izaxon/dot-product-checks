"""Re-score all directions from the archived time series. Only NumPy required."""
from pathlib import Path
import csv
import numpy as np

ROOT = Path(__file__).resolve().parent


def score(y, floor, coarse, cut):
    D = y[:,:,0]
    F = D-y[:,:,1]
    both = np.stack((D,F),axis=-1)
    ok = np.all((abs(both[0])>=1.e-5) &
                (abs(2*both[1]-both[0])<=.25*abs(both[0])),axis=1)
    ok &= floor>=.35
    t = int(np.argmax(ok)) if ok.any() else -1
    error = np.max(abs(both[0]-np.c_[coarse[:,0],coarse[:,0]-coarse[:,1]]),axis=1)
    return t, bool(t>=0 and error[t]<1.e-6 and cut<1.e-12), error


def analyse():
    with open(ROOT/'selection.csv') as f:
        rows = list(csv.DictReader(f))
    assert len(rows)==258
    fine,coarse = rows[:129],rows[129:]
    for i,j in zip(fine,coarse):
        assert all(i[k]==j[k] for k in ['seed','frame','a','b'])
        assert i['sub']=='200' and j['sub']=='100'
        assert float(i['driftH'])<4.e-10 and float(j['driftH'])<2.e-8
    assert fine[0]['frame']=='-1' and fine[0]['seed']=='0'
    assert [int(r['seed']) for r in fine[1:]]==list(range(240400,240528))
    print('formation',sum(int(i['frame'])>=0 for i in fine),'long',
          [(i['seed'],i['frame80']) for i in fine if int(i['frame80'])>=0])
    Y = np.load(ROOT/'fine.npz')['fine']
    C = np.load(ROOT/'coarse.npz')['coarse']
    raw = np.load(ROOT/'audit.npz')
    keys,floors,cuts,checks,delta,z,p = [raw[k] for k in ['keys','floor','cut','checks','delta','z','p']]
    expected = [(int(r['seed']),int(r[a]),int(r[b])) for r in fine if int(r['frame'])>=0
                for a,b in [('a','b'),('b','a')]]
    assert np.array_equal(keys,expected)
    assert np.array_equal(z[::2],z[1::2])
    assert np.all(np.diff(floors,axis=1)<=0)
    assert np.isfinite(Y).all() and np.isfinite(C).all() and np.all(Y[:,:,0]==0)
    assert np.max(cuts)<1.e-12 and checks[:,5].max()==0.
    assert np.max(checks[:,6:])<1.e-7
    print('max checks',checks.max(axis=0),'cut',max(cuts))
    print('max vs base',abs(delta).max(axis=0))
    print('max half diff',abs(delta[:,::2]-delta[:,1::2]).max(axis=0)/2)
    results = []
    for k,(seed,a,b) in enumerate(keys):
        indices = (a+np.arange(-2,3))%64
        assert np.all(p[k,:64]==p[k,64:]) and np.max(abs(p[k]))==1
        assert not np.any(np.delete(p[k,:64],indices))
        t,passed,error = score(Y[k],floors[k],C[k],cuts[k])
        stop = np.sum(floors[k]>=.35)-1
        d,r,l = Y[k,0,t] if t>=0 else [np.nan]*3
        results.append(dict(seed=seed,source=a,receiver=b,gap=min(abs(a-b),64-abs(a-b)),
                         last=stop/4,hit=t/4 if t>=0 else -1,passed=int(passed),D=d,P=r,F=d-r,
                         Pb=l, floor=floors[k,t] if t>=0 else np.nan,
                         stepError=error[t] if t>=0 else np.nan,cut=cuts[k]))
    wins = np.array([r['passed'] for r in results]).reshape(-1,2).sum(axis=1)
    print('0/1/2', np.bincount(wins,minlength=3),'directions',sum(wins))
    good = [r for r in results if r['passed']]
    print('max error',max(r['stepError'] for r in good),
          'median hit',np.median([r['hit'] for r in good]))
    print('winners',keys[::2,0][wins==2])
    assert np.array_equal(np.bincount(wins,minlength=3),[15,2,31])
    assert sum(int(i['frame80'])>=0 for i in fine)==1
    with open(ROOT/'matched.csv') as f:
        matched = list(csv.DictReader(f))
    assert len(matched)==len(results)
    for r,m in zip(results,matched):
        assert all(int(m[k])==r[k] for k in ('seed','source','receiver'))
        assert r['passed']==int(m['matched'])==int(m['original'])
        assert max(float(m['dE']),float(m['dJ']))<1.e-14
    for lo,hi in [(12,18),(19,25),(26,32)]:
        group = [r for r in results if lo<=r['gap']<=hi]
        hits = [r['hit'] for r in group if r['passed']]
        print(lo,hi,len(hits),len(group),np.median(hits))
    return results


if __name__ == '__main__':
    rows = analyse()
    with open(ROOT/'response.csv','w',encoding='utf-8',newline='') as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys(), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
