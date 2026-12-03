"""Cached simulations for the chessboard video."""
import os
import numpy as np
import sim, signed, chessboard as cb

NX, NY, SX = sim.NX, sim.NY, sim.SCREEN_X
F_WAVE, DT_FRAME = 280, 0.5
os.makedirs(sim.CACHE, exist_ok=True)


def complex_frames():
    """Reference d(psi)/dt = i A psi (RK4): Re(psi) per frame, cumulative screen intensity, total map."""
    psi = cb.packet().astype(complex)
    rhs = lambda p: (1j * cb.nb_sum(p) - cb.ABSORB * p) * cb.OPEN
    dt, sub = 0.025, 20
    frames = np.zeros((F_WAVE, NX, NY), np.float32); screen = np.zeros((F_WAVE, NY)); acc = np.zeros(NY); amap = np.zeros((NX, NY))
    for f in range(F_WAVE):
        frames[f] = psi.real
        for _ in range(sub):
            k1 = rhs(psi); k2 = rhs(psi + dt / 2 * k1); k3 = rhs(psi + dt / 2 * k2); k4 = rhs(psi + dt * k3)
            psi = psi + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            inten = np.abs(psi) ** 2
            acc += inten[SX] * dt; amap += inten * dt
        screen[f] = acc
    return frames, screen, amap


def chess_frames(n_walkers=None, seed=3, keep_frames=True):
    """The chessboard rule: one real number (or signed walker count) per cell."""
    exact = n_walkers is None
    rng = np.random.default_rng(seed)
    psi = cb.packet()
    phi0 = np.where(cb.WHITE, psi.real, psi.imag)
    scale = 1.0 if exact else n_walkers / np.abs(phi0).sum()
    phi = phi0.copy() if exact else np.rint(phi0 * scale).astype(np.int64)
    dt, sub = 0.1, 5
    keep = np.exp(-cb.ABSORB * dt)
    frames = np.zeros((F_WAVE, NX, NY), np.float32) if keep_frames else None
    screen = np.zeros((F_WAVE, NY)); acc = np.zeros(NY); amap = np.zeros((NX, NY))
    for f in range(F_WAVE):
        if keep_frames:
            frames[f] = phi / scale
        for _ in range(sub):
            for colour, sign in ((cb.WHITE, -1), (~cb.WHITE, +1)):
                if exact:
                    born = cb.nb_sum(phi) * dt
                else:
                    mag, sgn = np.abs(phi), np.sign(phi)
                    born = sum(np.roll(sgn, sh, axis=ax) * rng.poisson(np.where(op, np.roll(mag, sh, axis=ax), 0) * dt)
                               for ax, sh, op in cb.PAIRS)
                phi = phi + np.where(colour, sign * born, 0)
            phi = phi * keep if exact else np.sign(phi) * rng.binomial(np.abs(phi), keep)
            v = (phi / scale) ** 2
            acc += (v[SX] + v[SX - 1]) * dt
            amap += (v + np.roll(v, 1, axis=0)) * dt          # a white and a black cell side by side
        screen[f] = acc
    return frames, screen, amap


def load():
    p = f"{sim.CACHE}/chess_video.npz"
    if not os.path.exists(p):
        cf, cs, cm = complex_frames()
        rf, rs, rm = chess_frames()
        out = dict(cf=cf, cs=cs, cm=cm, rf=rf, rs=rs, rm=rm)
        for k in (6, 7, 8):
            _, s, m = chess_frames(10**k, keep_frames=False)
            out[f"s{k}"], out[f"m{k}"] = s[-1], m
        np.savez(p, **out)
    return np.load(p)


if __name__ == "__main__":
    d = load()
    print("contrast complex", round(signed.contrast(d["cs"][-1]), 2), "chess", round(signed.contrast(d["rs"][-1]), 2),
          {k: round(float(signed.contrast(d[f"s{k}"])), 2) for k in (6, 7, 8)})
    print("arrival fraction by frame 150/200/250:", [round(float(d["rs"][f].sum() / d["rs"][-1].sum()), 2) for f in (150, 200, 250)])
