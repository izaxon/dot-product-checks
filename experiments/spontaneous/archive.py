"""Compress measured traces without rounding. See verify.py for scoring."""
import csv
import numpy as np
from form import ROOT,RAW


def trace(seed,a,sub,cut):
    with np.load(RAW/f'probe-{seed}-{a}-{sub}-{cut}.npz') as raw:
        out = raw['out']
        # The unperturbed baseline is the same in all four copies.
        assert np.array_equal(out[:, :, 0], np.broadcast_to(out[0,:,0], out[:,:,0].shape))
        Y = out[:,:,1:,0]
        half = (Y[::2]-Y[1::2])/2
        floor = np.minimum.accumulate(out[:,:,:2,3:5].min(axis=(0,2,3)))
        return half,floor,raw['checks'].max(axis=0),raw['deltas'],raw['z'],raw['p']


def archive():
    records = []
    with open(ROOT/'selection.csv') as f:
        for row in csv.DictReader(f):
            if row['sub']!='200' or int(row['frame'])<0:
                continue
            seed,a,b = (int(row[k]) for k in ('seed','a','b'))
            for i,j in [(a,b),(b,a)]:
                fine,floor,check,de,z,p = trace(seed,i,100,0)
                coarse,_,c,_,_,_ = trace(seed,i,50,0)
                cut,_,c2,_,_,_ = trace(seed,i,100,1)
                records.append(dict(keys=[seed,i,j], fine=fine,
                    coarse=coarse[0,:,:2],floor=floor, cut=np.max(abs(cut)),
                    checks=np.maximum.reduce([check,c,c2]), delta=de,z=z,p=p))
    for name in ['fine','coarse','audit']:
        keys = [name] if name!='audit' else ['keys','floor','cut','checks','delta','z','p']
        np.savez_compressed(ROOT/f'{name}.npz',**{k:np.array([r[k] for r in records]) for k in keys})


if __name__ == '__main__':
    archive()
