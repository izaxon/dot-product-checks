"""Generate a self-contained replay from the archived observables."""
import json
from analyse import root,read

traces={}
for row in read('ladder'):
    rows=traces.setdefault(row['L'],[])
    assert int(row['t'])==len(rows)==int(row['changes'])
    rows.append([int(row[k]) for k in ('probeSide','changed','bipartite','smaller','larger','diameter')])
series=[]
for f in ('ladder','brick','matching'):
    series.append([[int(r['n']),float(r['base']),float(r['mean'])] for r in read('summary')
                   if r['family']==f and int(r['t'])==2*int(r['n'])])
html=(root/'lab.html.in').read_text(encoding='utf-8')
html=html.replace('TRACE_JSON',json.dumps(traces,separators=(',',':'))).replace('DATA_JSON',json.dumps(series))
(root.parents[1]/'docs/vagen-som-skrivs.html').write_text(html,encoding='utf-8')
