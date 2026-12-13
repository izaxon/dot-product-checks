"""Fixture maker. Save anonymized observations separately from ground truth."""
import random,json
from pathlib import Path
from itertools import combinations
root=Path(__file__).parent
def run():
    data=json.loads((root.parent/'rotation'/'results.json').read_text(encoding='utf8'))
    observations=[];truth=[]
    for row in data['flows'][:3]:
        v=list(map(tuple,row['modes']))
        random.Random(422).shuffle(v)
        keys={p:i for i,p in enumerate(v)}
        edges=[]
        for i,j in combinations(range(len(v)),2):
            x,y=v[i];u,w=v[j]
            if x*w-y*u==0 or (x+u,y+w) not in keys:continue
            k=keys[x+u,y+w]
            if len({x*x+y*y,u*u+w*w,(x+u)**2+(y+w)**2})==3:
                edges.append(sorted((i,j,k)))
        observations.append(dict(n=len(v),triples=sorted(edges)))
        truth.append(dict(modes=v,seeds=row['seeds']))
    for name,payload in [('input',observations),('truth',truth)]:
        (root/(name+'.json')).write_text(json.dumps(payload,separators=(',',':')),encoding='utf8')
if __name__=='__main__':run()
