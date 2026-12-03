"""One figure: the double slit with walkers and anti-walkers.
Run `python3 signed.py` first; it caches the runs this script draws."""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as spla
from PIL import Image, ImageDraw
import sim, gfx, signed
from gfx import F, mix, BG, PANEL, TXT, DIM
SS = 2
AMBER, TEAL = (209, 138, 42), (31, 176, 160)          # validated for the dark surface (dataviz validator)
W, H = 1000, 1700
img = Image.new("RGB", (W * SS, H * SS), BG); d = ImageDraw.Draw(img)
def text(x, y, s, size, weight="Regular", fill=TXT, anchor="lm"):
    d.text((x * SS, y * SS), s, font=F(size, weight), fill=fill, anchor=anchor)
def rect(x0, y0, x1, y1, **k):
    if "radius" in k: k["radius"] *= SS
    if "width" in k: k["width"] = int(k["width"] * SS)
    d.rounded_rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], **k) if "radius" in k else d.rectangle([x0 * SS, y0 * SS, x1 * SS, y1 * SS], **k)
def line(pts, fill, width): d.line([(x * SS, y * SS) for x, y in pts], fill=fill, width=int(width * SS), joint="curve")

X0, X1, NY, SX, BIN, CELL = 55, sim.SCREEN_X + 1, sim.NY, sim.SCREEN_X, 4, 2.6
MW, MH, PWID = (X1 - X0) * CELL, NY * CELL, 140
exact_screen = np.load(f"{sim.CACHE}/four_exact_screen.npy")
exact_prof = exact_screen.reshape(-1, BIN).sum(1); exact_prof /= exact_prof.max()

def walker_fields():
    """Expected visit density and screen hits of the plain hopping walker (exact, as in exact.py)."""
    O, NX = sim.OPEN, sim.NX
    idx = -np.ones((NX, NY), int); cells = [(x, y) for x in range(SX) for y in range(NY) if O[x, y]]
    for i, c in enumerate(cells): idx[c] = i
    r, c_, v = [], [], []; to_screen = np.zeros(len(cells))
    for i, (x, y) in enumerate(cells):
        mv = []
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = x + dx, y + dy
            if a < 0 or b < 0 or b >= NY: mv.append(None)
            elif not O[a, b]: continue
            else: mv.append((a, b))
        p = 1 / len(mv)
        for m in mv:
            if m is None: continue
            if m[0] >= SX: to_screen[i] += p
            else: r.append(i); c_.append(idx[m]); v.append(p)
    P = sp.csr_matrix((v, (r, c_)), shape=(len(cells),) * 2)
    rhs = np.zeros(len(cells)); rhs[idx[sim.SRC]] = 1
    u = spla.spsolve((sp.eye(len(cells)) - P.T).tocsc(), rhs)
    umap = np.zeros((NX, NY)); hits = np.zeros(NY)
    for i, (x, y) in enumerate(cells):
        umap[x, y] = u[i]
        if x == SX - 1: hits[y] = u[i] * to_screen[i]
    return umap, hits

def panel(px, py, title, sub, amap, screen, colour, decades):
    text(px, py + 14, title, 22, "SemiBold")
    text(px, py + 42, sub, 17, "Regular", DIM)
    my = py + 62
    region = amap[X0:X1]
    ref = region[sim.WALL_X1 - X0 + 6:SX - X0].max()
    v = np.clip((np.log10(region / ref + 1e-15) + decades) / decades, 0, 1) ** 1.3
    field = np.empty(region.shape + (3,), np.float32); field[:] = PANEL
    field += v[..., None] * (np.array(colour, np.float32) - field)
    field[~sim.OPEN[X0:X1]] = (96, 106, 120)
    field[SX - X0] = (150, 160, 172)
    arr = np.clip(field, 0, 255).astype(np.uint8).transpose(1, 0, 2)
    img.paste(Image.fromarray(arr).resize((int(MW * SS), int(MH * SS)), Image.NEAREST), (int(px * SS), int(my * SS)))
    bx = px + MW + 12
    prof = screen.reshape(-1, BIN).sum(1); prof = prof / prof.max()
    for b, p in enumerate(prof):
        y = my + b * BIN * CELL
        rect(bx, y + 1, bx + max(1.5, PWID * p), y + BIN * CELL - 1, fill=colour)
    line([(bx + PWID * p, my + (b + 0.5) * BIN * CELL) for b, p in enumerate(exact_prof)], (236, 240, 245), 1.6)

umap, hits = walker_fields()
text(40, 44, "Walkers and anti-walkers on the double slit", 30, "SemiBold")
text(40, 80, "Bars show the pattern on the screen. White line: the complex wave's pattern.", 18, "Regular", DIM)
runs = {k: np.load(f"{sim.CACHE}/four_{k}.npz") for k in (6, 7, 8, 10)}
C = {k: signed.contrast(runs[k]["screen"]) for k in runs}
cols, rows = (40, 520), (118, 640, 1162)
panel(cols[0], rows[0], "One plus plane and one minus plane", "Hopping never changes sign: the same lump", umap, hits, AMBER, 2.6)
panel(cols[1], rows[0], "Four planes · 1 million walkers", "Noise drowns the pattern", runs[6]["amap"], runs[6]["screen"], TEAL, 2.2)
panel(cols[0], rows[1], "Four planes · 10 million", f"Fringes begin to show (contrast {C[7]:.2f})", runs[7]["amap"], runs[7]["screen"], TEAL, 2.2)
panel(cols[1], rows[1], "Four planes · 100 million", f"Clear fringes (contrast {C[8]:.2f})", runs[8]["amap"], runs[8]["screen"], TEAL, 2.2)
panel(cols[0], rows[2], "Four planes · 10 billion", f"Same as the complex wave (contrast {C[10]:.2f})", runs[10]["amap"], runs[10]["screen"], TEAL, 2.2)

# rule diagram
px, py = cols[1], rows[2]
text(px, py + 14, "The four-plane rule", 22, "SemiBold")
text(px, py + 42, "Two planes, A and B, each with plus and minus", 17, "Regular", DIM)
cx, cy, R = px + 215, py + 232, 108
nodes = [("+A", -90), ("−B", 0), ("−A", 90), ("+B", 180)]
pos = [(cx + R * np.cos(np.radians(a)), cy + R * np.sin(np.radians(a))) for _, a in nodes]
for i in range(4):
    a0, a1 = nodes[i][1] + 24, nodes[i][1] + 66
    arc = [(cx + R * np.cos(np.radians(a)), cy + R * np.sin(np.radians(a))) for a in np.linspace(a0, a1, 16)]
    line(arc, (139, 148, 158), 2.2)
    ex, ey = arc[-1]; t = np.radians(a1 + 90)
    for s in (-1, 1):
        line([(ex, ey), (ex - 11 * np.cos(t) + s * 6 * np.sin(t), ey - 11 * np.sin(t) - s * 6 * np.cos(t))], (139, 148, 158), 2.2)
for (lab, _), (x, y) in zip(nodes, pos):
    d.ellipse([(x - 30) * SS, (y - 30) * SS, (x + 30) * SS, (y + 30) * SS], fill=PANEL, outline=TEAL, width=3 * SS)
    text(x, y, lab, 24, "SemiBold", TXT, "mm")
for i, s in enumerate(["A walker breeds children in the next plane of the cycle.",
                       "Children on a neighbouring cell get the opposite sign.",
                       "Plus and minus on the same cell cancel.",
                       "Four steps round is one full turn. That is what i does."]):
    text(px, py + 398 + i * 28, s, 17, "Regular", TXT if i == 3 else DIM)
import os
img.resize((W, H), Image.LANCZOS).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "antiwalkers.png"))
print("saved", W, H)
