"""Build the offline report directly from the archived, full-precision traces."""
from pathlib import Path
import numpy as np
import json

root = Path(__file__).resolve().parent
tr = np.load(root/'traces.npz')
data = np.genfromtxt(root/'cases.csv',names=True,dtype=None,encoding='utf-8',delimiter=',')
rows = data[(data['sub']==200)&(data['time']==10)&(data['h']==.01)]
X=tr['X']
ratio=(X[:,:,8:]-X[:,:,:-8])/(2*tr['A'][:,:,:1])
payload = dict(seeds=tr['seeds'].tolist(),curves=ratio.round(6).tolist(),
               median=np.median(ratio,axis=0).round(6).tolist())
for col in ['hit','minM','distance','shape']:
    payload[col] = np.array([rows[rows['arm']==arm][col] for arm in ['R','De','F','P']]).T.round(6).tolist()
html=(root/'report.html').read_text(encoding='utf-8')
(root.parents[1]/'docs'/'knuff-utan-minne.html').write_text(
    html.replace('__DATA__',json.dumps(payload,separators=(',',':'),allow_nan=False)),encoding='utf-8')
