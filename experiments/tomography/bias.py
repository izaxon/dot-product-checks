"""Stress test for the common offset in q, including truly constant maps."""
from offset import np,sys,observe,infer,ANGLE,SIGMA,save

def test(sub):
    rng=np.random.default_rng(2392)
    offsets=np.array([-.35,-.2,.2,.35])
    q=np.repeat(offsets,6)[:,None]+rng.uniform(-1,1,(24,32))*np.repeat(.4-abs(offsets),6)[:,None]
    q[::6]=offsets[:,None]
    obs,e,m=observe(q,sub,ANGLE)
    obs+=SIGMA*rng.standard_normal(obs.shape)
    initial,paths=infer(obs,sub,ANGLE)
    out=[]
    for i,base in enumerate(offsets):
        v=slice(i*6,(i+1)*6)
        row=dict(offset=base,early=float(np.sqrt(np.mean((initial[v]-q[v])**2))),
                 estimate=paths[-1][v].mean(1).tolist(),truth=q[v].mean(1).tolist(),
                 final=float(np.sqrt(np.mean((paths[-1][v]-q[v])**2))))
        print(base,row['early'],row['final'],row['estimate'][0],flush=True)
        out.append(row)
    save('bias'+str(sub),out)
if __name__=='__main__':test(int(sys.argv[1]))
