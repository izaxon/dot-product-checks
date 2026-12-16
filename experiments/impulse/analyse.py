"""Protocol 24B. Analyse archived trials without loading native code."""
import csv
import json
import math
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent
RAW = ROOT/'raw'
arms = ['R','De','F','P']
a = 2*np.pi/32
circle = np.exp(1j*a*np.arange(32))


def wilson(k,n):
    z=1.959963984540054
    c=(k+z*z/2)/(n+z*z)
    u=z*np.sqrt(k*(1-k/n)+z*z/4)/(n+z*z)
    return [max(0.,c-u),min(1.,c+u)]


def assess(out,i,T):
    h = [.01,.005][i]
    j = T*4
    y = out[:,:j+1][:,:,[0,1+2*i,2+2*i]]
    P = y[:,:,:,:32]
    P = P/P.sum(-1,keepdims=True)
    total = y[:,:,:,32]
    J = y[:,:,:,33]
    def odd(v):
        return (v[:,:,1]-v[:,:,2])/(2*h)
    x = odd(total)
    A = odd(J)[:,0]
    B = (x[:,-1]-x[:,-9])/2
    m = sum(np.roll(P,d,axis=-1) for d in range(-3,4)).max(-1)
    intact = m.min((1,2))>=.5
    transport = (A>0)&(B>=.25*A)&(x[:,-1]>0)
    C = P@circle
    r = abs(C).min((1,2))
    angle = np.unwrap(np.angle(C),axis=1)/a
    delta = (angle[:,-1,1]-angle[:,-1,2])-(angle[:,0,1]-angle[:,0,2])
    profiles = np.sqrt(P[:,-1])
    match = np.max([(np.roll(profiles[:,1:],s,axis=2)*profiles[:,:1]).sum(2)
                    for s in range(32)],axis=0).min(1)
    return dict(A=A,B=B,ratio=np.where(A>0,B/A,np.nan),distance=x[:,-1]*2*h,
                baseline=total[:,-1,0],center=delta,minR=r,minM=m.min((1,2)),
                shape=match,transport=transport.astype(int),intact=intact.astype(int),
                hit=(transport&intact).astype(int))


def summary(d):
    med=lambda key:float(np.nanmedian(d[key]))
    count=lambda key:int(d[key].sum())
    k,n=count('hit'),len(d['hit'])
    reliable = d['minR']>=.2
    return dict(n=n,hit=k,interval=wilson(k,n),transport=count('transport'),intact=count('intact'),
                positive=int((d['A']>0).sum()),A=med('A'),B=med('B'),ratio=med('ratio'),
                distance=med('distance'),baseline=med('baseline'),shape=med('shape'),
                reliable=int(reliable.sum()),center=float(np.median(d['center'][reliable])) if reliable.any() else None)


def paired(r,p):
    wins=int((r['B']>p['B']).sum())
    losses=int((r['B']<p['B']).sum())
    n=wins+losses
    prob=sum(math.comb(n,k) for k in range(wins,n+1))/2**n
    return dict(wins=wins,losses=losses,p=prob,
                diff=float(np.median(r['B']-p['B'])),
                pairs=[int(((r['hit']==a)&(p['hit']==b)).sum()) for a,b in [(1,1),(1,0),(0,1),(0,0)]])


def main():
    report,rows,states={},{},[]
    for sub in (100,200):
        data = np.load(RAW/f'kicks{sub}.npz')
        seeds,out,stats,tests = [data[k] for k in ['seeds','out','stats','tests']]
        sel=np.genfromtxt(ROOT/f'selection{sub}.csv',delimiter=',',names=True)
        assert np.array_equal(seeds,sel['seed'][sel['time']>=0])
        checks=dict(norm=max(sel['normDrift'].max(),stats[:,:,0].max()),
                    energy=max(sel['energyDrift'].max(),stats[:,:,1].max()),
                    residual=stats[:,:,2].max(),derivative=tests[:,2:].max(),
                    original=float(data['error']),Dfixed=float(np.median(tests[:,0])),
                    Dlive=float(np.median(tests[:,1])))
        report[f'checks{sub}']=checks
        for T in (10,20):
            for i,h in enumerate((.01,.005)):
                group={arm:assess(out[:,m],i,T) for m,arm in enumerate(arms)}
                key=f'{sub}_{T}_{h}'
                detail={arm:summary(d) for arm,d in group.items()}
                detail['vsP']=paired(group['R'],group['P'])
                detail['vsDe']=paired(group['R'],group['De'])
                report[key]=detail
                if T==10 and i==0:
                    states.append({int(seed):int(hit) for seed,hit in zip(seeds,group['R']['hit'])})
                for arm,d in group.items():
                    for j,seed in enumerate(seeds):
                        rows[sub,arm,int(seed),T,h]=[a[j] for a in d.values()]
        if sub==200:
            # Compact full-precision records of the primary time series.
            A=(out[:,:,:,1,33]-out[:,:,:,2,33])/.02
            X=(out[:,:,:,1,32]-out[:,:,:,2,32])/.02
            np.savez_compressed(ROOT/'traces.npz',seeds=seeds,A=A,X=X)
    header='sub arm seed time h'.split()+list(group['R'])
    with (ROOT/'cases.csv').open('w',newline='') as fp:
        w=csv.writer(fp,lineterminator='\n')
        w.writerow(header)
        for key,row in rows.items():
            w.writerow([*key,*[format(v,'.13g') for v in row]])
    changes=[s for s in range(240200,240264) if states[0].get(s)!=states[1].get(s)]
    verdicts=['small' if len(d)<16 else 'pass' if 2*sum(d.values())>=len(d) else 'fail' for d in states]
    valid=(len(changes)<=3 and verdicts[0]==verdicts[1] and
           max(report[f'checks{s}'][k] for s in [100,200] for k in ['energy','norm'])<1e-6)
    report['changes']=changes
    report['decision']=verdicts[1] if valid else 'inconclusive'
    (ROOT/'summary.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(report['decision'],changes)
    for k in ['checks200','200_10_0.01','200_20_0.01','200_10_0.005']:
        print(k,report[k] if k in ['checks200','200_10_0.01'] else report[k]['R'])


if __name__=='__main__':
    main()
