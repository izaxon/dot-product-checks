"""Compile the offline Swedish report from stored trajectories."""
from check import read,root,json,np
from codes import hypotheses
import mistune
repo=root.parents[1]
def text(p):return p.read_text('utf8')
r=read('offset20-2301')
data=dict(q=np.round(r['true'],7).tolist(),p=np.round(r['estimate'],7).tolist(),cases=hypotheses().tolist())
for name,item in read('sparse20')['methods'].items():
    data[name]=[a['path'] for a in item['data']]
article=mistune.create_markdown(plugins=['table'])(text(repo/'docs/tomography.md'))
intro,body=article.split('<h2>',1)
body=('<h2>'+body).replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
out=text(root/'report.html').replace('CSS_HERE',text(repo/'work/particle.css')).replace('INTRO_HERE',intro).replace('BODY_HERE',body).replace('DATA_HERE',json.dumps(data,allow_nan=False,separators=(',',':')))
assert out.count('<table>')==2 and '_HERE' not in out
(repo/'docs/dold-geometri.html').write_text(out,'utf8')
