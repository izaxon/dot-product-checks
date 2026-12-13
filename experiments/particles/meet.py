"""An external phase ramp applied AFTER spontaneous formation on 64 rungs."""
from ladder import *
from double import two
def evaluate(sub):
    x=evolve(start(64,[211]),24,frames=600,sub=sub)
    z,q,p=[a[-1,0] for a in x]
    dist=abs((np.arange(64)-45+32)%64-32)
    kicks=np.array([0,1,2,3,4,5,6])
    U=np.exp(-1j*2*np.pi*kicks[:,None]*dist/64)
    inputs=(U*z,np.tile(q,(len(U),1)),np.tile(p,(len(U),1)))
    Y=evolve(inputs,24,frames=260,sub=sub)
    P=abs(Y[0])**2
    best,centers=two(P)
    M=window(P).max(axis=-1)
    results=[]
    for j,k in enumerate(kicks):
        r=dict(k=int(k),peakTime=float(M[:161,j].argmax()/2),peak=float(max(M[:161,j])),
               pairMin=float(best[:161,j].min()),finalPair=float(best[-1,j]),
               finalMass=float(M[-1,j]),energy=float(H(inputs,24)[j]))
        results.append(r)
        print(k,np.round([r[b] for b in ['peakTime','peak','pairMin','finalPair']],3),centers[::40,j].tolist(),flush=True)
    return dict(cases=results,drift=float(np.ptp(H(Y,24),axis=0).max())),P,best,M

if __name__=='__main__':
    a,p,_,_=evaluate(48)
    b,P,m,M=evaluate(96)
    obj=dict(coarse=a,fine=b,errAt40=abs(P[:81]-p[:81]).max(axis=(0,2)).tolist(),
             P=np.round(P.transpose(1,0,2),8).tolist(),pair=m.T.tolist(),mass=M.T.tolist())
    (root/'meet.json').write_text(json.dumps(obj,separators=(',',':'),allow_nan=False))
