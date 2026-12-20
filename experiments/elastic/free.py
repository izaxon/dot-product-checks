"""27B. Fixed R, two-way exchanges U and downhill crossings S."""
from common import *
sizes=[32,64,128,256]
seeds=range(270001,270017)
def tag(n,seed,model,h,mode):
    return f'free_{n}_{seed}_{model}_{h}_{mode}'
def generate(models=('U','S','R','sphere'),label='free',ns=sizes,ids=seeds,hs=(.005,.0025)):
    jobs=[]
    for n in ns:
        for seed in ids:
            G=graph(seed,n)
            for pick in models:
                mode='sphere' if pick=='sphere' else 'equal'
                model='U' if mode=='sphere' else pick
                source=dump(f'start{seed}_{n}_{mode}',G,initial(seed,n,mode))
                for h in hs:
                    jobs.append((tag(n,seed,model,h,mode),source,model,h,24,12,seed==270001 and n==32 and h==.0025))
    launch(label,jobs,10)
if __name__=='__main__':generate()
