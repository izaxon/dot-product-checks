"""An exact nonvanishing certificate for each integer m through LIMIT."""
from leading import Q,leading
from math import factorial,prod,isqrt
from pathlib import Path
import json

LIMIT=256
P=1000000007
def run():
    assert not any(P%d==0 for d in range(2,isqrt(P)+1))
    residues=[]
    exact=[]
    for m in range(1,LIMIT+1):
        field=leading(m,2,P)
        assert field['coef']
        residues.append(field['coef'])
        if m<=16:
            r=leading(m)
            assert all(v.numerator*pow(v.denominator,-1,P)%P==field[k] for k,v in r.items())
            assert r['chain']==Q((-2)**m,factorial(m))*prod(1-Q(1,x*x+4) for x in range(1,m+1))
            exact.append(dict(m=m,order=2*m+2,values={k:str(v) for k,v in r.items()},
                              atUnit=float(r['coef']),atOriginal=float(r['coef']*Q(4,5)**(2*m)*Q(7,20)**2)))
        if not m%32:print('checked m through',m,flush=True)
    assert Q(exact[0]['values']['coef'])==-Q(46924,325125)
    data=dict(prime=P,H=2,residues=residues,exact=exact)
    Path(__file__).with_name('sweep.json').write_text(json.dumps(data,indent=2),encoding='utf8')
if __name__=='__main__':run()
