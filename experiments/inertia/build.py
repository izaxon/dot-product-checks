"""Build the standalone report from the saved simulation series."""
from pathlib import Path
import mistune,json
root=Path(__file__).resolve().parent
repo=root.parents[1]
def read(p):return p.read_text(encoding='utf8')
d=json.loads(read(root/'replay96.json'))
small={k:d[k] for k in ('slope','seeds')}
for key in ('live','replay','frozen'):small[key]=dict(series=d[key]['series'])
page=mistune.create_markdown(plugins=['table'])(read(repo/'docs/inertia.md'))
intro,body=page.split('<h2>',1)
body=('<h2>'+body).replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
s=read(root/'report.html').replace('CSS_HERE',read(repo/'work/particle.css')).replace('INTRO_HERE',intro).replace('BODY_HERE',body).replace('DATA_HERE',json.dumps(small,separators=(',',':'),allow_nan=False))
assert '_HERE' not in s and s.count('<table>')==2
(repo/'docs/troghet.html').write_text(s,'utf8')
