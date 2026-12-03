"""Exact hit distribution of the walkers on the screen (absorbing Markov chain, sparse solve).
Run it to compare source positions and both-slits-open against the sum of one slit at a time."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spla, sim
def exact_hits(src, open_mask=None):
    """Killed walk: hop to a uniformly chosen open in-grid neighbour, except that stepping off the
    left/top/bottom edge kills the walker (those moves keep their 1/4 weight) and the screen absorbs."""
    O = sim.OPEN if open_mask is None else open_mask
    NX, NY, SX = sim.NX, sim.NY, sim.SCREEN_X
    idx = -np.ones((NX, NY), int); cells = [(x, y) for x in range(SX) for y in range(NY) if O[x, y]]
    for i, c in enumerate(cells): idx[c] = i
    rows, cols, vals = [], [], []; to_screen = np.zeros(len(cells))
    for i, (x, y) in enumerate(cells):
        moves = []
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            a, b = x+dx, y+dy
            if a < 0 or b < 0 or b >= NY: moves.append(None)          # off the edge: dies
            elif not O[a, b]: continue                                 # wall: not a neighbour
            else: moves.append((a, b))
        p = 1.0 / len(moves)
        for m in moves:
            if m is None: continue
            if m[0] >= SX: to_screen[i] += p
            else: rows.append(i); cols.append(idx[m]); vals.append(p)
    P = sp.csr_matrix((vals, (rows, cols)), shape=(len(cells),)*2)
    d = np.zeros(len(cells)); d[idx[src]] = 1
    u = spla.spsolve((sp.eye(len(cells)) - P.T).tocsc(), d)          # expected visits from the source
    hit = np.zeros(NY)
    for i, (x, y) in enumerate(cells):
        if x == SX - 1: hit[y] = u[i] * to_screen[i]
    return hit
if __name__ == "__main__":
    for src in ((40,80),(52,80),(57,80)):
        h = exact_hits(src); print(src, "P(hit screen) =", round(h.sum(),5), "profile/8:", " ".join(f"{v:.2f}" for v in (h/h.max())[::8]))
    # one slit at a time, to compare both-open with the sum
    src=(52,80); both=exact_hits(src)
    singles=[]
    for keep in (0,1):
        O=sim.OPEN.copy(); c=sim.SLIT_C[1-keep]; O[sim.WALL_X0:sim.WALL_X1, c-3:c+3]=False; singles.append(exact_hits(src,O))
    s=singles[0]+singles[1]
    print("both.sum",both.sum(),"single sums",singles[0].sum(),singles[1].sum(),"ratio both/(s1+s2) by row min/max:",(both[20:140]/s[20:140]).min().round(3),(both[20:140]/s[20:140]).max().round(3))
