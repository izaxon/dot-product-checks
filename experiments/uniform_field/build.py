"""Compile offline article and measured playback."""
from form import root,json
import mistune
repo=root.parents[1]
def read(p):return p.read_text('utf8')
data=json.loads(read(root/'run96.json'))
options=''.join(f'<option value="{i}">{seed}</option>' for i,seed in enumerate(data['seeds']))
article=mistune.create_markdown(plugins=['table'])(read(repo/'docs/uniform-field.md'))
intro,body=article.split('<h2>',1)
body=('<h2>'+body).replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
out=read(root/'report.html').replace('OPTIONS_HERE',options).replace('CSS_HERE',read(repo/'work/particle.css')).replace('INTRO_HERE',intro).replace('BODY_HERE',body).replace('DATA_HERE',json.dumps(data,allow_nan=False,separators=(',',':')))
assert out.count('<table>')==2 and '_HERE' not in out
(repo/'docs/likformigt-falt.html').write_text(out,'utf8')
