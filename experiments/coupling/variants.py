"""Post hoc shape sensitivity. Each prepared core comes from a 24B packet."""
import csv
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from run import N, ROOT, RAW, dll


def export():
    # Keep the actual inputs in Git so 24B need not be simulated again.
    data=np.load(ROOT.parent/'impulse'/'raw'/'packets200.npz')
    profiles=[]
    for z in data['z']:
        assert abs(z[:32]+z[32:]).max()<1.e-10
        center=sum(np.roll(abs(z[:32])**2,j) for j in range(-3,4)).argmax()
        u=z[(center+np.arange(-3,4))%32]
        u=u*np.exp(-1j*np.angle(u[3]))/np.linalg.norm(u)
        profiles.append(u)
    np.savetxt(ROOT/'cores.csv',np.c_[data['seeds'],np.real(profiles),np.imag(profiles)],
               delimiter=',',header='seed,'+','.join(f'{a}{i}' for a in ('real','imag') for i in range(7)),comments='')


def pair(args):
    a,b,p,sub=args
    u,v=np.zeros((2,N),complex)
    u[np.arange(-3,4)]=a
    v[np.arange(9,16)]=b
    z=np.stack([u+v,u*np.exp(1j*p)+v])
    z=np.c_[z,-z]/np.sqrt(2.)
    inp=np.ascontiguousarray(np.c_[z.real,z.imag])
    out,stats=np.empty((81,4,7)),np.empty(6)
    if dll.pairRun(0,12,0,sub,inp,out,stats):
        raise ArithmeticError()
    assert stats[:2].max()<1.e-6 and np.max(abs(out[0,:,6]-out[0,0,6]))<1.e-12
    return out


if __name__=='__main__':
    if not (ROOT/'cores.csv').exists():
        export()
    d=np.loadtxt(ROOT/'cores.csv',delimiter=',',skiprows=1)
    seeds=d[:,0].astype(int)
    z=d[:,1:8]+1j*d[:,8:]
    assert np.max(abs((abs(z)**2).sum(1)-1))<1e-12
    RAW.mkdir(exist_ok=True)
    with ThreadPoolExecutor(max_workers=16) as pool, (ROOT/'variants.csv').open('w',newline='') as fp:
        w=csv.writer(fp,lineterminator='\n')
        w.writerow(['sub','A','B','minMass','contrastR','contrastP','contrastLocal','maxReplayDelta'])
        for sub in [50,100]:
            args=[(a,b,p,sub) for a,b in zip(z,np.roll(z,-1,axis=0)) for p in np.arange(4)*np.pi/2]
            out=np.array(list(pool.map(pair,args))).reshape(len(z),4,81,4,7)
            np.save(RAW/f'variants{sub}.npy',out)
            y=out[:,:,40,1:,0]
            m=out[:,:,:41,1,3:5].min((1,2,3))
            contrast=(y[:,0]-y[:,1]+y[:,2]-y[:,3])/4
            delta=abs(y[:,:,0]-y[:,:,1]).max(1)
            for i,seed in enumerate(seeds):
                w.writerow([sub,seed,seeds[(i+1)%len(seeds)],m[i],*contrast[i],delta[i]])
            print(sub,(m>=.5).sum(),np.median(abs(contrast),0),abs(contrast).max(0),np.median(delta),flush=True)
