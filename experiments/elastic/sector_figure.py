"""Generate the manuscript figure from the actual witness using only the standard library."""
from cmath import phase, exp
from pathlib import Path
import json

root = Path(__file__).resolve().parent
raw = json.loads((root/'sector_witness.json').read_text())
z = [complex(*a) for a in raw['z']]
graph = [set() for _ in z]
for i,j in raw['edges']:
    graph[i].add(j)
    graph[j].add(i)
s = {0:1}
todo = [0]
while todo:
    i = todo.pop()
    for j in graph[i]:
        if j not in s:
            s[j] = -s[i]
            todo.append(j)
        assert s[i] != s[j]
n = len(z)
assert len(s)==n
idx = sorted(range(n),key=lambda j:-s[j])
pos = {j:k for k,j in enumerate(idx)}
k = sum(t>0 for t in s.values())
theta = phase(sum(s[j]*a*a for j,a in enumerate(z)))/2
v = [a*exp(-1j*theta) for a in z]
loss = sum((a.imag if s[j]>0 else a.real)**2 for j,a in enumerate(v))/sum(abs(a)**2 for a in z)
L = max(max(abs(a.real),abs(a.imag)) for a in v)
navy,sea,rust='#152c40','#007872','#b04317'
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="960" height="452" viewBox="0 0 960 452" role="img">',
     '<title>All 384 edges cross the partition, but the amplitude axes do not match</title>',
     '<rect width="960" height="452" rx="14" fill="#f3f6f7"/>']
def label(x,y,t,col=navy,sz=17):
    svg.append(f'<text x="{x}" y="{y}" text-anchor="middle" fill="{col}" font-size="{sz}" font-weight="600" font-family="Arial, sans-serif">{t}</text>')
def line(x,y,u,v,col,w=1):
    svg.append(f'<path d="M{x:.2f} {y:.2f} L{u:.2f} {v:.2f}" stroke="{col}" stroke-width="{w}"/>')
label(240,36,'A   ·   Links by group',sz=22)
label(720,36,'B   ·   Wave after the best phase rotation',sz=21)
line(480,22,480,427,'#c7d4da')
for x in (74,554):
    svg.append(f'<rect x="{x}" y="58" width="332" height="332" fill="white" stroke="#c7d4da"/>')
h=332/n
line(74+k*h,58,74+k*h,390,'#b3c5cd')
line(74,58+k*h,406,58+k*h,'#b3c5cd')
for i,j in raw['edges']:
    for a,b in [(i,j),(j,i)]:
        x,y=74+(pos[b]+.5)*h,58+(pos[a]+.5)*h
        color=sea if s[a]>0 else rust
        svg.append(f'<rect x="{x-1.25:.2f}" y="{y-1.25:.2f}" width="2.5" height="2.5" fill="{color}"/>')
label(51,58+k*h/2,'A',sea,20)
label(51,58+(n+k)*h/2,'B',rust,20)
line(554,224,886,224,sea,1.8)
line(720,58,720,390,rust,1.8)
label(907,230,'A',sea,20)
label(743,80,'B',rust,20)
for j,a in enumerate(v):
    x,y=720+151*a.real/L,224-151*a.imag/L
    if s[j]>0: svg.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="3.1" fill="{sea}" opacity=".79"/>')
    else:svg.append(f'<rect x="{x-2.8:.2f}" y="{y-2.8:.2f}" width="5.6" height="5.6" fill="{rust}" opacity=".8"/>')
label(240,426,f'{len(raw["edges"])} of {len(raw["edges"])} links cross between A and B')
label(720,426,f'{100*loss:.2f}% of the squared norm falls off the axes')
svg.append('</svg>')
(root.parent.parent/'docs'/'sector-witness.svg').write_text('\n'.join(svg)+'\n',encoding='utf-8',newline='\n')
