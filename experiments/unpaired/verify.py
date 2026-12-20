"""Cross-check early C++ evolution against a direct Newton/RK4 implementation in Python."""
from measure import *
from field import step
def verify():
    checks=[]
    for name,prefix,tag,dt in [('graphs','wave','f',.005),('abgraphs','ab','x',.0025),('matchgraphs','match','x',.0025)]:
        items=json.loads((here/(name+'.json')).read_text())
        for ix in ([0,1,2] if prefix=='wave' else [0,len(items)-1]):
            g=items[ix];n=len(g['theta'])
            dense=g['kind']=='all'
            exact=np.fromfile(here/f'{prefix}{ix}{tag}.bin',dtype=np.complex128).reshape(801,n)
            i,j=np.array(g['edges']).T
            def rhs(z):
                u=z[i]-z[j];q=weights(abs(u)**2)[0]*u
                def scatter(v):return np.bincount(i,v,minlength=n)-np.bincount(j,v,minlength=n)
                return scatter(q.imag)-1j*scatter(q.real)
            z=np.exp(1j*np.array(g['theta']))/np.sqrt(n)
            # Direct dynamics without rotating frame. Smaller step for the dense graph.
            h=.00025 if dense else dt
            for _ in range(round(1/h)):z=step(z,h,rhs)
            err=np.max(abs(z-exact[2]))
            checks.append((prefix,ix,err))
            assert err<1e-8
    print(checks)
if __name__=='__main__':verify()
