"""Compile offline chart data and article."""
from check import np,root,read,json,accuracy
import mistune
repo=root.parents[1]
def text(p):return p.read_text('utf8')
data={}
for key,r in (read('sweep80')|read('fit80')).items():
    x=np.array(r['X'])
    gap=np.ptp(x[0])
    rows=[]
    for i,angle in enumerate(r['theta'][:18]):
        delta=np.ptp(r['J'][i])
        rows.append(dict(angle=angle,J=r['J'][i],prob=[accuracy(delta,s) for s in [1e-7,1e-6,1e-5,1e-4]],
                         shift=float(abs(x[i]-x[0]).max()/gap),
                         peak=max(p[0] for p in r['peak'][i]),residual=max(p[0] for p in r['residual'][i])))
    data[key]=rows
article=mistune.create_markdown(plugins=['table'])(text(repo/'docs/weak-probe.md'))
intro,body=article.split('<h2>',1)
body=('<h2>'+body).replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
out=text(root/'report.html').replace('CSS_HERE',text(repo/'work/particle.css')).replace('INTRO_HERE',intro).replace('BODY_HERE',body).replace('DATA_HERE',json.dumps(data,allow_nan=False,separators=(',',':')))
assert out.count('<table>')==3 and '_HERE' not in out
(repo/'docs/svag-puls.html').write_text(out,'utf8')
