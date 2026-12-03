"""Three kinds of walkers, no minus signs. A complex number is written as a + b*w + c*w^2 with
a, b, c >= 0 and w = exp(2*pi*i/3). Because 1 + w + w^2 = 0, one walker of each kind on the same
cell cancels (three-way annihilation). Same leapfrog as signed.py, expressed in births only."""
import numpy as np
import sim, signed
NX, NY, SX = sim.NX, sim.NY, sim.SCREEN_X
DEG, PAIRS, ABSORB = signed.DEG, signed.PAIRS, signed.ABSORB
R3 = np.sqrt(3.0)

def births(pop, rate_self, rate_nb, dt, rng, exact):
    """Children born on the parent's own cell (rate_self * deg) and on each neighbour (rate_nb)."""
    if exact:
        own = pop * DEG * rate_self * dt
        nb = sum(np.where(op, np.roll(pop, sh, axis=ax), 0) for ax, sh, op in PAIRS) * rate_nb * dt
        return own, nb
    own = rng.poisson(pop * DEG * rate_self * dt)
    nb = sum(rng.poisson(np.where(op, np.roll(pop, sh, axis=ax), 0) * rate_nb * dt) for ax, sh, op in PAIRS)
    return own, nb

def run(n_walkers, t_end=140.0, dt=0.1, seed=3, k=np.pi / 4, x0=32.0, sx=9.0, sy=30.0):
    exact = n_walkers is None
    rng = np.random.default_rng(seed)
    x, y = np.arange(NX)[:, None], np.arange(NY)[None, :]
    psi = np.exp(-(x - x0) ** 2 / (4 * sx**2) - (y - NY / 2 + 0.5) ** 2 / (4 * sy**2) + 1j * k * x) * sim.OPEN
    # non-negative coordinates: psi = a + b w + c w^2  with min(a, b, c) = 0
    u, v = psi.real, psi.imag
    b0, c0 = v / R3, -v / R3
    a0 = u + (b0 + c0) / 2
    m = np.minimum(np.minimum(a0, b0), c0)
    a0, b0, c0 = a0 - m, b0 - m, c0 - m
    scale = 1.0 if exact else n_walkers / (a0 + b0 + c0).sum()
    conv = (lambda z: z.copy()) if exact else (lambda z: np.rint(z * scale).astype(np.int64))
    a, b, c = conv(a0), conv(b0), conv(c0)
    screen, pop = np.zeros(NY), []
    for _ in range(int(round(t_end / dt))):
        # Re += dt * L Im, with Im = (sqrt3/2)(b - c).  +real -> a ;  -real -> b and c
        ob, nb_ = births(b, R3 / 2, R3 / 2, dt, rng, exact)
        oc, nc = births(c, R3 / 2, R3 / 2, dt, rng, exact)
        a = a + ob + nc
        b = b + nb_ + oc
        c = c + nb_ + oc
        # Im -= dt * L Re, with Re = a - (b + c)/2.  +imag -> a/sqrt3 + 2b/sqrt3 ;  -imag -> a/sqrt3 + 2c/sqrt3
        oa1, na1 = births(a, 1 / R3, 1 / R3, dt, rng, exact)        # children of kind a
        oa2, na2 = births(a, 2 / R3, 2 / R3, dt, rng, exact)        # children of kind c (own cell) / b (neighbours)
        bc = b + c
        ox1, nx1 = births(bc, 1 / (2 * R3), 1 / (2 * R3), dt, rng, exact)
        ox2, nx2 = births(bc, 1 / R3, 1 / R3, dt, rng, exact)       # kind b (own cell) / c (neighbours)
        a = a + oa1 + na1 + ox1 + nx1
        b = b + na2 + ox2
        c = c + oa2 + nx2
        # three-way annihilation, then absorbing edges
        m = np.minimum(np.minimum(a, b), c)
        a, b, c = a - m, b - m, c - m
        keep = np.exp(-ABSORB * dt)
        if exact:
            a, b, c = a * keep, b * keep, c * keep
        else:
            a, b, c = rng.binomial(a, keep), rng.binomial(b, keep), rng.binomial(c, keep)
        re = (a - (b + c) / 2) / scale
        im = R3 / 2 * (b - c) / scale
        screen += (re[SX] ** 2 + im[SX] ** 2) * dt
        pop.append(float((a + b + c).sum()))
    return dict(screen=screen, pop=np.array(pop), negatives=bool((np.minimum(np.minimum(a, b), c) < 0).any()))

if __name__ == "__main__":
    import time
    ref = signed.run(None)["screen"]
    refn = ref / ref.sum()
    r = run(None)
    print(f"three kinds, many-walker limit: contrast {signed.contrast(r['screen']):.2f}, "
          f"max difference from the four-plane limit {np.abs(r['screen'] / r['screen'].sum() - refn).max() / refn.max():.4f}")
    for n in (1e8, 1e9, 1e10):
        t = time.time()
        r = run(int(n))
        print(f"N={n:.0e}: {time.time() - t:.0f}s  correlation {np.corrcoef(r['screen'] / r['screen'].sum(), refn)[0, 1]:.3f}"
              f"  contrast {signed.contrast(r['screen']):.2f}  any negative count: {r['negatives']}")
