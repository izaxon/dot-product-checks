"""Taylor coefficients of the spatial third moment, without a Fourier cutoff."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
import json
from probes import four,kernel
from inverse import add,neg,root

def coefficients(seeds,model,order):
    field=[{k:Q(1) for p in seeds for k in (p,neg(p))}]
    @lru_cache(None)
    def rate(p,q):
        return kernel(p,q,model)
    square=[]
    out=[]
    for n in range(order+1):
        sq=defaultdict(Q)
        new=defaultdict(Q)
        for j in range(n+1):
            for p,a in field[j].items():
                for q,b in field[n-j].items():
                    r=add(p,q)
                    sq[r]+=a*b
                    if n<order and r!=(0,0):
                        new[r]+=a*b*rate(p,q)
        square.append(sq)
        out.append(sum(a*square[n-j].get(neg(p),0) for j in range(n+1)
                       for p,a in field[j].items()))
        field.append({p:a/(2*n+2) for p,a in new.items() if a})
    return out

if __name__=='__main__':
    data=[]
    for seeds in [[four[0],four[2]],four[:3],four]:
        for model in ['euler','mod3']:
            c=coefficients(seeds,model,7)
            print(seeds,model,list(map(str,c)),flush=True)
            if model=='euler':assert not any(c)
            else:
                index={2:5,3:3,4:1}[len(seeds)]
                expected={2:Q(-235827936,17265625),3:Q(-39456,1625),4:Q(432,13)}
                assert not any(c[:index]) and c[index]==expected[len(seeds)]
            data.append(dict(seeds=seeds,model=model,coefficients=list(map(str,c))))
    (root/'series.json').write_text(json.dumps(data,indent=2))
