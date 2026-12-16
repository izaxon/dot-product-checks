"""Create the self-contained HTML from the original full-resolution scores."""
import base64
import csv
import json
from pathlib import Path
import numpy as np

root = Path(__file__).resolve().parent
with (root/'cases.csv').open() as fp:
    cases = list(csv.DictReader(fp))
data = []
for arm in ['R','De','D0','L']:
    P = np.load(root/'raw'/f'{arm}_-1_100.npz')['P']
    best = sum(np.roll(P,j,axis=2) for j in range(-3,4)).max(2)/P.sum(2)
    rows = [[int(r['hit']),int(r['mobile']),float(r['start']),float(r['end'])]
            for r in cases if r['arm']==arm and r['sign']=='-1' and r['sub']=='100']
    assert len(rows)==64 and best.shape==(64,801)
    curves = base64.b64encode(np.rint(best*255).astype('u1').tobytes()).decode('ascii')
    data.append(dict(rows=rows,curves=curves))
html = (root/'report.html').read_text(encoding='utf-8')
(root.parents[1]/'docs'/'utan-kantminne.html').write_text(
    html.replace('__DATA__',json.dumps(data,separators=(',',':'))),encoding='utf-8')
