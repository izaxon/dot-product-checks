"""Compile offline report with held-out forecasts, error bars and the hidden-mode probe."""
from check import np,root,read,errors,json
import mistune
repo=root.parents[1]
def text(p):return p.read_text('utf8')
data={'probe':read('blind')}
for name in ['replica','forecast']:
    r=read(name+'96')
    rows=[]
    for k,item in enumerate(r['scores']):
        row={key:x.tolist() for key,x in errors(r,k).items()}
        row['memory']=[v['points'] for v in item['models']['DJ']]
        rows.append(row)
    data[name]=rows
article=mistune.create_markdown(plugins=['table'])(text(repo/'docs/memory.md'))
intro,body=article.split('<h2>',1)
body=('<h2>'+body).replace('<table>','<div class="scroll"><table>').replace('</table>','</table></div>')
out=text(root/'report.html').replace('CSS_HERE',text(repo/'work/particle.css')).replace('INTRO_HERE',intro).replace('BODY_HERE',body).replace('DATA_HERE',json.dumps(data,allow_nan=False,separators=(',',':')))
assert out.count('<table>')==2 and '_HERE' not in out
(repo/'docs/tva-tal-med-minne.html').write_text(out,'utf8')
