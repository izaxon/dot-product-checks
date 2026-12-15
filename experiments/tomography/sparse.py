"""Run every correct path in the full nonlinear equations. A wrong branch excludes the truth."""
from ring import np,sys,save,readout,hidden,ANGLE,SIGMA,T
from codes import design
from math import erfc,sqrt
def cdf(x):return .5*erfc(-x/sqrt(2))

def run(sub):
    H,M,S,plans=design()
    pairs=sorted({(j,i) for paths in plans.values() for j,path in enumerate(paths) for i in path})
    a,b=np.array(pairs).T
    js,e,m=readout(hidden(.3*H[a]),M[b],sub)
    signal=dict(zip(pairs,js))
    threshold=4*T*np.sin(ANGLE)*np.cos(ANGLE)*np.tanh(.3)/16
    out=dict(energy=e,norm=m,threshold=threshold,signals=len(js),methods={})
    for name,paths in plans.items():
        data=[]
        for j,path in enumerate(paths):
            readings=[float(signal[j,i]) for i in path]
            symbols=[int(S[j,i])-1 for i in path]
            data.append(dict(path=path,J=readings,symbols=symbols))
        result=dict(data=data,hist=np.bincount(list(map(len,paths))).tolist(),
                    average=np.mean(list(map(len,paths))),success=[])
        for sigma in [SIGMA/10,SIGMA,2*SIGMA,5*SIGMA]:
            probabilities=[]
            for row in data:
                p=1.
                for J,s in zip(row['J'],row['symbols']):
                    p*=cdf((s*J-threshold)/sigma) if s else cdf((threshold-J)/sigma)-cdf((-threshold-J)/sigma)
                probabilities.append(p)
            result['success'].append(dict(sigma=sigma,mean=np.mean(probabilities),worst=min(probabilities)))
        out['methods'][name]=result
        print(name,result['hist'],result['average'],result['success'],flush=True)
    save('sparse'+str(sub),out)

if __name__=='__main__':run(int(sys.argv[1]))
