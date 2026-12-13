"""Generate one offline HTML report with measured trajectories."""
import json,mistune
from pathlib import Path
root=Path(__file__).resolve().parent
repo=root.parents[1]
def read(p):return p.read_text('utf8')
doc=read(repo/'docs/interaction.md')
intro,body=mistune.create_markdown(plugins=['table'])(doc).split('<h2>',1)
body=('<h2>'+body).replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
data=json.loads(read(root/'pairs96-48.json'))
small={k:{v['d']:{key:v[key] for key in ('P','w','alone','x','core')} for v in group['cases'] if 'P' in v} for k,group in data.items()}
out=read(root/'report.html').replace('CSS_HERE',read(repo/'work/particle.css')).replace('INTRO_HERE',intro).replace('BODY_HERE',body).replace('DATA_HERE',json.dumps(small,allow_nan=False,separators=(',',':')))
assert out.count('<table>')==3 and '_HERE' not in out
(repo/'docs/vaxelverkan.html').write_text(out,'utf8')
