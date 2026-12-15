"""Adaptive and predetermined binary patterns for two signed deformations."""
import numpy as np
from itertools import combinations,product
N=16

def hypotheses():
    H=[]
    for j,k in combinations(range(N),2):
        for a,b in product([-1,1],repeat=2):
            h=np.zeros(N,dtype=np.int8)
            h[j]=a;h[k]=b
            H.append(h)
    return np.array(H)

def codebook():
    # A pattern and its negative split the same three groups.
    return (1-2*((np.arange(2**(N-1))[:,None]>>np.arange(N))&1)).astype(np.int8)

def split(S,rows,i):
    v=S[rows,i]
    return [rows[v==a] for a in range(3) if np.any(v==a)]

def score(S,rows):
    M=S[rows]
    a=(M==0).sum(0,dtype=np.int32)
    b=(M==1).sum(0,dtype=np.int32)
    c=len(rows)-a-b
    return a*a+b*b+c*c

def adaptive(S):
    paths=[[] for _ in S]
    def visit(rows):
        if len(rows)<2:return
        i=int(score(S,rows).argmin())
        for j in rows:paths[j].append(i)
        for group in split(S,rows,i):visit(group)
    visit(np.arange(len(S)))
    return paths

def fixed(S):
    paths=[[] for _ in S]
    groups=[np.arange(len(S))]
    while groups:
        cost=np.zeros(S.shape[1],dtype=np.int32)
        for rows in groups:cost+=score(S,rows)
        i=int(cost.argmin())
        new=[]
        for rows in groups:
            for j in rows:paths[j].append(i)
            new.extend(g for g in split(S,rows,i) if len(g)>1)
        groups=new
    return paths

def design():
    H=hypotheses()
    M=codebook()
    S=1+(H@M.T)//2
    return H,M,S,dict(adaptive=adaptive(S),fixed=fixed(S))

if __name__=='__main__':
    H,M,S,plans=design()
    for name,p in plans.items():
        lengths=list(map(len,p))
        print(name,np.bincount(lengths),np.mean(lengths),len(np.unique(sum(p,[]))),max(p,key=len))
