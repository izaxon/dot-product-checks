"""Second implementation. Exact antisymmetry, a rotating frame, NumPy only."""
from pathlib import Path
import numpy as np
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'particles'))
from ladder import rhs, step, start

root = Path(__file__).resolve().parent


def instantaneous(z):
    # Two distinct edge classes in the antisymmetric sector.
    # Solve q cosh(q)^2=h by Newton applied to that product.
    d = z-np.roll(z,-1)
    h = np.r_[12*abs(z)**2,3*abs(d)**2]
    q = .5*np.arcsinh(2*h)
    for _ in range(6):
        c = np.cosh(q)
        q -= (q*c*c-h)/(c*c+q*np.sinh(2*q))
    if np.max(abs(q*np.cosh(q)**2-h))>1.e-12:
        raise ArithmeticError()
    return q


def reduced(x):
    z, = x
    q = instantaneous(z)
    d = z-np.roll(z,-1)
    v = (1-.5*np.tanh(q[32:]))*d
    return (-1j*(v-np.roll(v,1)-np.tanh(q[:32])*z),)


def test():
    z,q,p = [v[0] for v in start(32,[240100])]
    for arm in ['R','De','D0']:
        u = (z,) if arm=='R' else (z,q if arm=='D0' else instantaneous(z),p)
        data = np.load(root/'raw'/f'{arm}_-1_100.npz')['P'][0]
        error = 0.
        for k in range(1,101):
            for _ in range(100):
                u = step(reduced,u,.005) if arm=='R' else step(rhs,u,.005,12.)
            error = max(error,np.max(abs(abs(u[0])**2-data[k])))
        print(arm,'max absolute intensity discrepancy',error,flush=True)
        assert error<1.e-5


if __name__=='__main__':
    test()
