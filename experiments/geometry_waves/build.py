"""Compile the offline report."""
from channel import *
import mistune
repo=root.parents[1]
def read(p):return p.read_text('utf8')
def load(name):return json.loads(read(root/(name+'.json')))
p=load('channel-24-192-1-0')['cases']
small=dict(pair=[{k:v[k] for k in ('waves','geo','shift','tv')} for v in p if 'waves' in v],
 pulse=load('pulse')['24'],static=[v for v in load('twins') if v['H']==512 and v['width']==5])
article=mistune.create_markdown(plugins=['table'])(read(repo/'docs/geometry-waves.md'))
intro,body=article.split('<h2>',1)
body=('<h2>'+body).replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
out=read(root/'report.html').replace('CSS_HERE',read(repo/'work/particle.css')).replace('INTRO_HERE',intro).replace('BODY_HERE',body).replace('DATA_HERE',json.dumps(small,allow_nan=False,separators=(',',':')))
assert out.count('<table>')==4 and '_HERE' not in out
(repo/'docs/geometrivagor.html').write_text(out,'utf8')
