"""Walkers and anti-walkers on the double-slit grid.

Test A (one + plane, one - plane): signed walkers that hop exactly like before and annihilate on meeting.
Test B (two +/- pairs, A and B, coupled in a cycle of four): walkers do not hop; they breed children
in the other plane, and opposite signs on the same cell and plane annihilate.
    an A-walker of sign s at cell x  ->  B-children of sign -s on x (rate deg x), sign +s on each neighbour (rate 1)
    a  B-walker of sign s at cell x  ->  A-children of sign +s on x (rate deg x), sign -s on each neighbour (rate 1)
In the limit of many walkers this is du/dt = L v, dv/dt = -L u, i.e. dpsi/dt = -i L psi with psi = u + i v.
"""
import numpy as np
import sim

NX, NY, SX = sim.NX, sim.NY, sim.SCREEN_X
OPEN = sim.OPEN
DEG = np.zeros((NX, NY))
PAIRS = []
for ax, sh in ((0, 1), (0, -1), (1, 1), (1, -1)):
    op = np.roll(OPEN, sh, axis=ax) & OPEN            # op[x] : cell x and the cell it receives from are both open
    if ax == 0:
        (op[0, :] if sh == 1 else op[-1, :])[...] = False
    else:
        (op[:, 0] if sh == 1 else op[:, -1])[...] = False
    DEG += op
    PAIRS.append((ax, sh, op))
ABSORB = sim.absorber()


def breed(src, dst, sign_self, dt, rng, exact):
    """dst += sign_self * deg * src * dt  -  sign_self * (sum over neighbours of src) * dt, as births."""
    mag, sgn = np.abs(src), np.sign(src)
    if exact:
        dst += sign_self * DEG * src * dt
        for ax, sh, op in PAIRS:
            dst -= sign_self * np.where(op, np.roll(src, sh, axis=ax), 0) * dt
        return
    dst += sign_self * sgn * rng.poisson(mag * DEG * dt)
    for ax, sh, op in PAIRS:
        # walkers on the neighbour cell (rolled into place) each have one child here at rate 1
        nb_mag, nb_sgn = np.roll(mag, sh, axis=ax), np.roll(sgn, sh, axis=ax)
        dst -= sign_self * nb_sgn * rng.poisson(np.where(op, nb_mag, 0) * dt)


def die(a, dt, rng, exact):
    keep = np.exp(-ABSORB * dt)
    if exact:
        a *= keep
    else:
        a[...] = np.sign(a) * rng.binomial(np.abs(a), keep)


def run(n_walkers, t_end=140.0, dt=0.1, seed=3, k=np.pi / 4, x0=32.0, sx=9.0, sy=30.0, snap_every=None):
    """n_walkers = None gives the deterministic limit (real numbers instead of counts)."""
    exact = n_walkers is None
    rng = np.random.default_rng(seed)
    x, y = np.arange(NX)[:, None], np.arange(NY)[None, :]
    psi = np.exp(-(x - x0) ** 2 / (4 * sx**2) - (y - NY / 2 + 0.5) ** 2 / (4 * sy**2) + 1j * k * x) * OPEN
    scale = 1.0 if exact else n_walkers / (np.abs(psi.real).sum() + np.abs(psi.imag).sum())
    if exact:
        A, B = psi.real.copy(), psi.imag.copy()
    else:
        A, B = np.rint(psi.real * scale).astype(np.int64), np.rint(psi.imag * scale).astype(np.int64)
    screen = np.zeros(NY)
    amap = np.zeros((NX, NY))
    pop, snaps = [], []
    steps = int(round(t_end / dt))
    for n in range(steps):
        breed(B, A, +1, dt, rng, exact)      # dA/dt = +L B
        die(A, dt, rng, exact)
        breed(A, B, -1, dt, rng, exact)      # dB/dt = -L A
        die(B, dt, rng, exact)
        inten = (A.astype(float) ** 2 + B.astype(float) ** 2) / scale**2
        screen += inten[SX] * dt
        amap += inten * dt
        pop.append(float(np.abs(A).sum() + np.abs(B).sum()))
        if snap_every and n % snap_every == 0:
            snaps.append((A.copy(), B.copy()))
    return dict(screen=screen, amap=amap, pop=np.array(pop), scale=scale, snaps=snaps)


def contrast(screen):
    """Fringe contrast between the central peak and the two minima next to it."""
    sn = screen / screen.sum()
    pk, mn = sn[76:84].mean(), (sn[62:68].mean() + sn[91:97].mean()) / 2
    return (pk - mn) / (pk + mn)


if __name__ == "__main__":
    import os
    import time
    os.makedirs(sim.CACHE, exist_ok=True)
    ex = run(None)
    np.save(f"{sim.CACHE}/four_exact_screen.npy", ex["screen"])
    exn = ex["screen"] / ex["screen"].sum()
    print(f"many-walker limit (real numbers): contrast {contrast(ex['screen']):.2f}")
    for n in (1e6, 1e7, 1e8, 1e10):
        t = time.time()
        r = run(int(n))
        np.savez(f"{sim.CACHE}/four_{int(np.log10(n))}.npz", screen=r["screen"], amap=r["amap"], pop=r["pop"])
        print(f"N={n:.0e}: {time.time() - t:.0f}s  correlation with the limit {np.corrcoef(r['screen'] / r['screen'].sum(), exn)[0, 1]:.3f}"
              f"  contrast {contrast(r['screen']):.2f}  walkers start {r['pop'][0]:.2e} max {r['pop'].max():.2e}")
    print(f"without annihilation the walker count doubles every {np.log(2) / 8:.3f} time units")
