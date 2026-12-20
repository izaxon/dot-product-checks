"""Generate one self-contained, Swedish offline view from 27L and 27P measurements."""
from linear import dotname
from blind import decode,hits
from common import *
from base64 import b64encode
from statistics import median

def payload():
    n=128
    seed=276001
    z,q,r=data(dotname(n,seed,'+',.0025),n)
    assert len(z)==385
    signs,axis=decode(z[192],z[193])
    shuffled=gen(seed,n,43).permutation(signs)
    delta=z[193]-z[192]
    d=delta*np.exp(-.5j*np.angle(np.sum(delta**2)))
    frames=[]
    for j in sorted(set(range(0,385,4))|{1,2,193}):
        E=edges(getG(q[j]))
        packed=b64encode(np.array(sorted(E),dtype=np.uint8).tobytes()).decode('ascii')
        frames.append([j/2,int(r[j,1]),packed,hits(signs,E)])
    reading=next(i for i,f in enumerate(frames) if f[0]==96.5)
    assert frames[0][3]==95 and frames[reading][3]==189 and frames[-1][3]==181
    assert len(edges(getG(q[-1]))-edges(getG(q[193])))==12
    panel=[]
    for size in (128,512):
        a=[x for x in read('outside.csv') if int(x['n'])==size]
        assert len(a)==16
        panel.append([size,sum(float(x['atRead'])>=.95 for x in a),sum(float(x['prediction'])>=.95 for x in a),
                      sum(int(x['newRight']) for x in a),sum(int(x['newLinks']) for x in a)])
    test=read('transfer.csv')
    paired=[]
    for size in (256,1024,2048):
        def stats(normal):
            a=[x for x in test if int(x['normalized'])==normal and int(x['n'])==size and float(x['h'])==.0025]
            assert len(a)==12
            return [median(float(x['score']) for x in a),sum(float(x['score'])>=.95 for x in a)]
        paired.append([size,stats(0),stats(1)])
    return dict(frames=frames,read=reading,signs=signs.astype(int).tolist(),mix=shuffled.astype(int).tolist(),
                delta=np.round(np.array([d.real,d.imag]).T,8).tolist(),panel=panel,paired=paired)
if __name__=='__main__':
    data0=json.dumps(payload(),ensure_ascii=False,separators=(',',':'),allow_nan=False)
    template=(here/'page.html.in').read_text(encoding='utf-8')
    assert template.count('@DATA@')==1
    output=here.parent.parent/'docs'/'vagen-valjer-grannar.html'
    output.write_text(template.replace('@DATA@',data0),encoding='utf-8',newline='\n')
    print('wrote',output,output.stat().st_size)
