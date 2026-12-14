"""Compile offline article and measured playback."""
from restore import root,json,np,o
import mistune
repo=root.parents[1]
def read(p):return p.read_text('utf8')
data=dict(sweep=json.loads(read(root/'twins20.json')))
data['phase']=np.sign(o.patterns()).tolist()
article=mistune.create_markdown(plugins=['table'])(read(repo/'docs/energy-center.md'))
intro,body=article.split('<h2>',1)
body=('<h2>'+body).replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
out=read(root/'report.html').replace('CSS_HERE',read(repo/'work/particle.css')).replace('INTRO_HERE',intro).replace('BODY_HERE',body).replace('DATA_HERE',json.dumps(data,allow_nan=False,separators=(',',':')))
assert out.count('<table>')==2 and '_HERE' not in out
(repo/'docs/energicentrum.html').write_text(out,'utf8')
