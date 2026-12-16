"""Offline HTML with one formation movie and all 96 paired tests."""
from pathlib import Path
import base64
import csv
import json
import numpy as np

ROOT = Path(__file__).resolve().parent
with open(ROOT/'response.csv') as f:
    rows = list(csv.DictReader(f))
with open(ROOT/'selection.csv') as f:
    chosen = [r for r in csv.DictReader(f) if r['sub']=='200' and int(r['frame'])>=0]
seed = chosen[0]['seed']
frame = int(chosen[0]['frame'])
heat = ROOT/'heat.bin'
src = ROOT/f'raw/{seed}-200.npz'
if src.exists():
    x = np.load(src)['field'][:frame+1].reshape(-1,4,64)
    density = np.sum(x*x,axis=1)
    heat.write_bytes(np.rint(255*np.sqrt(density/2)).astype('u1').tobytes())
assert heat.stat().st_size==64*(frame+1)
d = np.load(ROOT/'fine.npz')['fine'][:,0]
payload = []
for r,series in zip(rows,d):
    payload.append([int(r['seed']),int(r['source']),int(r['receiver']),int(r['gap']),
                    int(float(r['last'])*4),int(float(r['hit'])*4),
                    (series[:,:2]*1.e5).round(7).tolist()])
html = (ROOT/'report.html.in').read_text(encoding='utf-8')
html = html.replace('HEAT_BYTES',base64.b64encode(heat.read_bytes()).decode())
html = html.replace('ALL_ROWS',json.dumps(payload,separators=(',',':')))
(ROOT.parents[1]/'docs/spontana-par.html').write_text(html,encoding='utf-8')
