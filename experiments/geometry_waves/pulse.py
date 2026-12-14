"""Source-free rung packet, compared with exact normal-mode propagation."""
from channel import *
def run(k0,sub=12,n=1024,sigma=14.):
    j=np.arange(n)-n//2
    grid=2*np.pi*np.fft.fftfreq(n)
    om=2*np.sqrt(1+4*K*np.sin(grid/2)**2)
    q=np.exp(-.5*(j/sigma)**2)*np.cos(k0*j)
    Q=np.fft.fft(q)
    signed=np.sign(grid)*om
    signed[n//2]=0
    p=np.fft.ifft(-.5j*signed*Q).real
    def free(y):
        x,v=y
        return 2*v,-2*(x+K*div(diff(x)))
    x=q,p
    track=[]
    panels=[]
    energy=[]
    for i in range(321):
        if i:
            for _ in range(sub):x=step(free,x,.125/sub)
        a,b=x
        e=a*a+b*b+.5*K*(diff(a)**2+np.roll(diff(a)**2,1))
        energy.append(float(e.sum()))
        track.append(float(j@e/e.sum()))
        if i%4==0:panels.append(a[n//2-48:n//2+192].round(6).tolist())
    exact=np.fft.ifft(np.cos(40*om)*Q+2*np.sin(40*om)/om*np.fft.fft(p)).real
    theory=2*K*np.sin(k0)/np.sqrt(1+4*K*np.sin(k0/2)**2)
    result=dict(k=float(k0),speed=(track[-1]-track[0])/40,prediction=float(theory),
        drift=float(np.ptp(energy)/energy[0]),error=float(abs(exact-x[0]).max()),track=track)
    if sub==24:result['panels']=panels
    print({k:v for k,v in result.items() if not isinstance(v,list)})
    return result
if __name__=='__main__':
    peak=np.arccos((1+2*K-np.sqrt(1+4*K))/(2*K))
    data={str(sub):[run(k,sub) for k in (.4,peak,2.)] for sub in (12,24)}
    (root/'pulse.json').write_text(json.dumps(data,separators=(',',':'),allow_nan=False))
