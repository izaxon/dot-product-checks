"""Embed measured events and tested classifications for offline use."""
import csv
import json
from pathlib import Path
root = Path(__file__).resolve().parent

def read(name):
    with (root/(name+".csv")).open() as f:
        return list(csv.DictReader(f))

def key(r):
    return r['kind']+'-'+r['s']+'-'+r['p']

proof={key(r): r["near"]+'-'+r["far"] for r in read('chains')}
data={}
for r,m in zip(read('turns'),read('scores'),strict=True):
    k=key(r)
    assert k==key(m) and r['valid']=='1'
    data[k]=[r['a'],r['b'],r['soloA'],r['soloB'],m['outcome'],r['contact'],proof.get(k,'')]
assert len(data)==829
page=(root/'lab.html.in').read_text(encoding="utf-8")
assert page.count('MEASURED')==1
(root.parents[1]/'docs'/'rytm.html').write_text(
    page.replace('MEASURED',json.dumps(data,separators=(',',':'))),
    encoding='utf-8',newline='\n')
