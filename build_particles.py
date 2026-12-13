"""Generate the self-contained Swedish report and a reproduction archive."""
import json, zipfile, mistune
from pathlib import Path as P
D=P('experiments/particles')
def read(name):return json.loads((D/(name+'.json')).read_text('utf8'))
def pick(t):return {k:t[k] for k in ('P','pair','rungs') if k in t}
f=read('flight')
meet=read('meet')
info=dict(dynamic=pick(f['dynamic']),static=dict(P=f['static']),long=pick(read('longrun')),
          two=pick(read('double')),meet=[dict(P=p,pair=q) for p,q in zip(meet['P'],meet['pair'])])
info.update({k:pick(t) for k,t in f['branch'].items()})
doc=P('docs/particles.md')
intro,body=mistune.create_markdown(plugins=['table'])(doc.read_text('utf8')).split('<h2>',1)
body=('<h2>'+body).replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
template=P('work/particles.html')
css=P('work/particle.css')
js=P('work/particles.js')
s=template.read_text('utf8').replace('STYLE_HERE',css.read_text('utf8')).replace('INTRO_HERE',intro).replace('BODY_HERE',body).replace('SCRIPT_HERE',js.read_text('utf8')).replace('DATA_HERE',json.dumps(info,allow_nan=False,separators=(',',':')))
assert s.count('<table>')==4 and '_HERE' not in s
P('outputs').mkdir(exist_ok=True)
h=P('outputs/vagpaket.html')
h.write_text(s,'utf8')
with zipfile.ZipFile('outputs/wave-particles.zip','w',compression=zipfile.ZIP_DEFLATED) as z:
    for p in [P('build_particles.py'),template,css,js,doc,h,P('experiments/wave_inverse/answer.json'),P('experiments/wave_inverse/geometry.json'),P('experiments/feedback/model.py')]:
        z.write(p)
    z.write('work/figure13.py')
    if P('outputs/vagpaket.png').exists():z.write('outputs/vagpaket.png')
    for p in sorted(D.iterdir()):
        if p.suffix in ['.py','.json']:z.write(p)
    z.writestr('README.md',doc.read_bytes())
