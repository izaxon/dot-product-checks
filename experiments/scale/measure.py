"""Cross-check reconstructed weights and measure a scale defect by FFT."""
from identify import root,norm,Q,json
import runpy
import numpy as np
Flow=runpy.run_path(str(root.parent/'flow-structure-budget.py'))['SpectralFlow']

def wave():
    # Orthogonal additivity on axes and diagonals. No flow weights used.
    d=[0,1]
    for j in range(1,10):
        d.append(2*d[j]+2*d[1]-d[j-1])
    recovered=json.loads((root/'recovered.json').read_text())
    values=[]
    for row in recovered:
        x,y=row['k']
        sigma=d[abs(x)]+d[abs(y)]
        w=Q(row['weight'])
        values.append(sigma*w)
    assert set(values)=={1}
    return dict(count=len(values),axis=d,product=str(values[0]))

def run(n,law,p,q):
    f=Flow(n,0.,[0.,0.])
    if law=='sqg':
        f.inverse_k2=np.sqrt(f.inverse_k2)
    if law=='shell':
        f.inverse_k2[f.k2==97]*=1.05
    z=f.initial(dict(modes=[(*p,2.),(*q,2.)]))
    dz=f.nonlinear(z)
    x,y=p[0]+q[0],p[1]+q[1]
    value=dz[y%n,x%n]
    assert abs(value.imag)<1e-11
    return float(value.real)

def test():
    # Two equal-shape experiments and a third direct measurement.
    cases=[((1,0),(-1,-1)),((9,4),(-5,-13)),((9,4),(0,1))]
    out={}
    for name in ['euler','shell','sqg']:
        coarse,fine=([run(n,name,p,q) for p,q in cases] for n in [96,192])
        assert max(abs(u-v) for u,v in zip(coarse,fine))<1e-11
        out[name]=fine
    assert abs(out['euler'][1]-0.5)<1e-12
    assert abs(out['shell'][1]-0.55)<1e-12
    assert abs(out['shell'][0]-0.5)<1e-12
    assert abs(out['shell'][2]-out['euler'][2]+9*.05/97)<1e-12
    assert abs(out['sqg'][1]/out['sqg'][0]-97**.5)<1e-12
    return dict(cases=cases,derivatives=out)

if __name__=='__main__':
    result=dict(wave=wave(),fft=test())
    print(result)
    (root/'measure.json').write_text(json.dumps(result,indent=2))
