"""Sparse extension, explicitly labeled rows and identifiability on prior data."""
from identify import disk,prime,orbit,norm,root,reduce_row,rows,exact_solve,Q,json

def rot(p):
    x,y=p
    return -y,x
def T(p):
    x,y=p
    return x-y,x+y
def canon(p):
    x,y=p
    return p if y>0 or (y==0 and x>0) else (-x,-y)
def det(p,q):
    return p[0]*q[1]-p[1]*q[0]
def compare(idx,a,b,c,d):
    assert norm(a)*norm(d)==norm(b)*norm(c)
    assert norm(c)*det(a,b)==norm(a)*det(c,d)
    assert norm(c)*sum(x*y for x,y in zip(a,b))==norm(a)*sum(x*y for x,y in zip(c,d))
    r={}
    for p,w in [(a,det(a,b)),(b,-det(a,b)),(c,-det(c,d)),(d,det(c,d))]:
        j=idx[canon(p)]
        r[j]=r.get(j,0)+w
    return r
def sparse():
    e=(1,0)
    pts=disk(100)
    outside=sorted({orbit(p) for p in pts if 2*norm(p)>100 and prime(p)})
    extra=[T(p) for p in outside]
    idx={p:j for j,p in enumerate(pts+extra)}
    basis={}
    for _,r in rows(pts):reduce_row(basis,r)
    base=len(basis)
    plan=[]
    for p in outside:
        a=e if p[1] else rot(e)
        for test in [(a,p,T(a),T(p)),(e,T(e),p,T(p))]:
            assert reduce_row(basis,compare(idx,*test))
            plan.append(test)
    assert len(basis)==len(idx)-2
    x=exact_solve(basis,len(idx))
    assert all(x[j]==2-2*Q(1,norm(k)) for k,j in idx.items())
    # Omit each auxiliary. Even ALL available comparisons leave ambiguity.
    failure=[]
    for q in extra:
        available=pts+[k for k in extra if k!=q]
        b={}
        for _,r in rows(available):reduce_row(b,r)
        null=len(pts)-sum(j<len(pts) for j in b)
        assert null==3
        failure.append(null)
    print('sparse',len(pts),base,len(extra),len(plan),len(basis),failure)
    return dict(baseRank=base,extra=extra,tests=plan,rank=len(basis),freeOnOmission=failure)

def old_cloud(points):
    # Derive h for a set of earlier coordinates plus a connected set of copies.
    # No earlier coupling coefficients, energy weights or kinetic metric are constraints.
    e=(1,0)
    nodes=sorted(set(points+[e,rot(e)]),key=lambda p:(norm(p),-p[0]))
    pts=sorted(set(nodes+[canon(T(p)) for p in nodes]),key=lambda p:(norm(p),-p[0]))
    idx={p:j for j,p in enumerate(pts)}
    b={}
    for p in nodes:
        reduce_row(b,compare(idx,e,T(e),p,T(p)))
        if p!=e:
            a=e if p[1] else rot(e)
            reduce_row(b,compare(idx,a,p,T(a),T(p)))
    assert len(b)==len(pts)-2
    x=exact_solve(b,len(pts))
    w={p:1-x[j]/2 for p,j in idx.items()}
    assert all(w[p]==Q(1,norm(p)) for p in pts)
    return w,len(pts)

def bridge():
    result=[]
    for case in json.loads((root.parent/'law'/'bridge.json').read_text()):
        points=list(map(tuple,case['points']))
        w,size=old_cloud(points)
        b={}
        checked=0
        orientation=None
        for tri in case['triads']:
            i,j,k=tri['ids']
            p,q,r=[points[t] for t in (i,j,k)]
            if canon((p[0]+q[0],p[1]+q[1]))!=r:q=(-q[0],-q[1])
            r=(-p[0]-q[0],-p[1]-q[1])
            assert canon(r)==points[k]
            # Here h = -w. Compare all three signed couplings after recovery.
            row={}
            for t,u,v in [(k,p,q),(i,q,r),(j,r,p)]:
                f=det(u,v)*(w[canon(v)]-w[canon(u)])
                expected=Q(tri['scale'])*Q(case['calibration'])*(Q(1,norm(v))-Q(1,norm(u)))
                if orientation is None and expected:
                    orientation=f/expected
                    assert orientation in (-1,1)
                assert f==(orientation or 1)*expected
                row[t]=f
                checked+=1
            assert sum(row.values())==sum(z*w[points[t]] for t,z in row.items())==0
            den=1
            for z in row.values():den*=z.denominator
            reduce_row(b,{j:int(z*den) for j,z in row.items()})
        print('prior',len(points),size,checked,len(points)-len(b))
        result.append(dict(pairs=len(points),withCopies=size,triads=len(case['triads']),
                           orientation=int(orientation),signedChecks=checked,invariantDimension=len(points)-len(b)))
    return result
if __name__=='__main__':
    report=dict(sparse=sparse(),previous=bridge())
    (root/'sparse.json').write_text(json.dumps(report,indent=1))
