"""The compact version: ONE signed number per cell and a chessboard.

Rule (real numbers):   white cells:  d(phi)/dt = - sum of the neighbours
                       black cells:  d(phi)/dt = + sum of the neighbours
As walkers:  every walker breeds one child on each neighbouring cell at rate 1; a child born on a
white cell gets the opposite sign of its parent, a child born on a black cell the same sign;
plus and minus on the same cell cancel.

Why it works: with psi = (value on white cells) + i * (value on black cells), this is exactly
d(psi)/dt = i A psi, the Schrodinger equation with the grid's neighbour matrix A as (minus) the
Hamiltonian. Neighbours always have opposite colours, so the real part on white cells and the
imaginary part on black cells evolve without ever needing the other half of psi.
"""
import numpy as np
import sim, signed

NX, NY, SX = sim.NX, sim.NY, sim.SCREEN_X
OPEN, PAIRS, ABSORB = sim.OPEN, signed.PAIRS, signed.ABSORB
X, Y = np.arange(NX)[:, None], np.arange(NY)[None, :]
WHITE = ((X + Y) % 2 == 0)


def nb_sum(f):
    return sum(np.where(op, np.roll(f, sh, axis=ax), 0) for ax, sh, op in PAIRS)


def packet(k=np.pi / 4, x0=32.0, sx=9.0, sy=30.0):
    return np.exp(-(X - x0) ** 2 / (4 * sx**2) - (Y - NY / 2 + 0.5) ** 2 / (4 * sy**2) + 1j * k * X) * OPEN


def run_complex(t_end=140.0, dt=0.025):
    """Reference: d(psi)/dt = i A psi with complex numbers (RK4)."""
    psi = packet().astype(complex)
    rhs = lambda p: (1j * nb_sum(p) - ABSORB * p) * OPEN
    screen = np.zeros(NY)
    for _ in range(int(round(t_end / dt))):
        k1 = rhs(psi); k2 = rhs(psi + dt / 2 * k1); k3 = rhs(psi + dt / 2 * k2); k4 = rhs(psi + dt * k3)
        psi = psi + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        screen += np.abs(psi[SX]) ** 2 * dt
    return screen


def run(n_walkers=None, t_end=140.0, dt=0.1, seed=3):
    """One real number (or one signed walker count) per cell. n_walkers=None: real numbers."""
    exact = n_walkers is None
    rng = np.random.default_rng(seed)
    psi = packet()
    phi0 = np.where(WHITE, psi.real, psi.imag)
    scale = 1.0 if exact else n_walkers / np.abs(phi0).sum()
    phi = phi0.copy() if exact else np.rint(phi0 * scale).astype(np.int64)
    keep = np.exp(-ABSORB * dt)
    screen, pop = np.zeros(NY), []
    for _ in range(int(round(t_end / dt))):
        for colour, sign in ((WHITE, -1), (~WHITE, +1)):          # white cells first, then black
            if exact:
                born = nb_sum(phi) * dt
            else:
                mag, sgn = np.abs(phi), np.sign(phi)
                born = sum(np.roll(sgn, sh, axis=ax) * rng.poisson(np.where(op, np.roll(mag, sh, axis=ax), 0) * dt)
                           for ax, sh, op in PAIRS)
            phi = phi + np.where(colour, sign * born, 0)
        phi = phi * keep if exact else np.sign(phi) * rng.binomial(np.abs(phi), keep)
        f = phi / scale
        screen += (f[SX] ** 2 + f[SX - 1] ** 2) * dt                # a white and a black cell side by side
        pop.append(float(np.abs(phi).sum()))
    return dict(screen=screen, pop=np.array(pop))


if __name__ == "__main__":
    import time
    binned = lambda s: s.reshape(-1, 4).sum(1) / s.sum()
    ref = run_complex()
    ex = run(None)
    a, b = binned(ex["screen"]), binned(ref)
    print(f"chessboard rule, real numbers, vs complex wave d(psi)/dt = iA psi: correlation {np.corrcoef(a, b)[0, 1]:.5f}, "
          f"max difference / max {np.abs(a - b).max() / b.max():.4f}")
    print(f"fringe contrast: complex {signed.contrast(ref):.2f}, chessboard {signed.contrast(ex['screen']):.2f}")
    pk = [i for i in range(30, 130) if ref[i] > ref[i - 1] and ref[i] >= ref[i + 1]]
    print("complex-wave fringe peaks at rows", pk)
    for n in (1e6, 1e7, 1e8, 1e9):
        t = time.time(); r = run(int(n))
        print(f"N={n:.0e}: {time.time() - t:.0f}s  correlation {np.corrcoef(binned(r['screen']), b)[0, 1]:.3f}"
              f"  contrast {signed.contrast(r['screen']):.2f}  walkers start {r['pop'][0]:.2e} max {r['pop'].max():.2e}")
