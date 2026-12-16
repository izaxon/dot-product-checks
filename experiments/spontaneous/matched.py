"""Exploratory robustness check after the predeclared test.
Match + and - to each other in total energy and current, to roundoff.
"""
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from probe import edges, one
from form import ROOT, WORKERS
from select_pairs import save
from verify import score


def match(z, a, p, h):
    idx = (a+np.arange(-2,3))%64
    theta = h*p[:64].copy()
    for _ in range(8):
        plus = z*np.exp(1j*np.tile(theta,2))
        minus = z*np.exp(-1j*np.tile(theta,2))
        ep,dp = edges(plus)
        em,dm = edges(minus)
        diff = (ep-em).sum(axis=(1,2))
        if max(abs(diff)) < 1.e-14:
            return plus,minus,abs(diff),max(abs(theta-h*p[:64]))
        d = dp+dm
        grad = (np.roll(d,1,axis=1)-d)[:,idx]
        theta[idx] -= np.linalg.lstsq(grad,diff,rcond=None)[0]
    raise ArithmeticError('No matching solution')


def run(args):
    (seed,a,b),z,p,original,oldfloor,coarse,cut = args
    ys, corrections, residuals = [], [], []
    for h in [.02,.01]:
        plus,minus,res,correction = match(z,a,p,h)
        corrections.append(correction)
        residuals.append(res)
        for x in (plus,minus):
            out,_ = one(z,x,int(a),int(b),100,False)
            ys.append(out)
    ys = np.array(ys)
    y = (ys[::2,:,1:,0]-ys[1::2,:,1:,0])/2
    floor = np.minimum.accumulate(ys[:,:,:2,3:5].min(axis=(0,2,3)))
    t,ok,_ = score(original,oldfloor,coarse,cut)
    # Check only the response and persistence criteria here, no new refinement run.
    t2,_,_ = score(y,floor,coarse,cut)
    return dict(seed=seed,source=a,receiver=b,original=int(ok),matched=int(t2>=0),
                time=t2/4 if t2>=0 else -1, maxCorrection=max(corrections),
                dE=max(r[0] for r in residuals),dJ=max(r[1] for r in residuals),
                D=y[0,t,0] if ok else np.nan,F=y[0,t,0]-y[0,t,1] if ok else np.nan)


if __name__ == '__main__':
    data = np.load(ROOT/'audit.npz')
    args = zip(data['keys'],data['z'],data['p'],np.load(ROOT/'fine.npz')['fine'],
               data['floor'],np.load(ROOT/'coarse.npz')['coarse'],data['cut'])
    with ThreadPoolExecutor(WORKERS) as pool:
        rows = list(pool.map(run,args))
    save('matched.csv',rows)
    print(sum(r['matched']!=r['original'] for r in rows),'changed')
    print([max(r[k] for r in rows) for k in ('dE','dJ','maxCorrection')])
