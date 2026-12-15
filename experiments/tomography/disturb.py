"""Paired disturbance relative to the same initial wave without the rotation."""
from ring import np,sys,step,ch,K,state,rotate,norm,T,ANGLE,hidden,root,json,save
from edges import maps
from codes import hypotheses,codebook

def compare(q,z,zref,sub):
    u=np.stack([zref,z])
    Q=np.stack([q,q])
    y=u,Q,0*Q,0*Q,0*Q
    def distances():
        z,q,p,a,b=y
        phase=(z[0].conj()*z[1]).sum(1)
        wave=np.sqrt(norm(z[1]-z[0]*(phase/abs(phase))[:,None]))
        geometry=np.sqrt(sum(((r[0]-r[1])**2).mean(1) for r in (q,p,a,b)))
        intensity=.5*abs(abs(z[0])**2-abs(z[1])**2).sum(1)
        return np.stack([wave,geometry,intensity],1)
    results=[distances()]
    for i in range(7*sub):
        y=step(ch.rhs,y,T/sub,1,K,1)
        if i+1 in [sub,7*sub]:results.append(distances())
    return np.stack(results,1)

def run(sub):
    # All 480 cases. Sample one pulse per case at a reproducible position along its path.
    data=json.loads((root/f'sparse{sub}.json').read_text())['methods']
    H=hypotheses()
    M=codebook()
    rng=np.random.default_rng(99)
    out={}
    for name in ['adaptive','fixed','edge']:
        if name=='edge':
            q=maps(2301,96)
            zref=np.zeros_like(q,dtype=complex)
            j=np.arange(len(q))%32
            zref[np.arange(len(q)),j]=1
            z=np.cos(ANGLE)*zref+np.sin(ANGLE)*np.roll(zref,1,1)
        else:
            q=hidden(.3*H)
            mask=M[[rng.choice(row['path']) for row in data[name]['data']]]
            base=state(q)
            zref=base[0]
            z=rotate(base,ANGLE*mask,np.arange(1,32,2))[0]
        allrows=np.concatenate([compare(q[i:i+100],z[i:i+100],zref[i:i+100],sub)
                                for i in range(0,len(q),100)])
        out[name]=dict(median=np.median(allrows,axis=0).tolist(),maximum=allrows.max(0).tolist())
        print(name,out[name]['maximum'],flush=True)
    save('disturb'+str(sub),out)
if __name__=='__main__':run(int(sys.argv[1]))
