"""Verify the frozen report from archived CSV and NPZ, no compilation needed."""
import json
from pathlib import Path
import math
import numpy as np

p=Path(__file__).resolve().parent
def table(file):
    return np.genfromtxt(p/file,names=True,dtype=None,encoding='utf-8',delimiter=',')

S=json.loads((p/'summary.json').read_text())
d=table('cases.csv')
assert len(d)==31*2*2*2*4
tr=np.load(p/'traces.npz')
assert tr['A'].shape==tr['X'].shape==(31,4,81)
assert np.all(tr['X'][:,:,0]==0)
arms=['R','De','F','P']
assert S['decision']=='pass' and S['changes']==[]
primary=[]
for sub in [100,200]:
    t=table(f'selection{sub}.csv')
    assert np.array_equal(t['seed'],np.arange(240200,240264))
    selected=t[t['time']>=0]
    assert np.array_equal(selected['seed'],tr['seeds'])
    assert np.all((selected['M7']>=.5)&(selected['r']>=.35)&(selected['time']>=80))
    checks=S[f'checks{sub}']
    assert max(checks['norm'],checks['energy'])<1.e-6
    assert checks['derivative']<1.e-7 and checks['residual']<1.e-12
    for T in (10,20):
        for h in (.01,.005):
            rows=d[(d['sub']==sub)&(d['time']==T)&(d['h']==h)]
            result=S[f'{sub}_{T}_{h}']
            for i,arm in enumerate(arms):
                v=rows[rows['arm']==arm]
                assert np.array_equal(v['seed'],tr['seeds'])
                assert (v['A']>0).all()
                assert np.allclose(v['B']/v['A'],v['ratio'])
                transport=(v['ratio']>=.25)&(v['distance']>0)
                hit=transport&(v['minM']>=.5)
                assert np.array_equal(hit,v['hit'])
                assert result[arm]['hit']==hit.sum()
                assert result[arm]['transport']==transport.sum()
                assert np.isclose(result[arm]['ratio'],np.median(v['ratio']))
                if sub==200 and h==.01:
                    j=T*4
                    assert np.allclose(v['A'],tr['A'][:,i,0])
                    assert np.allclose(v['distance'],.02*tr['X'][:,i,j])
                    assert np.allclose(v['B'],(tr['X'][:,i,j]-tr['X'][:,i,j-8])/2)
            if T==10 and h==.01:
                R=rows[rows['arm']=='R']
                P=rows[rows['arm']=='P']
                assert np.all(R['B']>P['B']) and result['vsP']['p']==2**-31
                assert R['hit'].sum()==28 and P['hit'].sum()==1
                primary.append(R['hit'])
assert np.array_equal(*primary)
g=table('regions.csv')
assert np.array_equal(g['seed'],tr['seeds'])
for n in '579':
    assert np.allclose(g['inside'+n]+g['cross'+n]+g['outside'+n],g['total'])
assert np.max(abs(g['total']-R['B']))<2.e-7
assert (g['inside7']>0).all() and (g['inside7']>.5*g['total']).sum()==27
# Verify the unrounded main criteria a second way if rebuilt arrays exist.
for sub in [100,200]:
    path=p/'raw'/f'kicks{sub}.npz'
    if not path.exists():
        continue
    y=np.load(path)['out']
    assert np.max(abs(y[:,0,:,0,:]-y[:,3,:,0,:]))<1e-10
    for i,arm in enumerate(arms):
        P=y[:,i,:41,:3,:32]
        U=np.concatenate([P,P[:,:,:,:6]],axis=3)
        mass=np.lib.stride_tricks.sliding_window_view(U,7,axis=3).sum(4).max(3)/P.sum(3)
        rows=d[(d['sub']==sub)&(d['time']==10)&(d['h']==.01)&(d['arm']==arm)]
        assert np.allclose(mass.min((1,2)),rows['minM'])
print('OK: 64 seeds at two steps, 992 scored rows, 31 matched spatial checks.')
