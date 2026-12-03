"""Double slit on one grid: random walkers vs a complex wave. Shared geometry + cached simulations."""
import os
import numpy as np

NX, NY = 185, 160
WALL_X0, WALL_X1 = 60, 63            # wall occupies columns 60..62
SLIT_C, SLIT_W = (66, 94), 6         # slit centres (rows) and width
SCREEN_X = 155
SRC = (40, 80)
OPEN = np.ones((NX, NY), bool)
OPEN[WALL_X0:WALL_X1, :] = False
for c in SLIT_C:
    OPEN[WALL_X0:WALL_X1, c - SLIT_W // 2:c + SLIT_W // 2] = True
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cache")
DIRS = np.array([(1, 0), (-1, 0), (0, 1), (0, -1)])


def simulate_walkers(n, steps_per_frame, keep=5000, seed=11):
    """Each step: pick one of the 4 directions; a wall cell is not a neighbour (redraw), stepping off
    the left/top/bottom edge kills the walker, and the screen column absorbs it.
    Returns per-frame positions of the first `keep` walkers (-1 = gone), plus every walker's
    hit frame, hit row and hit step (-1 if it never reached the screen)."""
    rng = np.random.default_rng(seed)
    pos = np.tile(np.array(SRC), (n, 1))
    alive = np.ones(n, bool)
    hit_frame, hit_row, hit_step = -np.ones(n, int), -np.ones(n, int), -np.ones(n, int)
    frames = -np.ones((len(steps_per_frame), keep, 2), np.int16)
    step = 0
    for f, k in enumerate(steps_per_frame):
        for _ in range(int(k)):
            idx = np.flatnonzero(alive)
            if not len(idx):
                break
            step += 1
            todo = idx
            while len(todo):
                prop = pos[todo] + DIRS[rng.integers(4, size=len(todo))]
                off = (prop[:, 0] < 0) | (prop[:, 1] < 0) | (prop[:, 1] >= NY)
                alive[todo[off]] = False
                todo, prop = todo[~off], prop[~off]
                ok = OPEN[prop[:, 0], prop[:, 1]]
                pos[todo[ok]] = prop[ok]
                todo = todo[~ok]
            arrived = idx[alive[idx] & (pos[idx, 0] >= SCREEN_X)]
            alive[arrived] = False
            hit_frame[arrived], hit_row[arrived], hit_step[arrived] = f, pos[arrived, 1], step
        shown = pos[:keep].copy()
        shown[~alive[:keep]] = -1
        frames[f] = shown
    return frames, hit_frame, hit_row, hit_step


def laplacian(psi):
    """Graph Laplacian of the grid with the wall cells removed (same neighbour structure the walker uses)."""
    out = np.zeros_like(psi)
    for ax, sh in ((0, 1), (0, -1), (1, 1), (1, -1)):
        nb = np.roll(psi, sh, axis=ax)
        op = np.roll(OPEN, sh, axis=ax) & OPEN
        if ax == 0:
            (op[0, :] if sh == 1 else op[-1, :])[...] = False
        else:
            (op[:, 0] if sh == 1 else op[:, -1])[...] = False
        out += np.where(op, psi - nb, 0)
    return out


def absorber():
    v = np.zeros((NX, NY))
    x, y = np.arange(NX)[:, None], np.arange(NY)[None, :]
    w = 10.0
    v += 0.6 * np.clip((w - x) / w, 0, 1) ** 2
    v += 0.6 * np.clip((x - (SCREEN_X + 3)) / (NX - 1 - (SCREEN_X + 3)), 0, 1) ** 2
    v += 0.6 * np.clip((w - y) / w, 0, 1) ** 2 + 0.6 * np.clip((y - (NY - 1 - w)) / w, 0, 1) ** 2
    return v


def simulate_wave(n_frames, dt_frame=0.5, sub=4, k=np.pi / 4, x0=32.0, sx=9.0, sy=30.0):
    """i dpsi/dt = L psi (RK4), absorbing layers at the edges. Returns frames (complex64) and the
    time-integrated |psi|^2 on the screen column after each frame."""
    x, y = np.arange(NX)[:, None], np.arange(NY)[None, :]
    psi = np.exp(-(x - x0) ** 2 / (4 * sx**2) - (y - NY / 2 + 0.5) ** 2 / (4 * sy**2) + 1j * k * x).astype(complex)
    psi *= OPEN
    psi /= np.sqrt((np.abs(psi) ** 2).sum())
    V = absorber()
    rhs = lambda p: (-1j * laplacian(p) - V * p) * OPEN
    dt = dt_frame / sub
    frames = np.zeros((n_frames, NX, NY), np.complex64)
    screen = np.zeros((n_frames, NY))
    acc = np.zeros(NY)
    for f in range(n_frames):
        frames[f] = psi
        for _ in range(sub):
            k1 = rhs(psi); k2 = rhs(psi + dt / 2 * k1); k3 = rhs(psi + dt / 2 * k2); k4 = rhs(psi + dt * k3)
            psi = psi + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
            acc += np.abs(psi[SCREEN_X]) ** 2 * dt
        screen[f] = acc
    return frames, screen
