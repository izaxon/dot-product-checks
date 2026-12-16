"""Exploratory spatial split after the primary result. Uses the 24A integrator."""
import csv
import numpy as np
from prepare import RAW, ROOT
from experiment import setup
from run import state, integrate


def detail(z):
    f,_ = setup(z)
    waves = []
    for h in (0,.01,-.01):
        x = state('R',z*np.exp(1j*h*f))
        wave = integrate('R',x,1,4000,.0025)[0]
        waves.append(wave[3200:].reshape(801,2,32))
    y = np.array(waves)
    P = (abs(y[0])**2).sum(1)
    center = sum(np.roll(P,j,1) for j in range(-3,4)).argmax(1)
    # Both directions use the same moving window, anchored to the unperturbed copy.
    dist = (np.arange(32)[None,:]-center[:,None]+16)%32-16
    yy = y[1:]
    v = np.roll(yy,-1,axis=-1)
    g = 6*abs(yy-v)**2
    q = .5*np.arcsinh(2*g)
    for _ in range(7):
        c = np.cosh(q)
        q -= (q*c*c-g)/(c*c+q*np.sinh(2*q))
    assert np.max(abs(q*np.cosh(q)**2-g))<1e-12
    flux = ((2-np.tanh(q))*(yy.conj()*v).imag).sum(2)
    response = (flux[0]-flux[1])/.02
    def average(x):
        return np.trapezoid(x.sum(1))/800
    def split(r):
        inside = abs(dist)<=r
        dest = np.roll(inside,-1,axis=1)
        return [average(response*m) for m in (inside&dest,inside^dest,~(inside|dest))]
    return [average(response),*split(2),*split(3),*split(4)]


if __name__=='__main__':
    data = np.load(RAW/'packets200.npz')
    tr = np.load(ROOT/'traces.npz')
    assert np.array_equal(data['seeds'],tr['seeds'])
    B = (tr['X'][:,0,40]-tr['X'][:,0,32])/2
    x = np.array([detail(z) for z in data['z']])
    assert np.allclose(x[:,1:].reshape(-1,3,3).sum(2),x[:,:1])
    print('max mismatch',max(abs(x[:,0]-B)))
    print('medians',np.median(x,0),'positive',(x>0).sum(0))
    with (ROOT/'regions.csv').open('w',newline='') as fp:
        w=csv.writer(fp,lineterminator='\n')
        w.writerow(['seed','total']+[k+str(j) for j in [5,7,9] for k in ['inside','cross','outside']])
        for seed,row in zip(data['seeds'],x):
            w.writerow([seed,*row])
