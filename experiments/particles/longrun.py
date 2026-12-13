"""Long integration. No forcing, steering, renormalization or damping."""
from ladder import *
from survey import longest
def test(sub):
    x=start(32,[0])
    y=evolve(x,12,frames=2400,sub=sub)
    z,q,p=[a[:,0] for a in y]
    P=abs(z)**2
    M=window(P).max(axis=-1)
    c=P@np.exp(2j*np.pi*np.arange(32)/32)
    pos=np.unwrap(np.angle(c))*32/(2*np.pi)
    first,last=longest(M>=.5)
    record=dict(sub=sub,first=first/2,last=last/2,
          drift=float(np.ptp(H(y,12))),norm=float(np.max(abs(P.sum(axis=1)-1))),
          minima=[float(np.min(M[i:i+201])) for i in range(0,2400,200)],
          avg=[float(np.mean(M[i:i+201])) for i in range(0,2400,200)],
          pos=pos[::200].tolist(),minMod=float(np.min(abs(c)[600:])))
    print(record,flush=True)
    return record,M,pos,P
if __name__=='__main__':
    a,m1,x1,p1=test(48)
    b,m2,x2,p2=test(96)
    out=dict(coarse=a,fine=b,mass=m2.tolist(),P=np.round(p2,9).tolist(),
        disagreement=[float(np.max(abs(p2[i:i+201]-p1[i:i+201]))) for i in range(0,2400,200)])
    (root/'longrun.json').write_text(json.dumps(out,separators=(',',':')))
