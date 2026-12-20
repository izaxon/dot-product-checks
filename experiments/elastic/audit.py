"""Recompute the report from CSV files only. No snapshots or compiled solver needed."""
from pathlib import Path
import csv,math
from statistics import median
from functools import lru_cache

def number(s):
    try:return float(s)
    except ValueError:return s
@lru_cache(None)
def table(name):
    with Path(__file__).with_name(name+'.csv').open() as f:
        return [{k:number(v) for k,v in row.items()} for row in csv.DictReader(f)]

def select(name,**where):
    return [r for r in table(name) if all(r[k]==v for k,v in where.items())]
def med(a,*keys):
    return [round(median(r[k] for r in a if r[k]!=''),6) if any(r[k]!='' for r in a) else None for k in keys]
def count(a,key,threshold=.95):
    return sum(r[key]!='' and r[key]>=threshold for r in a)
def matched(*groups):
    result=list(zip(*groups,strict=True))
    assert all(len({x['seed'] for x in group})==1 for group in result)
    return result
def slope(a,b,k):
    return math.log2(median(x[k] for x in b)/median(x[k] for x in a))
def fraction(a,yes,total):
    return int(sum(r[yes] for r in a)),int(sum(r[total] for r in a))
def regular():
    for name in ['regular','directional','local']:
        for m in sorted(set(r['model'] for r in table(name))):
            a,b=[select(name,n=n,model=m,h=.0025) for n in (128,256)]
            print('shape',m,count(a,'ok'),count(b,'ok'),round(slope(a,b,'distance')-slope(a,b,'d0'),6),
                  med(b,'d0','distance','kept','volume'))
    for n in [64,128]:
        for m in ['U','S']:
            a=select('probes',n=n,model=m)
            print('probe',m,n,count(a,'different',.5),med(a,'different','responseOther','hopsStart','hopsA'))
    for m in ['T','I']:
        for n in [128,256]:
            a=select('null',n=n,model=m)
            print('triangles',m,n,count(a,'ratio',1.1),med(a,'waveD','nullD','ratio'))
    a,b=[select('scale',n=n) for n in (256,512)]
    print('scale',round(slope(a,b,'Wdistance')-slope(a,b,'d0'),6),count(a+b,'ratio',1.1),
          med(b,'d0','Wdistance','Cdistance','initialp8','wavep8','nullp8'))
    for name in ('packets','focus'):
        a=select(name,h=.0025)
        assert all(x['finished']==1 for x in table(name))
        print(name,len(a),count(a,'longest',161),max(x['longest'] for x in table(name)))
    print('passive',fraction(table('passive'),'pairs','initial'),max(x['peak'] for x in table('passive')),
          med(table('return'),'returnTwin','returnRest'),count(table('active'),'keep25'))
    for n in (128,256):
        a,b=[select('speed',n=n,h=.0025,model=m) for m in ['-','U']]
        print('speed',n,sum(r['fraction']<=s['fraction']/2 for r,s in matched(a,b)),med(a,'fraction'),med(b,'fraction'))
def ordered():
    for n in (64,128,256,512,1024):
        base,control=[select('confirm',n=n,h=.0025,model=m) for m in ['+','U']]
        for name in ('confirm','linear'):
            minus,plus=[select(name,n=n,h=.0025,model=m) for m in ['-','+']]
            p=matched(minus,plus,base,control)
            assert len(p)==12
            print(name,n,sum(all(x[k]<=u[k]/2 for k in ('early','late')) for x,y,b,u in p),
                  sum(y['deficit']<=.5*min(b['originalDeficit'],u['deficit']) for x,y,b,u in p),
                  sum(y['veryHigh']>=max(.15,2*u['veryHigh']) for x,y,b,u in p),count(plus,'bipartite'),
                  med(plus,'deficit','veryHigh','veryLow','topPower','participation'),
                  med(minus,'late'),med(control,'late','veryHigh'))
        print('random',n,sum(x['deficit']<=.5*x['randomDeficit'] for x in base),med(base,'randomDeficit'))
    for n in (128,256,512,1024):
        for kind in 'ABC':
            a=select('blind',n=n,kind=kind,h=.0025)
            print('blind',n,kind,count(a,'scoreNow'),count(a,'scoreFuture'),
                  med(a,'scoreNow','scoreFuture','scoreOld','fromA','sameLinksA'),fraction(a,'newRight','newCount'))
    for n in (128,512):
        a=select('outside',n=n)
        print('outside',n,count(a,'atRead'),count(a,'prediction'),
              med(a,'atRead','prediction','randomMean','permuted'),fraction(a,'newRight','newLinks'))
def long_run():
    for n in (64,128,256,512,1024):
        a,b,c=[select('long',n=n,t=t) for t in (0,1536,2048)]
        print('long',n,sum(z['D']>=1.1*x['D'] and z['B']<=.9*x['B'] for x,y,z in matched(a,b,c)),
              count(c,'bipartite'),med(a,'D','B'),med(c,'D','B','gap','veryHigh','veryLow'),
              median(z['count']-y['count'] for x,y,z in matched(a,b,c)))
        for t in ([0,96,768,1536] if n>=512 else [96]):
            x,y=[select('predict',n=n,t=t,mode=m) for m in ('delayed','plain')]
            print('rank',n,t,sum(p['auc']>=.8 and p['auc']>=q['auc']+.1 for p,q in matched(x,y)),count(x,'newAUC',.7),
                  med(x,'auc','precision','newCount','newAUC','newPrecision','twoAUC'),med(y,'auc','precision'))
    def s(t):return slope(select('long',n=512,t=t),select('long',n=1024,t=t),'D')
    print('long slope',s(2048)-s(0))
def other():
    for name in ('mixed','transfer'):
        if not Path(__file__).with_name(name+'.csv').exists():continue
        for n in sorted(set(int(x['n']) for x in table(name))):
            for m in ([n//8,n//2] if name=='mixed' else [n//2]):
                for h in (.0025,.00125):
                    a,b=[select(name,n=n,h=h,normalized=j,**({'degreeTwo':m} if name=='mixed' else {})) for j in (0,1)]
                    for key in (['score','late','future'] if name=='transfer' else ['score']):
                        print(name,n,m,h,key,count(a,key),count(b,key),sum(x[key]<y[key] for x,y in matched(a,b)),med(a,key),med(b,key))
                    if h==.0025:
                        if name=='transfer':
                            for sample in [a,b]:print('extra',med(sample,'random','start','newCount'),fraction(sample,'newRight','newCount'))
                        else:
                            for sample in [a,b]:print('extra',count(sample,'exact'),med(sample,'gap','highest','participation','topPower'))
    for n in [128,512,1024]:
        for t in [0,96]:
            a=select('impact',n=n,t=t,h=.0025)
            print('impact',n,t,sum(x['gain']>=2 and x['changed']>=.1 for x in a),
                  med(a,'gain','changed','tv','farShare'),max(x['restartEdges'] for x in a))
            if Path(__file__).with_name('shadow.csv').exists():
                s=select('shadow',n=n,t=t)
                assert all(abs(x['gain']-y['realGain'])<1e-10 for x,y in matched(a,s))
                print('shadow',n,t,sum(x['fineGain']>=2 and x['fineEdges']>=.1 for x in s),
                      sum(x['resolvedAt']!='' for x in s),count(s,'resolvedEnd'),med(s,'resolvedAt','fineGain','stepGain','roundGain'))
def accuracy():
    keys=['errH','errM','errSum','jump','slopeDiff','violation','matchError']
    maxima=dict.fromkeys(keys,0.)
    for path in sorted(Path(__file__).parent.glob('*.csv')):
        rows=table(path.stem)
        for k in keys:
            if k in rows[0]:maxima[k]=max(maxima[k],max(x[k] for x in rows))
        ties=[r for r in rows if r.get('ties',0)>0]
        if ties:print('ties',path.name,len(ties),max(r['ties'] for r in ties))
    print('maxima',maxima)
    assert maxima['jump']<1e-9 and max(maxima.values())<1e-5
    print('verified',sum(x['total'] for x in table('verify')))
if __name__=='__main__':
    regular();ordered();long_run();other();accuracy()
