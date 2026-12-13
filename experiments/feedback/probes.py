"""Short-probe reconstruction on identically prepared copies of the graph."""
from model import *

# Exact short-time cover certificate. Indexing starts at 0.
independent=[0,15,4,14,6,26,1,2,12,28]
blocks=[[0,23,22],[5,16,14],[17,1,13],[18,19,2],[21,15,9],
        [25,26,24],[27,4,3],[28,8,10],[20,6,7],[12,11]]
S=sorted(set(range(n))-set(independent))

def certificate():
    E=set(map(tuple,edges.tolist()))
    assert not any(i in independent and j in independent for i,j in E)
    assert sorted(k for b in blocks for k in b)==list(range(n))
    assert all((i,j) in E for b in blocks for i in b for j in b if i<j)
    assert len(S)==n-len(blocks)==19

def acquire(q,p,g,h=.002):
    z=init(S)[0]
    x=(z,np.tile(q,(len(S),1)),np.tile(p,(len(S),1)))
    data=integrate(x,g,frames=6,spacing=h,sub=12)
    return abs(data[0][1:])**2

def decode(P,h):
    # No access to q,p,z. Select the lower-numbered covered endpoint first.
    shots,receivers=zip(*[(S.index(i),j) if i in S else (S.index(j),i) for i,j in edges])
    T=np.arange(1,7)
    values=P[:,shots,receivers]/(h*T[:,None])**2
    poly=np.linalg.solve(np.vander(T,N=6,increasing=True),values)
    w=np.sqrt(poly[0])
    dw=poly[1]/(h*w)
    assert np.all(abs((1-w)/a)<1)
    q=np.arctanh((1-w)/a)
    p=-dw/(omega*a*(1-np.tanh(q)**2))
    return q,p

def evaluate():
    certificate()
    g=4
    z,q,p=[r[-1,0] for r in integrate(init([0]),g,sub=40)]
    P=acquire(q,p,g)
    np.savez(root/'sensors.npz',sources=S,times=np.arange(1,7)*.002,prob=P)
    qhat,phat=decode(P,.002)
    tests=[]
    for digits in [None,15,13,11,10,9,8]:
        b,c=decode(P if digits is None else P.round(digits),.002)
        tests.append(dict(digits=digits,qError=float(max(abs(b-q))),pError=float(max(abs(c-p))),
                          weightError=float(max(abs(weight(b)-weight(q))))))
    print('inference',tests,flush=True)
    assert tests[0]['pError']<1e-4 and tests[0]['weightError']<1e-7
    # True state vs prediction of a pulse from node 1, which was not a probe.
    # Retain geometry only. Remove the initial wave by external intervention.
    assert 0 not in S
    u=init([0])[0][0]
    inputs=[(u,q,p),(u,qhat,phat),(u,q,-p),(u,q,0*p),(u,0*q,0*p)]
    out=integrate(tuple(np.stack(col) for col in zip(*inputs)),g,frames=80,sub=40)
    actual,pred,neg,stop,fresh=(abs(out[0])**2).transpose(1,0,2)
    diff=dict(pred=tv(actual,pred),reversed=tv(actual,neg),stopped=tv(actual,stop),
              fresh=tv(actual,fresh))
    peaks={k:float(max(v)) for k,v in diff.items()}
    assert peaks['pred']<1e-4
    print('second pulse',peaks,flush=True)
    # Phase conjugation of the original wave is a separate, assumed control.
    # Kick true momenta by -2 * estimated momenta. Geometry is not reset.
    kicks=[p,-p,p-2*phat,p-2*decode(P.round(11),.002)[1],p-2*decode(P.round(9),.002)[1]]
    echo=integrate((np.tile(z.conj(),(len(kicks),1)),np.tile(q,(len(kicks),1)),np.stack(kicks)),g,sub=40)
    ret=abs(echo[0][:,:,0])**2
    print('return',ret[-1].tolist(),flush=True)
    assert ret[-1,2]>.9999
    # An exactly prepared quiet interval. Linear oscillator dynamics after removal.
    waits=np.arange(65)*np.pi/32
    delays=[]
    for drag in (0.,.5):
        qt,pt=release(q,p,waits[:,None],drag)
        freshStart=np.tile(u,(len(waits),1))
        after=integrate((freshStart,qt,pt),g,frames=20,sub=20)
        read=abs(after[0][-1])**2
        reference=abs(integrate(init([0]),g,frames=20,sub=20)[0][-1])**2
        measure=tv(read,reference)
        if not drag:assert max(abs(measure[32:]-measure[:-32]))<1e-10
        print('quiet',drag,measure.min(),measure.max(),measure[::16],flush=True)
        delays.append(measure.tolist())
    report=dict(sources=S,independent=independent,cliques=blocks,tests=tests,
                peaks=peaks,difference={k:v.tolist() for k,v in diff.items()},
                second=dict(actual=actual.tolist(),pred=pred.tolist(),fresh=fresh.tolist()),
                returnSeries=ret.T.tolist(),waits=waits.tolist(),delays=delays,
                estimatedQ=qhat.tolist(),estimatedP=phat.tolist())
    (root/'probes.json').write_text(json.dumps(report,separators=(',',':'),allow_nan=False))

if __name__=='__main__':evaluate()
