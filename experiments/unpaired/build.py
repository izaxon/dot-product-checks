"""One representative positive control, all 64 cases in the result grid."""
from measure import *
modes=['ordered','shuffled','iid','matched']
points=[]
for kind in ['double','random']:
    for mode in modes:
        matched=mode=='matched'
        prefix='match' if matched else 'ab'
        rows=[r for r in csv.DictReader((here/('matched.csv' if matched else 'ablation.csv')).open())
              if r['kind']==kind and r['mode']==mode and r['dt']=='0.0025']
        assert [int(r['seed']) for r in rows]==list(range(250901,250909))
        index=rows[2]['id']
        z=np.fromfile(here/f'{prefix}{index}x.bin',dtype=np.complex128).reshape(801,64)
        signal=np.sort(abs(z)**2,axis=1)[:,-14:].sum(axis=1)
        assert run((signal>=.5)[:,None]).max()==int(rows[2]['longest'])
        points.append(dict(values=[int(r['longest']) for r in rows],p=np.rint(10000*signal).astype(int).tolist()))
page=(here/'page.html.in').read_text(encoding='utf-8').replace('RESULTS',json.dumps(points,separators=(',',':')))
(here.parent.parent/'docs'/'utan-motfas.html').write_text(page,encoding='utf-8',newline='\n')
