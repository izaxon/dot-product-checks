#!/usr/bin/env python3
"""Renders random_walker.mp4: a one-minute explainer showing that the paper's core matrix
(alpha*I + beta*L)^-1 is the visit count of a dying random walker.

    python3 make_video.py frames            -> preview PNGs in build/preview/
    python3 make_video.py render [n ...]    -> scene files (all, or the numbered ones) + build/random_walker.mp4

Needs numpy, Pillow, ffmpeg and the Inter font (path in FONT_DIR). Every animation is a real,
seeded simulation; the numbers on screen are computed, not typed in.
"""
import os
import subprocess
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SS = 1280, 720, 30, 2
BG, PANEL, TXT, DIM = (14, 17, 22), (24, 29, 37), (230, 237, 243), (139, 148, 158)
AMBER, BLUE, GREEN, RED, TEAL = (242, 163, 58), (88, 166, 255), (63, 185, 80), (248, 81, 73), (45, 212, 191)
FONT_DIR = "/usr/share/fonts/opentype/inter/"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build")
os.makedirs(OUT, exist_ok=True)
_fonts = {}


def F(size, weight="Regular"):
    key = (size, weight)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(f"{FONT_DIR}Inter-{weight}.otf", int(size * SS))
    return _fonts[key]


def mix(a, b, t):
    t = max(0.0, min(1.0, t))
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def ramp(t, a, b):
    return max(0.0, min(1.0, (t - a) / (b - a)))


def ease(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def new_frame():
    img = Image.new("RGB", (W * SS, H * SS), BG)
    return img, ImageDraw.Draw(img)


def text(d, x, y, s, size, weight="Regular", fill=TXT, a=1.0, anchor="mm", bg=BG):
    if a > 0.01:
        d.text((x * SS, y * SS), s, font=F(size, weight), fill=mix(bg, fill, a), anchor=anchor)


def text_w(s, size, weight="Regular"):
    return F(size, weight).getlength(s) / SS


def rect(d, x0, y0, x1, y1, fill=None, outline=None, width=1, radius=0):
    box = [x0 * SS, y0 * SS, x1 * SS, y1 * SS]
    if radius:
        d.rounded_rectangle(box, radius=radius * SS, fill=fill, outline=outline, width=int(width * SS))
    else:
        d.rectangle(box, fill=fill, outline=outline, width=int(width * SS))


def dot(d, x, y, r, fill=None, outline=None, width=1):
    d.ellipse([(x - r) * SS, (y - r) * SS, (x + r) * SS, (y + r) * SS], fill=fill, outline=outline,
              width=int(width * SS))


def line(d, pts, fill, width):
    if len(pts) >= 2:
        d.line([(x * SS, y * SS) for x, y in pts], fill=fill, width=int(width * SS), joint="curve")


def trails_over(img, trails, colour, width, gain=1.0):
    """Alpha-composites walk trails so they blend with whatever is underneath."""
    if gain <= 0.01 or not trails:
        return
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for pts, a in trails:
        if len(pts) >= 2:
            od.line([(x * SS, y * SS) for x, y in pts], fill=colour + (int(255 * a * gain),),
                    width=int(width * SS), joint="curve")
    img.paste(ov, (0, 0), ov)


def formula(d, x, y, size, fill=TXT, a=1.0, weight="Medium", bg=BG):
    """Draws (αI + βL)^-1 with a real superscript, left-anchored at x, baseline-centred at y."""
    base = "(αI + βL)"
    text(d, x, y, base, size, weight, fill, a, "lm", bg)
    wb = text_w(base, size, weight)
    text(d, x + wb + size * 0.04, y - size * 0.34, "−1", size * 0.58, weight, fill, a, "lm", bg)
    return wb + size * 0.04 + text_w("−1", size * 0.58, weight)


# ------------------------------------------------------------------ the walk and the matrix
ROWS, COLS = 11, 21
ALPHA, BETA = 0.15, 1.0
N = ROWS * COLS
sid = lambda r, c: r * COLS + c
NB = -np.ones((N, 4), dtype=int)
DEG = np.zeros(N, dtype=int)
for r in range(ROWS):
    for c in range(COLS):
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if 0 <= r + dr < ROWS and 0 <= c + dc < COLS:
                NB[sid(r, c), DEG[sid(r, c)]] = sid(r + dr, c + dc)
                DEG[sid(r, c)] += 1
LAP = np.diag(DEG.astype(float))
for i in range(N):
    for j in NB[i, :DEG[i]]:
        LAP[i, j] -= 1
MASS = ALPHA + BETA * DEG
START = sid(5, 10)
G_ROW = np.linalg.inv(ALPHA * np.eye(N) + BETA * LAP)[START]


def one_walk(rng, start):
    path = [start]
    while rng.random() >= ALPHA / MASS[path[-1]]:
        path.append(int(NB[path[-1], rng.integers(DEG[path[-1]])]))
    return path


def pick_walk(seed0, start, ok):
    for seed in range(seed0, seed0 + 100000):
        p = one_walk(np.random.default_rng(seed), start)
        if ok(p):
            return p
    raise RuntimeError("no walk found")


# scene 3: one long first walk, five quick ones, then many
FIRST = pick_walk(1, START, lambda p: 36 <= len(p) <= 44 and len(set(p)) >= 22)
QUICK = [pick_walk(1000 + 37 * k, START, lambda p: 12 <= len(p) <= 40) for k in range(5)]
BASE = np.bincount(FIRST + sum(QUICK, []), minlength=N).astype(float)
CHECK_N = np.unique(np.round(np.geomspace(7, 200000, 140)).astype(int))
CHECK_V = []
_rng = np.random.default_rng(7)
_vis, _done = BASE.copy(), 6
for n in CHECK_N:
    pos = np.full(n - _done, START)
    while len(pos):
        _vis += np.bincount(pos, minlength=N)
        pos = pos[_rng.random(len(pos)) >= ALPHA / MASS[pos]]
        pos = NB[pos, (_rng.random(len(pos)) * DEG[pos]).astype(int)]
    _done = n
    CHECK_V.append(_vis.copy())
CHECK_V = np.array(CHECK_V)

# scene 5: three walks from the left half that cross the plane column and die on the right
PLANE_C, LEFT_START = 10, sid(5, 4)
col = lambda s: s % COLS


def crosses(p):
    return 28 <= len(p) <= 60 and col(p[-1]) >= PLANE_C + 3 and max(col(s) for s in p) >= PLANE_C + 3


CROSS, _rows_used = [], set()
_seed = 5000
while len(CROSS) < 3:
    p = pick_walk(_seed, LEFT_START, crosses)
    first = next(s for s in p if col(s) == PLANE_C)
    _seed += 997
    if first // COLS not in _rows_used:
        _rows_used.add(first // COLS)
        CROSS.append((p, first))


# ------------------------------------------------------------------ grid drawing
class Grid:
    def __init__(self, cell, x0, y0, gap=2):
        self.cell, self.x0, self.y0, self.gap = cell, x0, y0, gap
        self.w, self.h = COLS * cell, ROWS * cell

    def box(self, s):
        r, c = divmod(s, COLS)
        return (self.x0 + c * self.cell + self.gap / 2, self.y0 + r * self.cell + self.gap / 2,
                self.x0 + (c + 1) * self.cell - self.gap / 2, self.y0 + (r + 1) * self.cell - self.gap / 2)

    def centre(self, s):
        r, c = divmod(s, COLS)
        return (self.x0 + (c + 0.5) * self.cell, self.y0 + (r + 0.5) * self.cell)

    def draw(self, d, colours):
        for s in range(N):
            rect(d, *self.box(s), fill=colours[s], radius=3 if self.cell > 30 else 2)


HEAT_STOPS = [(0.0, PANEL), (0.35, (18, 84, 92)), (0.7, TEAL), (1.0, (224, 255, 250))]
LOG_HI, LOG_LO = np.log10(G_ROW.max()), np.log10(G_ROW.max()) - 3.2


def heat(v):
    if v <= 0:
        return PANEL
    x = max(0.0, min(1.0, (np.log10(v) - LOG_LO) / (LOG_HI - LOG_LO)))
    for (x0, c0), (x1, c1) in zip(HEAT_STOPS, HEAT_STOPS[1:]):
        if x <= x1:
            return mix(c0, c1, (x - x0) / (x1 - x0))
    return HEAT_STOPS[-1][1]


def walker(d, xy, scale=1.0):
    dot(d, xy[0], xy[1], 13 * scale, fill=mix(BG, AMBER, 0.35))
    dot(d, xy[0], xy[1], 9 * scale, fill=AMBER)
    dot(d, xy[0], xy[1], 3.5 * scale, fill=(255, 245, 225))


def walk_state(path, grid, f):
    """Trail points and head position after f (fractional) hops."""
    f = max(0.0, min(len(path) - 1, f))
    i = int(f)
    pts = [grid.centre(s) for s in path[:i + 1]]
    head = pts[-1]
    if i < len(path) - 1:
        a, b = grid.centre(path[i]), grid.centre(path[i + 1])
        e = ease(f - i)
        head = (a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e)
        pts.append(head)
    return pts, head, i


def fmt(x, nd):
    return f"{x:.{nd}f}"


def fmt_int(n):
    return f"{int(n):,}"


# ------------------------------------------------------------------ scenes
BGWALK = [(640.0, 400.0)]
_r = np.random.default_rng(3)
for _ in range(900):
    dx, dy = [(26, 0), (-26, 0), (0, 26), (0, -26)][_r.integers(4)]
    x, y = BGWALK[-1][0] + dx, BGWALK[-1][1] + dy
    BGWALK.append((min(1240, max(40, x)), min(680, max(40, y))))


def scene_title(t):
    img, d = new_frame()
    n = min(len(BGWALK), int(ramp(t, 0.0, 4.0) * (len(BGWALK) - 1)) + 2)
    line(d, BGWALK[:n], mix(BG, AMBER, 0.16), 2.5)
    dot(d, *BGWALK[n - 1], 6, fill=mix(BG, AMBER, 0.55))
    rect(d, 150, 250, 1130, 470, fill=BG)
    a = ease(ramp(t, 0.2, 0.9))
    text(d, 640, 318, "One paper. One random walker.", 62, "Bold", TXT, a)
    text(d, 640, 396, "What we found in “A Dot Product Is All You Need”", 30, "Regular", DIM, ease(ramp(t, 0.8, 1.5)))
    return img


def scene_claim(t):
    img, d = new_frame()
    text(d, 640, 92, "The paper's claim", 26, "Medium", DIM, ease(ramp(t, 0.0, 0.5)))
    a1 = ease(ramp(t, 0.3, 0.9))
    rect(d, 120, 150, 560, 270, fill=mix(BG, PANEL, a1), radius=14)
    text(d, 340, 194, "One dot product", 32, "SemiBold", TXT, a1, bg=PANEL)
    text(d, 340, 236, "+ four probability rules", 24, "Regular", DIM, a1, bg=PANEL)
    a2 = ease(ramp(t, 1.0, 1.6))
    line(d, [(580, 210), (580 + 100 * a2, 210)], mix(BG, DIM, a2), 3)
    if a2 > 0.9:
        line(d, [(668, 198), (682, 210), (668, 222)], DIM, 3)
    a3 = ease(ramp(t, 1.5, 2.1))
    rect(d, 700, 150, 1160, 270, fill=mix(BG, PANEL, a3), radius=14)
    text(d, 930, 194, "Quantum theory + relativity", 32, "SemiBold", TXT, a3, bg=PANEL)
    text(d, 930, 236, "for a free field, no interactions", 24, "Regular", DIM, a3, bg=PANEL)

    a4 = ease(ramp(t, 2.6, 3.2))
    text(d, 640, 352, "Everything rests on one matrix:", 28, "Regular", DIM, a4)
    full = text_w("C  =  ", 60, "Medium") + text_w("(αI + βL)", 60, "Medium") + 60 * 0.04 + text_w("−1", 60 * 0.58, "Medium")
    x = 640 - full / 2
    text(d, x, 438, "C  =  ", 60, "Medium", TXT, a4, "lm")
    formula(d, x + text_w("C  =  ", 60, "Medium"), 438, 60, TXT, a4)
    a5 = ease(ramp(t, 3.4, 4.0))
    text(d, 640, 512, "L = which cells are neighbours          α, β = two numbers", 24, "Regular", DIM, a5)
    a6 = ease(ramp(t, 4.3, 4.9))
    text(d, 640, 616, "Can it come from something simpler?", 36, "SemiBold", AMBER, a6)
    return img


G3 = Grid(44, (W - COLS * 44) / 2, 138)
T_FIRST0, T_FIRST1, T_QUICK1, T_MANY1, N_MANY = 0.9, 5.6, 7.6, 12.2, 20000


def scene_walk(t):
    img, d = new_frame()
    hops1 = len(FIRST) - 1
    f1 = (t - T_FIRST0) / (T_FIRST1 - T_FIRST0) * hops1
    counts = np.zeros(N)
    trails, head, n_walkers, dying = [], None, 0, None

    pts, hd, i = walk_state(FIRST, G3, f1)
    if t >= T_FIRST0:
        counts += np.bincount(FIRST[:i + 1], minlength=N)
        n_walkers = 1
        trails.append((pts, 1.0 if t < T_FIRST1 + 0.3 else 0.25))
        if t < T_FIRST1:
            head = hd
        elif t < T_FIRST1 + 0.6:
            dying = (hd, (t - T_FIRST1) / 0.6)
    slot = (T_QUICK1 - T_FIRST1 - 0.4) / len(QUICK)
    for k, p in enumerate(QUICK):
        t0 = T_FIRST1 + 0.4 + k * slot
        if t >= t0:
            pts, hd, i = walk_state(p, G3, (t - t0) / (slot * 0.8) * (len(p) - 1))
            counts += np.bincount(p[:i + 1], minlength=N)
            n_walkers = k + 2
            trails.append((pts, 0.9 if t < t0 + slot else 0.25))
            if t < t0 + slot * 0.8:
                head = hd
    many = ease(ramp(t, T_QUICK1, T_QUICK1 + 0.6))
    if t >= T_QUICK1:
        target = 6 * (N_MANY / 6) ** ramp(t, T_QUICK1, T_MANY1)
        k = int(np.searchsorted(CHECK_N, target, side="right")) - 1
        if k >= 0:
            counts, n_walkers = CHECK_V[k], int(CHECK_N[k])

    est = counts / max(n_walkers, 1) / MASS
    colours = []
    for s in range(N):
        tint = mix(PANEL, AMBER, min(0.5, 0.11 * counts[s])) if t < T_QUICK1 + 0.6 else PANEL
        colours.append(mix(tint, heat(est[s]), many))
    G3.draw(d, colours)
    trails_over(img, trails, AMBER, 3, 0.8 * (1 - many))
    sx, sy = G3.centre(START)
    dot(d, sx, sy, 17, outline=mix(BG, TXT, 0.9 * (1 - 0.6 * many)), width=2)
    if dying:
        (x, y), p = dying
        dot(d, x, y, 9 + 26 * p, outline=mix(PANEL, RED, 1 - p), width=3)
        dot(d, x, y, 9 * (1 - p), fill=mix(AMBER, RED, p))
    if head and not dying:
        walker(d, head)

    if t < T_FIRST1 + 0.4:
        cap, sub = "A walker on a grid", "Each step: hop to a neighbour – or die (about 4% risk)."
    elif t < T_QUICK1:
        cap, sub = "Another. And another.", "Every walker starts in the same cell."
    else:
        cap, sub = "Count how often each cell is visited", "Brighter cell = more visits."
    text(d, 640, 62, cap, 40, "SemiBold", TXT, ease(ramp(t, 0.0, 0.5)))
    text(d, 640, 108, sub, 24, "Regular", DIM, ease(ramp(t, 0.3, 0.8)))
    text(d, 640, 668, f"Walkers: {fmt_int(n_walkers)}", 30, "Medium", AMBER if n_walkers else DIM,
         ease(ramp(t, T_FIRST0, T_FIRST0 + 0.4)))
    return img


GL, GR = Grid(27, 52, 196, gap=1.5), Grid(27, 661, 196, gap=1.5)
T_CMP0, T_CMP1 = 1.2, 6.6


def scene_compare(t):
    img, d = new_frame()
    text(d, 640, 62, "Compare with the paper's matrix", 40, "SemiBold", TXT, ease(ramp(t, 0.0, 0.5)))
    text(d, 640, 108, "Same start cell, same α and β.", 24, "Regular", DIM, ease(ramp(t, 0.3, 0.8)))
    a = ease(ramp(t, 0.3, 0.9))
    GL.draw(d, [mix(BG, heat(v), a) for v in G_ROW])
    wl = text_w("Matrix:  ", 26, "Medium")
    wf = wl + text_w("(αI + βL)", 26, "Medium") + 26 * 0.04 + text_w("−1", 26 * 0.58, "Medium")
    x = GL.x0 + GL.w / 2 - wf / 2
    text(d, x, 168, "Matrix:  ", 26, "Medium", DIM, a, "lm")
    formula(d, x + wl, 168, 26, TXT, a)

    target = 7 * (CHECK_N[-1] / 7) ** ramp(t, T_CMP0, T_CMP1)
    k = max(0, int(np.searchsorted(CHECK_N, target, side="right")) - 1)
    n = int(CHECK_N[k])
    est = CHECK_V[k] / n / MASS
    GR.draw(d, [mix(BG, heat(v), a) for v in est])
    text(d, GR.x0 + GR.w / 2, 168, f"Simulated:  {fmt_int(n)} walkers", 26, "Medium", AMBER, a)

    err = np.abs(est - G_ROW).max()
    text(d, 640, 548, f"Largest difference in any cell:  {fmt(err, 4)}", 30, "Medium", TXT, ease(ramp(t, 1.0, 1.5)))
    a2 = ease(ramp(t, T_CMP1 + 0.3, T_CMP1 + 0.9))
    text(d, 640, 622, "Same numbers. The matrix is the walker's visit count.", 36, "SemiBold", GREEN, a2)
    return img


T_CROSS0, CROSS_SLOT = 1.0, 2.2


def scene_plane(t):
    img, d = new_frame()
    colours = [mix(PANEL, BLUE, 0.22) if col(s) == PLANE_C else PANEL for s in range(N)]
    marks, trails, head = [], [], None
    for k, (p, first) in enumerate(CROSS):
        t0 = T_CROSS0 + k * CROSS_SLOT
        if t < t0:
            continue
        f = (t - t0) / (CROSS_SLOT * 0.85) * (len(p) - 1)
        pts, hd, i = walk_state(p, G3, f)
        trails.append((pts, 0.9 if t < t0 + CROSS_SLOT else 0.28))
        if t < t0 + CROSS_SLOT * 0.85:
            head = hd
        hit = p.index(first)
        if i >= hit:
            flash = 1 - ramp(f, hit, hit + 6)
            marks.append((first, flash))
    for s, flash in marks:
        colours[s] = mix(BLUE, (235, 245, 255), flash)
    G3.draw(d, colours)
    px = G3.x0 + PLANE_C * 44
    rect(d, px, G3.y0 - 3, px + 44, G3.y0 + G3.h + 3, outline=BLUE, width=2, radius=5)
    text(d, px + 22, G3.y0 + G3.h + 20, "the plane", 22, "SemiBold", BLUE)
    trails_over(img, trails, AMBER, 3, 0.85)
    sx, sy = G3.centre(LEFT_START)
    dot(d, sx, sy, 17, outline=TXT, width=2)
    if head:
        walker(d, head)
    text(d, 640, 62, "To get from left to right, the walker must cross the plane", 36, "SemiBold", TXT, ease(ramp(t, 0.0, 0.5)))
    text(d, 640, 108, "Whatever one half can know about the other passes through the blue cells.", 24, "Regular", DIM,
         ease(ramp(t, 0.3, 0.8)))
    a = ease(ramp(t, 6.4, 7.0))
    text(d, 640, 692, "The paper: “a state is what a plane knows of its preparation”", 28, "Medium", BLUE, a)
    return img


CHECKS = [
    ("Only the Gaussian passes the rotation test", "§2.2"),
    ("Maximum entropy gives exactly this matrix", "§2.3"),
    ("The matrix = the walker's visit count", "not in the paper"),
    ("The two halves meet only at the plane", "§2.3"),
    ("Higher-order variants fail", "§2.4"),
    ("The grid approaches the continuum as the mesh shrinks", "§2.3"),
]


def scene_checks(t):
    img, d = new_frame()
    text(d, 640, 62, "We ran the paper's claims as code", 40, "SemiBold", TXT, ease(ramp(t, 0.0, 0.5)))
    for i, (label, tag) in enumerate(CHECKS):
        t0 = 0.6 + i * 0.55
        a = ease(ramp(t, t0, t0 + 0.4))
        y = 150 + i * 56
        p = ramp(t, t0 + 0.1, t0 + 0.45)
        pts = [(96, y), (106, y + 11), (126, y - 12)]
        if p > 0:
            seg = [pts[0], pts[1]] if p < 0.4 else pts
            if p < 0.4:
                q = p / 0.4
                seg = [pts[0], (pts[0][0] + (pts[1][0] - pts[0][0]) * q, pts[0][1] + (pts[1][1] - pts[0][1]) * q)]
            elif p < 1:
                q = (p - 0.4) / 0.6
                seg = [pts[0], pts[1], (pts[1][0] + (pts[2][0] - pts[1][0]) * q, pts[1][1] + (pts[2][1] - pts[1][1]) * q)]
            line(d, seg, GREEN, 4.5)
        text(d, 150, y, label, 28, "Regular", TXT, a, "lm")
        text(d, 150 + text_w(label, 28) + 18, y + 1, tag, 20, "Medium", AMBER if tag == "not in the paper" else DIM, a, "lm")
    count = int(round(19 * ease(ramp(t, 0.6, 4.2))))
    a = ease(ramp(t, 0.5, 1.0))
    rect(d, 930, 150, 1190, 400, fill=mix(BG, PANEL, a), radius=18)
    text(d, 1060, 252, f"{count}/19", 82, "Bold", GREEN if count == 19 else TXT, a, bg=PANEL)
    text(d, 1060, 332, "checks", 24, "Regular", DIM, a, bg=PANEL)
    text(d, 1060, 362, "pass", 24, "Regular", DIM, a, bg=PANEL)
    a2 = ease(ramp(t, 4.8, 5.5))
    rect(d, 80, 520, 1200, 664, outline=mix(BG, AMBER, a2), width=2, radius=14)
    text(d, 112, 558, "One thing to flag", 22, "SemiBold", AMBER, a2, "lm")
    text(d, 112, 598, "Measure instead how far a cell is from its neighbours' average, and the law fails", 25, "Regular", TXT, a2, "lm")
    text(d, 112, 634, "the paper's own test. Nearest-neighbour coupling is an assumption, not a result.", 25, "Regular", TXT, a2, "lm")
    return img


def scene_end(t):
    img, d = new_frame()
    text(d, 640, 72, "What the random walker gives – and doesn't", 40, "SemiBold", TXT, ease(ramp(t, 0.0, 0.5)))
    cards = [(100, GREEN, "Gives", ["The paper's core matrix", "Mass = how fast the walker dies", "The plane as a bottleneck"]),
             (660, RED, "Doesn't give", ["That the field is Gaussian", "The Born rule", "Real time (the quantum part)"])]
    for k, (x, c, head, items) in enumerate(cards):
        a = ease(ramp(t, 0.5 + k * 0.9, 1.1 + k * 0.9))
        rect(d, x, 138, x + 520, 448, fill=mix(BG, PANEL, a), radius=18)
        rect(d, x, 138, x + 520, 148, fill=mix(BG, c, a), radius=5)
        text(d, x + 36, 196, head, 34, "Bold", c, a, "lm", PANEL)
        for i, it in enumerate(items):
            ai = ease(ramp(t, 0.9 + k * 0.9 + i * 0.3, 1.4 + k * 0.9 + i * 0.3))
            dot(d, x + 44, 268 + i * 60, 5, fill=mix(PANEL, c, ai))
            text(d, x + 66, 268 + i * 60, it, 28, "Regular", TXT, ai, "lm", PANEL)
    a = ease(ramp(t, 3.6, 4.3))
    text(d, 640, 528, "The link has been known since Symanzik in the 1960s.", 30, "Medium", TXT, a)
    text(d, 640, 574, "The paper doesn't mention it.", 30, "Medium", AMBER, ease(ramp(t, 4.3, 5.0)))
    text(d, 640, 668, "github.com/emad-ii/dot-product   ·   checks: verify_dot_product.py", 20, "Regular", DIM,
         ease(ramp(t, 5.0, 5.6)))
    return img


SCENES = [(scene_title, 4.2), (scene_claim, 7.0), (scene_walk, 13.0), (scene_compare, 9.2),
          (scene_plane, 9.0), (scene_checks, 9.5), (scene_end, 8.0)]
FADE = 0.35
BG_SMALL = Image.new("RGB", (W, H), BG)


def frame(k, t):
    fn, dur = SCENES[k]
    img = fn(t).resize((W, H), Image.LANCZOS)
    a = min(ramp(t, 0, FADE), 1 - ramp(t, dur - FADE, dur))
    return img if a >= 0.999 else Image.blend(BG_SMALL, img, a)


def render_scene(k):
    fn, dur = SCENES[k]
    final, tmp = f"{OUT}/scene{k + 1}.mp4", f"{OUT}/scene{k + 1}.tmp.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
           "-pix_fmt", "yuv420p", "-r", str(FPS), tmp]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(round(dur * FPS))):
        proc.stdin.write(frame(k, i / FPS).tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise SystemExit(f"ffmpeg failed on scene {k + 1}")
    os.replace(tmp, final)
    print(f"scene {k + 1}: {dur:.1f}s", flush=True)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "frames"
    if mode == "frames":
        os.makedirs(f"{OUT}/preview", exist_ok=True)
        picks = [(0, 2.5), (1, 6.0), (2, 4.0), (2, 7.9), (2, 11.8), (3, 8.4), (4, 7.6), (5, 8.5), (6, 7.0)]
        for k, t in picks:
            frame(k, t).save(f"{OUT}/preview/s{k + 1}_{t:04.1f}.png")
        print("first walk hops:", len(FIRST) - 1, "quick:", [len(p) - 1 for p in QUICK],
              "cross:", [len(p) - 1 for p, _ in CROSS], "final err:", np.abs(CHECK_V[-1] / CHECK_N[-1] / MASS - G_ROW).max())
    else:
        which = [int(a) - 1 for a in sys.argv[2:]] or range(len(SCENES))
        for k in which:
            render_scene(k)
        with open(f"{OUT}/list.txt", "w") as fh:
            fh.writelines(f"file 'scene{k + 1}.mp4'\n" for k in range(len(SCENES)))
        subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i",
                               f"{OUT}/list.txt", "-c", "copy", "-movflags", "+faststart", f"{OUT}/final.tmp.mp4"])
        os.replace(f"{OUT}/final.tmp.mp4", f"{OUT}/random_walker.mp4")
        print("done")
