"""Previous blind observation -> Gram -> relative triad strengths.
The reconstruction step only uses the triples. The answer is checked afterwards.
"""
import json,sys
from math import isqrt
from fractions import Fraction
from inverse import root,canon,trial,norm,neg,add
sys.path.insert(0,str(root.parent/'recover'))
from recover import recover

def check():
    data=json.loads((root.parent/'recover'/'input.json').read_text())
    observed=['ABG','BCG','CDG','CEH','DEG','DFH','EFG']
    data.insert(0,dict(n=8,triples=[[ord(i)-65 for i in t] for t in observed]))
    output=[]
    for d in data:
        geo=recover(**d)
        a,b,c=geo['gram']
        # Integer factorization for the four recovered metrics here.
        u=isqrt(c);w=isqrt(a*c-b*b)
        assert u*u==c and w*w==a*c-b*b and b%u==w%u==0
        points=[canon(((b*x+c*y)//u,w*x//u)) for x,y in geo['basis']]
        result,_,values=trial(set(points))
        ids={k:j for j,k in enumerate(points)}
        H=[]
        for t,v in values:
            p,q,r=t
            if canon(add(p,q))!=r:q=neg(q)
            r=neg(add(p,q))
            H.append(dict(ids=[ids[canon(p)],ids[canon(q)],ids[canon(r)]],scale=v))
        print(d['n'],result['matched'],result['interior'][-1],flush=True)
        output.append(dict(n=d['n'],gram=geo['gram'],points=points,triads=H))
    # Compare unordered sets and relative rates to independent fixture vectors.
    truth=json.loads((root.parent/'recover'/'truth.json').read_text())
    truth.insert(0,dict(modes=[(2,y) for y in (1,0,-1,-2,-3,-4)]+[(0,1),(0,2)]))
    for row,ref in zip(output,truth,strict=True):
        M=list(map(tuple,ref['modes']))
        assert [norm(p) for p in row['points']]==list(map(norm,M))
        scales=set()
        for item in row['triads']:
            p,q,r=[M[i] for i in item['ids']]
            if canon(add(p,q))!=canon(r):q=neg(q)
            assert canon(add(p,q))==canon(r)
            scales.add(Fraction(p[0]*q[1]-p[1]*q[0])/Fraction(item['scale']))
        assert len(scales)==1 and 0 not in scales
        row['calibration']=str(scales.pop())
    (root/'bridge.json').write_text(json.dumps(output,separators=(',',':')))
if __name__=='__main__':check()
