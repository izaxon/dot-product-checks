"""Verify the stored results without a compiler or raw simulation arrays."""
import numpy as np
from pathlib import Path
import json

root = Path(__file__).resolve().parent
def table(name):
    return np.genfromtxt(root/name,delimiter=',',names=True,dtype=None,encoding='utf-8')

s = json.loads((root/'summary.json').read_text())
d = table('sweep.csv')
curves = np.load(root/'curves.npz')
assert len(d)==544 and s['decision']=='pass'
for sub in (50,100):
    for dist,r,kind in [(j,3,'normal') for j in [10,12,16,20,24]]+[
            (12,5,'normal'),(12,3,'mirror'),(12,3,'cut')]:
        v = d[(d['sub']==sub)&(d['d']==dist)&(d['radius']==r)&(d['kind']==kind)]
        assert len(v) in (32,64) and np.array_equal(v['k'],np.arange(len(v)))
        assert np.all(v['count']==len(v))
        profile=table('profiles.csv')[f'radius{r}']
        initial=sum(profile[j]**2 for j in range(-3,4))
        assert np.max(abs(v['B']-initial-v['left']+v['right']))<1e-9
        assert np.max(abs(v['moment']-v['R']+3*(v['left']+v['right'])))<1e-9
        m = s[f'{dist}_{r}_{kind}_{sub}']
        assert max(m['maxima'][:2])<1e-6 and max(m['maxima'][4:])<1e-9
        assert m['energySpread']<1e-11
        for stride in ([2,1] if len(v)==64 else [1]):
            u = v[::stride]
            entry = m if len(u)==32 else s['dense']
            Y = np.column_stack([u['R'],u['P'],u['Pb']])
            phi=2*np.pi*np.arange(len(Y))/len(Y)
            for k in (1,2):
                direct = 2*np.abs(np.exp(-1j*k*phi)@Y)/len(Y)
                assert np.max(abs(direct-entry[f'H{k}']))<1e-12
            assert entry['H2'][1]<1e-9 and abs(Y[0,0]-Y[0,1])<1e-9
            assert abs(np.max(abs(Y[:,0]-Y[:,1]))-entry['E'])<1e-12
            if kind=='normal' and dist==12 and r==3:
                assert entry['H2'][0]>=1.e-5 and entry['E']>=.001
                assert min(u['minA'].min(),u['minB'].min())>=.5
            if kind=='cut':
                assert np.ptp(Y[:,0])<1e-9
            if sub==100 and kind=='normal' and len(Y)==32:
                times = curves[f'd{dist}r{r}']
                assert np.max(abs(times[:,40]-Y))<1e-14
                assert np.max(abs(times[:,80,0]-u['Y20']))<1e-14
                # Every replay trace, for all times, lies in the span of 1,cos,sin.
                M=np.column_stack([np.ones(32),np.cos(phi),np.sin(phi)])
                replay=times[:,:,1]
                assert np.max(abs(M@np.linalg.lstsq(M,replay,rcond=None)[0]-replay))<1.e-9
    assert s[f'mirror{sub}']<1e-9
a,b = [s[f'12_3_normal_{sub}'] for sub in (50,100)]
assert max(abs(a['H2'][0]/b['H2'][0]-1),abs(a['E']/b['E']-1),
           abs(s['dense']['H2'][0]/b['H2'][0]-1))<.01
v=table('variants.csv')
assert len(v)==62
for sub in [50,100]:
    u=v[v['sub']==sub]
    assert len(u)==31 and np.all(u['B']==np.roll(u['A'],-1))
    assert np.max(abs(u['contrastP']))<1e-9
    assert np.min(abs(u['contrastR']))>.001
    assert np.sum(u['minMass']>=.5)==30
print('OK: 544 phase runs, 62 shape comparisons, every replay trace, primary decision.')
