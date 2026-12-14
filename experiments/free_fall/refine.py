"""What part of the spread comes from the nearest-neighbour dispersion?
Only the held field is considered when changing the kinetic operator.
"""
from orientation import *
def compare(z,h):
    z=z/np.linalg.norm(z)
    # h denotes sample spacing. Phase per link h*k, hopping coefficient c/h^2.
    a=np.vdot(z[:-1],z[1:]).real
    b=np.vdot(z[:-2],z[2:]).real
    first=2*a
    second=(8*a-2*b)/3
    assert abs(first-2+np.vdot(np.diff(np.r_[0,z,0]),np.diff(np.r_[0,z,0])).real)<1e-12
    t=np.diff(np.r_[0,0,z,0,0],n=2)
    assert abs(second-2+np.vdot(t,t).real/3)<1e-12
    return float(first),float(second)

def numerical(h,w,coeffs):
    # Direct acceleration from the second derivative of the first moment.
    x=np.arange(-int(12/h),int(12/h)+1)*h
    z=np.exp(-x*x/(4*w*w))
    z/=np.linalg.norm(z)
    def H(z):
        return sum(c*(2*z-np.roll(z,j)-np.roll(z,-j))/h**2 for j,c in enumerate(coeffs,1))-F*x*z
    dz=-1j*H(z)
    ddz=-1j*H(dz)
    return 2*float(x@(abs(dz)**2+(z.conj()*ddz).real))/F

def main():
    data=[]
    for h in (1.,.5,.25,.125,.0625):
        row=[]
        for w in (.75,1.5):
            x=np.arange(-int(12/h),int(12/h)+1)*h
            z=np.exp(-x*x/(4*w*w))
            analytic=compare(z,h)
            actual=[numerical(h,w,c) for c in ([1.],[4/3,-1/12])]
            assert max(abs(np.array(actual)-analytic))<1e-8
            row.append(analytic)
        gap=abs(np.diff(row,axis=0)[0])
        data.append(dict(h=h,slopes=row,gap=gap.tolist()))
        print(h,row,gap)
    cases=json.loads((root/'starts96.json').read_text())['profiles']
    extra=[]
    for width in (7,11,32):
        vals=[]
        for p in cases:
            z=np.array(p['real'])+1j*np.array(p['imag'])
            if width<32:z=z[16-width//2:17+width//2]
            z*=np.exp(-1j*np.arange(len(z))*np.angle(np.vdot(z[:-1],z[1:])))
            vals.append(compare(z,1))
        extra.append(dict(width=width,values=vals))
        print('same phase preparation',width,np.ptp(vals,axis=0)/np.mean(vals,axis=0))
    return dict(gaussian=data,profiles=extra)
if __name__=='__main__':
    (root/'refine.json').write_text(json.dumps(main(),indent=2,allow_nan=False))
