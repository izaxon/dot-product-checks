"""Two real waves with identical intensities, energy and zero initial currents."""
from model import *
from itertools import combinations
def main():
    g=4
    rings=json.loads((prior/'geometry.json').read_text())['links']
    info=[]
    starts=[]
    # Enumerate binary phases on the six-neighbour rings with six sign cuts.
    for i,ring in enumerate(rings):
        if len(ring)!=6:continue
        for r in range(7):
            for subset in combinations(ring,r):
                b=sum((u in subset)!=(v in subset) for u,v in zip(ring,ring[1:]+ring[:1]))
                if r+b!=6:continue
                z=np.zeros(n,complex)
                z[[i]+ring]=1/np.sqrt(7)
                z[list(subset)]*=-1
                starts.append(z)
                info.append(dict(center=i,negative=list(subset),radial=r,rim=b))
    x=(np.array(starts),np.zeros((len(starts),m)),np.zeros((len(starts),m)))
    E0=energy(x,g)[0]
    assert np.max(abs((x[0].conj()*rhs(x,g)[0]).real))==0
    for i in set(d['center'] for d in info):
        select=[j for j,d in enumerate(info) if d['center']==i]
        assert np.ptp(E0[select])<1e-12
        assert np.max(np.ptp(abs(x[0][select])**2,axis=0))==0
    t=np.arange(151)*.01
    z,q,p=trajectory=integrate(x,g,frames=len(t)-1,spacing=.01,sub=10)
    K=curvature(weight(q))[:,:, [d['center'] for d in info]].diagonal(axis1=1,axis2=2)
    assert np.max(abs(K[0]))<1e-13
    report={}
    for j,d in enumerate(info):
        r,b=d['radial'],d['rim']
        c=g*a*a*omega**2*2*(r-b)/(7*np.sqrt(3))
        d.update(coefficient=c,energy=float(E0[j]),at01=float(np.rad2deg(K[10,j])),
                 at025=float(np.rad2deg(K[25,j])),at05=float(np.rad2deg(K[50,j])))
        assert abs(K[1,j]/(.01**2*c)-1)<.01
    center=6
    ring=rings[center]
    ids=[next(j for j,d in enumerate(info) if d['center']==center and set(d['negative'])==set(group))
         for group in (ring,[ring[0],ring[3]])]
    shorter=integrate(tuple(v[ids] for v in x),g,frames=len(t)-1,spacing=.01,sub=5)
    err=np.max(abs(curvature(weight(shorter[1]))[:,:,center]-K[:,ids]))
    assert err<1.e-6
    for j in ids:
        print(info[j], 'extrema',np.rad2deg([K[:,j].min(),K[:,j].max()]), 'at 1',np.rad2deg(K[100,j]))
    errE=np.max(abs(sum(energy(trajectory,g))/E0-1))
    print(len(info),'ring',ring,'drift',errE,'refinement rad',err)
    for r in [2,6]:
        print(r,[(key,min(d[key] for d in info if d['radial']==r),max(d[key] for d in info if d['radial']==r)) for key in ['at01','at025','at05']])
    report.update(t=t.tolist(),all=info,ids=ids,ring=ring,center=center,refine=float(err),energyError=float(errE),
                  angles=np.rad2deg(K[:,ids]).T.tolist(),w=weight(q[:,ids]).transpose(1,0,2).tolist(),
                  wave=(abs(z[:,ids])**2).transpose(1,0,2).tolist())
    (root/'phase.json').write_text(json.dumps(report,separators=(',',':'),allow_nan=False))

if __name__=='__main__':main()
