"""Compare unforced 2-D Euler vorticity sidebands to free lattice waves.
Run from the root with python experiments/unified/probe.py. NumPy only.
The flow integrator has no access to the wave reference or the readout.
"""
import json
from pathlib import Path
import runpy
import numpy as np

HERE = Path(__file__).resolve().parent
Flow = runpy.run_path(str(HERE.parent / 'flow-structure-budget.py'))['SpectralFlow']


def reference(dim, source, tau, width=64):
    """Exact finite periodic lattice solution in the offset coordinates."""
    z = np.zeros((width, width), complex)
    if source == 'single':
        z[0, 0] = 1
    else:
        z[0, -1] = 1 / np.sqrt(2)
        z[0, 1] = (-1 if source == 'odd' else 1) / np.sqrt(2)
    c = 2*np.cos(2*np.pi*np.fft.fftfreq(width))
    omega = c[:, None] + (c[None, :] if dim == 2 else 0)
    return np.fft.ifft2(np.fft.fft2(z)*np.exp(1j*tau*omega))


def tracer_step(flow, base):
    """Fixed velocity, no feedback from the transported tracer."""
    psi = base*flow.inverse_k2
    def physical(a):
        return np.fft.ifft2(a, norm="forward").real
    ux = physical(1j*flow.ky*psi)
    uy = physical(-1j*flow.kx*psi)
    def rhs(a):
        adv = ux*physical(1j*flow.kx*a) + uy*physical(1j*flow.ky*a)
        return -flow.project(np.fft.fft2(adv, norm="forward"))
    def step(a, h):
        b = rhs(a)
        c = rhs(a+h*b/2)
        d = rhs(a+h*c/2)
        e = rhs(a+h*d)
        return a+h*(b+2*c+2*d+e)/6
    return step


def probe(m, dim, source='single', eps=.01, n=None, steps=48, background=1, duration=1):
    """Evolve all resolved modes. Only inspect the wave after each sampled step."""
    n = n or 3*(m+12)
    flow = Flow(n, 0., [0., 0.])
    center_y = m if dim == 2 else 0
    base = np.zeros((n, n), complex)
    base[1, 0] = 1j*background
    if dim == 2:
        base[0, 1] = -1j*background
    neg = (-np.arange(n)) % n
    base += base[np.ix_(neg, neg)].conj()
    assert np.max(abs(flow.rhs(base))) < 1e-10
    w = base.copy()
    # Specify the seed directly. Do not initialize from the reference.
    if source == 'single':
        offsets = [(0, 1)]
    else:
        offsets = [(-1, 1/np.sqrt(2)), (1, (-1 if source == 'odd' else 1)/np.sqrt(2))]
    for x, amp in offsets:
        w[center_y, m+x] += eps*amp
        w[-center_y, -m-x] += eps*amp
    assert np.array_equal(flow.project(w), w)
    passive = (w-base)/eps
    step_tracer = tracer_step(flow, base)
    e0, z0 = flow.energy(w), flow.enstrophy(w)
    r = min(16, m-2, (n-1)//3 - m)
    assert r >= 6 and steps % 4 == 0
    d = np.arange(-r, r+1)
    window = np.ix_((center_y+d) % n, (m+d) % n)
    mirror = np.ix_((-center_y-d) % n, (-m-d) % n)
    samples = []
    drift = 0.
    for i in range(1, steps+1):
        dt = duration/(steps*m)
        w, _ = flow.rk4(w, 0., dt)
        passive = step_tracer(passive, dt)
        if i % (steps//4):
            continue
        drift = max(drift, abs(flow.energy(w)/e0-1), abs(flow.enstrophy(w)/z0-1))
        tau = duration*i / steps
        target = reference(dim, source, tau)
        wave = target[np.ix_(d % 64, d % 64)].copy()
        target[np.ix_(d % 64, d % 64)] = 0
        delta = (w-base)/eps
        gap = np.sqrt(.5*np.sum(abs(delta-passive)**2))
        residual = passive.copy()
        residual[window] -= wave
        residual[mirror] -= wave.conj()
        passive_error = np.sqrt(.5*np.sum(abs(residual)**2)+np.sum(abs(target)**2))
        read = delta[window].copy()
        delta[window] = delta[mirror] = 0
        outside = .5*np.sum(abs(delta)**2)
        tail = np.sum(abs(target)**2)
        # Compare complex vorticity coefficients, with no phase or scale fitting.
        samples.append(dict(tau=tau, error=np.sqrt(np.sum(abs(read-wave)**2)+outside+tail),
                            outside=outside, reference_tail=tail,
                            passive_error=passive_error, flow_passive_gap=gap,
                            axis=np.sum(abs(read[:, r])**2), wave_axis=np.sum(abs(wave[:, r])**2)))
    return dict(m=m, dim=dim, source=source, eps=eps, n=n, steps=steps,
                background=background, radius=r, invariant_drift=drift, samples=samples)


if __name__ == '__main__':
    rows = []
    def add(*args, **kw):
        row = probe(*args, **kw)
        rows.append(row)
        s = row['samples'][-1]
        print(row['dim'], row['m'], row['source'], row['n'], row['steps'],
              'error', s['error'], 'axis', s['axis'], s['wave_axis'], flush=True)
    for dim in [1, 2]:
        for m in [8, 16, 32, 64]:
            add(m, dim)
    for source in ['odd', 'even']:
        for m in [16, 32, 64]:
            add(m, 2, source)
    add(32, 2, background=0)
    add(32, 2, eps=.001)
    add(32, 2, steps=96)
    add(32, 2, n=240)
    add(64, 2, n=252, duration=2, steps=96)
    (HERE/'results.json').write_text(json.dumps(rows, indent=2, allow_nan=False)+'\n')
