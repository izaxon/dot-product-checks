"""Small independent checks on committed tables. No trajectories or compiler needed."""
import json,csv,math
from pathlib import Path
from statistics import median
here=Path(__file__).parent
def read(name):
    with (here/(name+'.csv')).open() as f:return list(csv.DictReader(f))
def numbers(rows,key):return [float(r[key]) for r in rows]
def mx(rows,key):return max(numbers(rows,key))
def count(rows,key,limit):return sum(x>=limit for x in numbers(rows,key))
def check():
    free=read('free');resp=read('response');ab=read('ablation')
    assert (len(free),len(resp),len(ab))==(160,640,144)
    for rs in [free,resp,ab]:
        print('drift',mx(rs,'energyError'),mx(rs,'normError'))
        if rs is ab:rs=[r for r in ab if r['dt']!='0.01']
        assert max(mx(rs,'energyError'),mx(rs,'normError'))<1e-5
    for name in ['graphs','abgraphs']:
        for g in json.loads((here/(name+'.json')).read_text()):
            n=len(g['theta']);adj=[set() for _ in range(n)]
            for i,j in g['edges']:
                assert i!=j and j not in adj[i]
                adj[i].add(j);adj[j].add(i)
            todo=[0];seen={0}
            for i in todo:
                for j in adj[i]-seen:todo.append(j);seen.add(j)
            assert len(seen)==n and sorted(map(len,adj))==dict(cubic=[3]*32,mixed=[2]*16+[4]*16,
                  all=[31]*32,double=[4]*64,random=[4]*64)[g['kind']]
    sparse=[r for r in free if r['kind']!='all']
    fine=[r for r in sparse if r['model']=='Rf']
    assert len(fine)==32 and all(float(r['peak'])>=.5 for r in fine)
    print('gap diff',max(abs(float(x['gap'])-float(y['gap'])) for x,y in zip(fine[::2],fine[1::2])))
    for model in ['Rf','Rc','L','F']:
        for sel in ['all','sparse']:
            a=[r for r in free if r['model']==model and (r['kind']=='all')==(sel=='all')]
            print(sel,model,'peak/run/anyRun/median fraction',mx(a,'peak'),mx(a,'longest'),mx(a,'anyRun'),
                  median(numbers(a,'fraction')),'pair count/run', (count(a,'pairRun',1),mx(a,'pairRun')) if sel=='sparse' else '-')
            assert mx(a,'anyRun')<161
            if sel=='sparse':assert mx(a,'pairRun')<41
    for model in ['R','P']:
        k=[r for r in resp if r['model']==model and r['mode']=='kick']
        c,f=([r for r in k if r['h']==h] for h in ['0.01','0.005'])
        assert len(f)==len(c)==32 and [x['id'] for x in c]==[x['id'] for x in f]
        for x in k:
            a,b,u=[float(x[key]) for key in ['head','tail','total']]
            assert int(x['transport'])==int(a>0 and b>=a/4 and u>0)
        print(model,'positive initial',sum(x>0 for x in numbers(f,'head')),
              'tail among positive',sum(float(r['head'])>0 and float(r['tail'])>=float(r['head'])/4 for r in f),
              'positive total',sum(x>0 for x in numbers(f,'total')),
              'transport',count(f,'transport',1),'both steps',sum(x['transport']==y['transport']=='1' for x,y in zip(c,f)),
              'retain',count(f,'together',1))
    idx={(x['id'],x['mode'],x['h']):float(x['contrast']) for x in resp if x['model']=='R'}
    assert len(idx)==320
    for label in ['pair','start']:
        both=[];deltas=[];values=[]
        for r in fine:
            ok=True
            for key in ['AB','BA']:
                c,f=[idx[r['id'],label+key,h] for h in ['0.01','0.005']]
                delta=abs(c-f)/f
                deltas.append(delta);values.append(f)
                ok=ok and min(c,f)>=.01 and delta<=.05
            both.append(ok)
        print(label,'both',sum(both),'among actual peaks',sum(ok and int(r['pairRun'])>0 for ok,r in zip(both,fine)),
              'min median max',min(values),median(values),max(values),'worst delta',max(deltas))
    for kind in ['double','random']:
        for mode in ['ordered','shuffled','iid']:
            a=[r for r in ab if r['kind']==kind and r['mode']==mode]
            f=[r for r in a if r['dt']=='0.005']
            c=[r for r in a if r['dt']=='0.01']
            assert len(f)==len(c)==8
            print(kind,mode,'peak',mx(f,'peak'),'max run',mx(f,'longest'),mx(c,'longest'),'pass',
                  [x['seed'] for x in f if int(x['longest'])>=161],[x['seed'] for x in c if int(x['longest'])>=161],
                  'median H',median(numbers(f,'initialEnergy')))
            if mode=='ordered' and kind=='double':
                ref=[r for r in csv.DictReader((here.parent/'spectralgap'/'fine.csv').open()) if r['degree']=='3']
                print('reference runs',[(r['run'],s['longest']) for r,s in zip(ref,f)])
                assert all(x['seed']==y['seed'] and (int(x['run'])>=161)==(int(y['longest'])>=161) for x,y in zip(ref,f))
    fit=read('fit');m=read('matched')
    assert len(fit)==16 and len(m)==32
    assert mx(fit,'maxError')<1e-9 and all(int(r['success']) for r in fit)
    assert mx(m,'longest')<161
    assert sum(x>1e-5 for x in numbers(ab,'energyError'))==10
    for dt in ['0.01','0.005','0.0025']:
        sub=[r for r in ab+m if r['dt']==dt]
        assert len(sub)==(48 if dt=='0.01' else 64)
        assert {(r['kind'],r['mode'],r['seed']) for r in sub if int(r['longest'])>=161}=={
           ('double','ordered',str(x)) for x in [250903,250904,250908]}
        print('dt',dt,'drift',mx(sub,'energyError'),mx(sub,'normError'),mx(sub,'meanError'))
        if dt!='0.01':assert max(mx(sub,'energyError'),mx(sub,'normError'))<1e-5
    for r in m:
        ref=next(x for x in fit if x['kind']==r['kind'] and x['seed']==r['seed'])
        assert abs(float(ref['target'])-float(r['initialEnergy']))<1e-9
    for g in json.loads((here/'matchgraphs.json').read_text()):
        assert abs(sum(complex(math.cos(t),math.sin(t))/8 for t in g['theta']))<1e-9
    rho=7/32
    print('15 degree bound',(math.sqrt(rho)*math.cos(math.pi/12)+math.sqrt(1-rho)*math.sin(math.pi/12))**2)
if __name__=='__main__':check()
