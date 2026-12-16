"""Score fixed-window transport, with no tracking, thresholding or phase selection."""
from pathlib import Path
import csv
import json
import numpy as np

ROOT=Path(__file__).resolve().parent
raw=ROOT/'raw'
names=['R','P','Pb']


def amp(y,n):
    return 2*abs(np.fft.rfft(y,axis=0)[n])/len(y)


def metrics(o):
    Y=o[:,40,1:,0]
    return dict(H1=amp(Y,1).tolist(),H2=amp(Y,2).tolist(),E=float(abs(Y[:,0]-Y[:,1]).max()),
                local=float(abs(Y[:,0]-Y[:,2]).max()),minMass=float(o[:,:41,1,3:5].min()),
                zero=float(abs(o[0,:,1,0]-o[0,:,2,0]).max()),spread=float(np.ptp(Y[:,0])),
                inPhase=Y[0].tolist(),opposite=Y[len(Y)//2].tolist())


def main():
    report,curves={},{}
    with (ROOT/'sweep.csv').open('w',newline='') as fp:
        w=csv.writer(fp,lineterminator='\n')
        w.writerow(['sub','d','radius','kind','k','count',*names,'left','right','moment','A','B',
                    'minA','minB','Y20','min20'])
        for path in sorted(raw.glob('*_*_*_*.npz')):
            d,r,kind,sub=path.stem.split('_')
            p=np.load(path)
            a,stats=p['out'],p['stats']
            n=len(a)
            # Fine main sweep includes the original 32 phases at the even indices.
            b=a[::n//32]
            m=metrics(b)
            if n==64:
                report['dense']=metrics(a)
            report[path.stem]=dict(**m,maxima=stats.max(0).tolist(),energySpread=float(np.ptp(stats[:,3])))
            if sub=='100' and kind=='normal':
                curves[f'd{d}r{r}']=b[:,:,1:,0]
            for k,row in enumerate(a):
                w.writerow([sub,d,r,kind,k,n,*row[40,1:,0],*row[40,1,1:3],row[40,1,5],
                            *row[40,1,3:5],*row[:41,1,3:5].min(0),row[80,1,0],row[:,1,3:5].min()])
    np.savez_compressed(ROOT/'curves.npz',**curves)
    status=[]
    for sub in [50,100]:
        x=report[f'12_3_normal_{sub}']
        y=report[f'12_3_cut_{sub}']
        o=np.load(raw/f'12_3_normal_{sub}.npz')['out']
        flipped=np.load(raw/f'12_3_mirror_{sub}.npz')['out']
        report[f'mirror{sub}']=float(abs(o[::len(o)//32,:,:,0]+flipped[:,:,:,0]).max())
        status.append((x['H2'][0]>=1.e-5 and x['E']>=.001 and x['minMass']>=.5))
        assert x['H2'][1]<1e-9 and x['zero']<1e-9 and y['spread']<1.e-9
        assert report[f'mirror{sub}']<1e-9
    for v in report.values():
        if isinstance(v,dict) and 'maxima' in v:
            assert max(v['maxima'][:2])<1e-6 and v['energySpread']<1.e-10
    x,y=[report[f'12_3_normal_{s}'] for s in [50,100]]
    errors=[abs(x['H2'][0]/y['H2'][0]-1),abs(x['E']/y['E']-1),
            abs(report['dense']['H2'][0]/y['H2'][0]-1)]
    report['relativeErrors']=errors
    assert max(errors)<.01 and status[0]==status[1]
    report['decision']='pass' if status[0] else 'fail'
    (ROOT/'summary.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(report['decision'],errors,report['mirror100'])
    print(y)


if __name__=='__main__':
    main()
