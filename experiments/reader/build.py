"""Generate an offline reader from real neighborhoods and recorded scores."""
from score import read,root
import json,subprocess
examples=json.loads(subprocess.check_output(['node',str(root/'example.cjs')]))
summary=[]
for row in read('summary'):
    t=int(row['t'])
    if t<2:
        continue
    summary.append([t,int(row['n']),int(row['r'] or 0)]+[float(row[k]) for k in ('T1','T2','T64','F1','F2','F64','Q')])
page=(root/'lab.html.in').read_text(encoding='utf-8')
(root.parents[1]/'docs'/'lasa-rummet.html').write_text(page.replace('OBSERVATIONS',json.dumps(examples,separators=(',',':'))).replace('MEASURES',json.dumps(summary,separators=(',',':'))),encoding='utf-8')
