#!/usr/bin/env python3
"""Double-slit explainer: the same grid, random walkers on the left, a complex wave on the right.
   python3 make_video.py frames            -> preview PNGs in build/preview/
   python3 make_video.py render [n ...]    -> scene files + build/double_slit.mp4
Needs numpy, scipy, Pillow, ffmpeg and the Inter font (path in gfx.FONT_DIR).
Every picture is a seeded simulation (sim.py); nothing on screen is drawn by hand.
"""
import os
import subprocess
import sys
import numpy as np
from PIL import Image

import sim
from gfx import (AMBER, BG, BLUE, DIM, FPS, GREEN, H, PANEL, RED, SS, TEAL, TXT, W,
                 dot, ease, line, mix, new_frame, ramp, rect, text, text_w)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build")
os.makedirs(OUT, exist_ok=True)
NX, NY, SX = sim.NX, sim.NY, sim.SCREEN_X
CELL = 3
PW, PH = NX * CELL, NY * CELL
LX0, RX0, PY0 = 55, 670, 122
WALL_C, DET_C, SCREEN_C = (96, 106, 120), (17, 21, 27), (150, 160, 172)

# ------------------------------------------------------------------ simulations (cached)
N_WALKERS, F_WALK, F_WAVE = 60000, 330, 280
STEPS = np.concatenate([np.full(45, 2), np.round(np.geomspace(2, 120, 45)), np.full(F_WALK - 90, 120)]).astype(int)
os.makedirs(sim.CACHE, exist_ok=True)
_wf, _vf = f"{sim.CACHE}/walk.npz", f"{sim.CACHE}/wave.npz"
if not os.path.exists(_wf):
    fr, hf, hr, hs = sim.simulate_walkers(N_WALKERS, STEPS)
    np.savez_compressed(_wf, fr=fr, hf=hf, hr=hr)
if not os.path.exists(_vf):
    frames, screen = sim.simulate_wave(F_WAVE)
    np.savez(_vf, frames=frames, screen=screen, acc=(np.abs(frames) ** 2).sum(0))
_w, _v = np.load(_wf), np.load(_vf)
WALK_POS, HIT_FRAME, HIT_ROW = _w["fr"], _w["hf"], _w["hr"]
WAVE, SCREEN_ACC, ACC_MAP = _v["frames"], _v["screen"], _v["acc"]
N_HITS = int((HIT_ROW >= 0).sum())
_order = np.argsort(HIT_FRAME[HIT_ROW >= 0], kind="stable")
W_HIT_F, W_HIT_R = HIT_FRAME[HIT_ROW >= 0][_order], HIT_ROW[HIT_ROW >= 0][_order]
_rng = np.random.default_rng(5)
W_HIT_COL = _rng.integers(1, 5, N_HITS)
INTENSITY = SCREEN_ACC[-1] / SCREEN_ACC[-1].sum()
B_HIT_R = _rng.choice(NY, size=N_HITS, p=INTENSITY)          # Born rule: sample rows with p = |psi|^2
B_HIT_COL = _rng.integers(1, 5, N_HITS)
BIN = 4
W_HIST_MAX = np.bincount(W_HIT_R // BIN, minlength=NY // BIN).max()
B_HIST_MAX = np.bincount(B_HIT_R // BIN, minlength=NY // BIN).max()
WAVE_REF = np.array([np.abs(f).max() for f in WAVE])
ACC_REF = ACC_MAP[sim.WALL_X1 + 8:SX, :].max()
ACC_DECADES = 3.0

BASE = np.empty((NX, NY, 3), np.float32)
BASE[:] = PANEL
BASE[~sim.OPEN] = WALL_C
BASE[SX + 1:] = DET_C
BASE[SX] = SCREEN_C


def blend(field, alpha, colour):
    """field (NX,NY,3) float; alpha (NX,NY) in 0..1; colour rgb."""
    return field + alpha[..., None] * (np.array(colour, np.float32) - field)


def paste_field(img, field, x0):
    arr = np.clip(field, 0, 255).astype(np.uint8).transpose(1, 0, 2)
    img.paste(Image.fromarray(arr).resize((PW * SS, PH * SS), Image.NEAREST), (x0 * SS, PY0 * SS))


def hits_into(field, rows, cols, colour):
    cnt = np.zeros((NX, NY), np.float32)
    np.add.at(cnt, (SX + cols, rows), 1)
    return blend(field, 1 - np.exp(-cnt * 0.55), colour)


def histogram(d, x0, rows, colour, vmax, outline=None, outline_a=0.0):
    bx = x0 + (SX + 6) * CELL
    full = (NX - SX - 7) * CELL
    counts = np.bincount(rows // BIN, minlength=NY // BIN) if len(rows) else np.zeros(NY // BIN)
    for b, c in enumerate(counts):
        if c > 0:
            y = PY0 + b * BIN * CELL
            rect(d, bx, y + 1, bx + max(1.5, full * c / vmax), y + BIN * CELL - 1, fill=colour)
    if outline is not None and outline_a > 0.01:
        prof = outline.reshape(-1, BIN).sum(1)
        pts = [(bx + full * p / prof.max(), PY0 + (b + 0.5) * BIN * CELL) for b, p in enumerate(prof)]
        line(d, pts, mix(DET_C, TXT, 0.75 * outline_a), 1.5)


def frame_panel(d, x0, label, sub, colour, a=1.0):
    rect(d, x0 - 2, PY0 - 2, x0 + PW + 2, PY0 + PH + 2, outline=mix(BG, (60, 68, 80), a), width=1.5, radius=4)
    text(d, x0, PY0 - 22, label, 26, "SemiBold", colour, a, "lm")
    text(d, x0 + text_w(label, 26, "SemiBold") + 14, PY0 - 21, sub, 20, "Regular", DIM, a, "lm")


# ------------------------------------------------------------------ main scene timeline (seconds)
T_WALK0 = 0.9
T_WALK1 = T_WALK0 + F_WALK / FPS            # 11.9
T_WAVE0 = T_WALK1 + 0.5                     # 12.4
T_WAVE1 = T_WAVE0 + F_WAVE / FPS            # 21.73
T_BORN0, T_BORN1 = T_WAVE1 + 1.3, T_WAVE1 + 9.0
T_MAIN = T_BORN1 + 4.3


def scene_main(t):
    img, d = new_frame()
    fade = ease(ramp(t, 0.0, 0.6))
    text(d, 640, 44, "The double slit on one and the same grid", 36, "SemiBold", TXT, fade)

    # ---- left: walkers
    fw = int(np.clip((t - T_WALK0) * FPS, 0, F_WALK - 1))
    field = BASE.copy()
    if t >= T_WALK0:
        p = WALK_POS[fw]
        p = p[p[:, 0] >= 0]
        cnt = np.zeros((NX, NY), np.float32)
        np.add.at(cnt, (p[:, 0], p[:, 1]), 1)
        nb = np.maximum.reduce([np.roll(cnt, 1, 0), np.roll(cnt, -1, 0), np.roll(cnt, 1, 1), np.roll(cnt, -1, 1)])
        dens = np.maximum(cnt, 0.45 * nb)
        field = blend(field, 1 - np.exp(-dens * 1.3), AMBER)
        field = blend(field, np.clip((cnt - 3) / 25, 0, 0.7), (255, 236, 200))
    nh = int(np.searchsorted(W_HIT_F, fw, side="right")) if t >= T_WALK0 else 0
    field = hits_into(field, W_HIT_R[:nh], W_HIT_COL[:nh], AMBER)
    paste_field(img, field, LX0)
    histogram(d, LX0, W_HIT_R[:nh], AMBER, W_HIST_MAX)
    frame_panel(d, LX0, "Walkers", "probabilities add", AMBER, fade)
    if t < T_WALK0 + 1.5:
        sx, sy = LX0 + (sim.SRC[0] + 0.5) * CELL, PY0 + (sim.SRC[1] + 0.5) * CELL
        dot(d, sx, sy, 12, outline=mix(PANEL, TXT, fade * (1 - ramp(t, T_WALK0 + 0.9, T_WALK0 + 1.5))), width=1.5)
    text(d, LX0 + PW, PY0 + PH + 22, f"Hits: {nh:,}", 22, "Medium", AMBER, fade, "rm")
    text(d, LX0, PY0 + PH + 22, f"{N_WALKERS:,} walkers, 5,000 shown", 20, "Regular", DIM, fade, "lm")

    # ---- right: wave, then accumulated pattern, then Born hits
    field = BASE.copy()
    fv = int(np.clip((t - T_WAVE0) * FPS, 0, F_WAVE - 1))
    wave_a = ramp(t, T_WAVE0 - 0.3, T_WAVE0) * (1 - ramp(t, T_WAVE1 - 0.2, T_WAVE1 + 0.6))
    map_a = ease(ramp(t, T_WAVE1 - 0.5, T_WAVE1 + 0.9))
    if map_a > 0:
        v = np.clip((np.log10(ACC_MAP / ACC_MAP.max() + 1e-12) + ACC_DECADES) / ACC_DECADES, 0, 1) ** 1.5 * sim.OPEN
        v[SX:] = 0
        field = blend(field, v * map_a * 0.9, TEAL)
    if wave_a > 0:
        re = WAVE[fv].real / (0.75 * max(WAVE_REF[fv], 0.45 * WAVE_REF.max()))
        amp = np.clip(np.abs(re), 0, 1) ** 0.5 * wave_a * sim.OPEN
        amp[SX:] = 0
        field = blend(field, amp * (re > 0), AMBER)
        field = blend(field, amp * (re < 0), BLUE)
    nb_hits = int(N_HITS * ramp(t, T_BORN0, T_BORN1) ** 3)
    field = hits_into(field, B_HIT_R[:nb_hits], B_HIT_COL[:nb_hits], TEAL)
    paste_field(img, field, RX0)
    histogram(d, RX0, B_HIT_R[:nb_hits], TEAL, B_HIST_MAX, outline=INTENSITY if t < T_BORN0 else None,
              outline_a=ramp(t, T_WAVE0 + 4.5, T_WAVE0 + 6.5))
    if t >= T_BORN0 and nb_hits and t < T_BORN0 + 3.0:          # flash the newest hits while they are still countable
        prev = int(N_HITS * ramp(t - 0.25, T_BORN0, T_BORN1) ** 3)
        for i in range(max(prev, nb_hits - 6), nb_hits):
            dot(d, RX0 + (SX + B_HIT_COL[i] + 0.5) * CELL, PY0 + (B_HIT_R[i] + 0.5) * CELL, 5, fill=(230, 255, 250))
    frame_panel(d, RX0, "Wave", "arrows add (complex numbers)", TEAL, fade)
    text(d, RX0 + PW, PY0 + PH + 22, f"Hits: {nb_hits:,}", 22, "Medium", TEAL,
         fade * ramp(t, T_BORN0 - 0.4, T_BORN0), "rm")
    if T_WAVE0 - 0.3 < t < T_BORN0:
        a = ramp(t, T_WAVE0 - 0.3, T_WAVE0 + 0.3) * (1 - ramp(t, T_BORN0 - 0.5, T_BORN0))
        rect(d, RX0, PY0 + PH + 14, RX0 + 16, PY0 + PH + 30, fill=mix(BG, AMBER, a), radius=3)
        rect(d, RX0 + 22, PY0 + PH + 14, RX0 + 38, PY0 + PH + 30, fill=mix(BG, BLUE, a), radius=3)
        text(d, RX0 + 48, PY0 + PH + 22, "colour shows which way the arrow points", 20, "Regular", DIM, a, "lm")

    # ---- captions
    caps = [
        (T_WALK0 - 0.4, 5.6, "Walkers hop at random through two slits", "They cannot enter the wall, the edges kill them, the screen on the right catches them."),
        (5.6, T_WAVE0 - 0.3, "The hits form one broad lump. No fringes.", "Same shape as opening one slit at a time and adding the results."),
        (T_WAVE0 - 0.3, T_WAVE1 - 0.6, "Same grid. Now every cell carries an arrow that turns.", "The arrow is a complex number: a length and a direction."),
        (T_WAVE1 - 0.6, T_BORN0, "Opposite arrows cancel: dark bands", "This shows how much wave has passed through each cell."),
        (T_BORN0, T_BORN1 + 0.2, "Hits are drawn with probability = arrow length squared", "That is the Born rule. It is put in by hand; the simulation does not give it."),
        (T_BORN1 + 0.2, T_MAIN + 1, "Same number of hits. Only the wave gives fringes.", "Probabilities can only add. Arrows can also cancel."),
    ]
    for t0, t1, big, small in caps:
        a = ease(ramp(t, t0, t0 + 0.4)) * (1 - ease(ramp(t, t1 - 0.3, t1)))
        text(d, 640, 662, big, 30, "SemiBold", TXT, a)
        text(d, 640, 698, small, 21, "Regular", DIM, a)
    return img


def scene_title(t):
    img, d = new_frame()
    # faint fringes behind the title, taken from the simulated screen intensity
    prof = INTENSITY / INTENSITY.max()
    for y in range(NY):
        a = 0.22 * prof[y] * ease(ramp(t, 0.2, 1.4))
        rect(d, 0, y * 4.5, W, (y + 1) * 4.5, fill=mix(BG, TEAL, a))
    rect(d, 170, 250, 1110, 470, fill=BG, radius=18)
    text(d, 640, 320, "The double slit", 68, "Bold", TXT, ease(ramp(t, 0.2, 0.9)))
    text(d, 640, 398, "Can the random walker make fringes?", 32, "Regular", DIM, ease(ramp(t, 0.8, 1.5)))
    return img


def scene_i(t):
    img, d = new_frame()
    text(d, 640, 70, "What changed in the code", 40, "SemiBold", TXT, ease(ramp(t, 0.0, 0.5)))
    a1, a2 = ease(ramp(t, 0.5, 1.1)), ease(ramp(t, 1.5, 2.1))
    rect(d, 90, 140, 760, 250, fill=mix(BG, PANEL, a1), radius=14)
    text(d, 122, 176, "Walkers", 22, "SemiBold", AMBER, a1, "lm", PANEL)
    text(d, 122, 216, "du/dt  =  − L u", 40, "Medium", TXT, a1, "lm", PANEL)
    rect(d, 90, 276, 760, 386, fill=mix(BG, PANEL, a2), radius=14)
    text(d, 122, 312, "Wave", 22, "SemiBold", TEAL, a2, "lm", PANEL)
    pre = "dψ/dt  =  − "
    text(d, 122, 352, pre, 40, "Medium", TXT, a2, "lm", PANEL)
    x = 122 + text_w(pre, 40, "Medium")
    pulse = 1 + 0.25 * np.sin(max(0, t - 2.2) * 5) * (1 - ramp(t, 4.0, 5.0)) * ramp(t, 2.2, 2.6)
    text(d, x + 10, 350, "i", 52 * pulse, "Bold", AMBER, a2, "mm", PANEL)
    text(d, x + 30, 352, "L ψ", 40, "Medium", TXT, a2, "lm", PANEL)
    text(d, 470, 196, "L = the same neighbour matrix", 22, "Regular", DIM, a1, "lm", PANEL)
    text(d, 470, 332, "one more letter", 22, "Regular", DIM, a2, "lm", PANEL)

    # the complex plane: an arrow that turns
    a3 = ease(ramp(t, 2.6, 3.3))
    cx, cy, r = 1000, 262, 118
    dot(d, cx, cy, r, outline=mix(BG, (70, 80, 94), a3), width=1.5)
    line(d, [(cx - r - 16, cy), (cx + r + 16, cy)], mix(BG, (70, 80, 94), a3), 1.5)
    line(d, [(cx, cy - r - 16), (cx, cy + r + 16)], mix(BG, (70, 80, 94), a3), 1.5)
    ang = 0.9 * max(0, t - 3.0)
    ex, ey = cx + r * np.cos(ang), cy - r * np.sin(ang)
    col = AMBER if np.cos(ang) >= 0 else BLUE
    line(d, [(cx, cy), (ex, ey)], mix(BG, col, a3), 5)
    dot(d, ex, ey, 9, fill=mix(BG, col, a3))
    line(d, [(ex, ey), (ex, cy)], mix(BG, DIM, 0.6 * a3), 1.5)
    text(d, cx, cy + r + 44, "a complex number = an arrow", 22, "Regular", DIM, a3)

    a4 = ease(ramp(t, 4.2, 4.9))
    text(d, 640, 478, "i is the number with i · i = −1. Multiplying by i turns the arrow a quarter turn.", 26, "Regular", TXT, a4)
    a5 = ease(ramp(t, 5.4, 6.1))
    text(d, 640, 560, "Without i: values smooth out and never go negative.", 28, "Medium", AMBER, a5)
    text(d, 640, 606, "With i: values turn, and two waves can cancel each other.", 28, "Medium", TEAL, ease(ramp(t, 6.0, 6.7)))
    return img


def scene_end(t):
    img, d = new_frame()
    text(d, 640, 78, "What the double slit needed beyond the walker", 40, "SemiBold", TXT, ease(ramp(t, 0.0, 0.5)))
    items = [("Complex numbers", "arrows instead of probabilities"),
             ("The Born rule", "put in by hand: probability = length squared"),
             ("The whole wave at once", "single paths can no longer be simulated one at a time")]
    for i, (head, sub) in enumerate(items):
        a = ease(ramp(t, 0.6 + i * 0.7, 1.2 + i * 0.7))
        y = 190 + i * 112
        rect(d, 170, y - 44, 1110, y + 44, fill=mix(BG, PANEL, a), radius=14)
        text(d, 206, y, str(i + 1), 40, "Bold", TEAL, a, "lm", PANEL)
        text(d, 262, y - 15, head, 30, "SemiBold", TXT, a, "lm", PANEL)
        text(d, 262, y + 20, sub, 22, "Regular", DIM, a, "lm", PANEL)
    a = ease(ramp(t, 3.2, 3.9))
    text(d, 640, 560, "The same two things the walker could not give for the paper: real time and the Born rule.", 28, "Medium", AMBER, a)
    text(d, 640, 668, "Simulation: same grid and neighbour matrix for walkers and wave  ·  github.com/izaxon/dot-product-checks",
         19, "Regular", DIM, ease(ramp(t, 4.0, 4.6)))
    return img


SCENES = [(scene_title, 3.8), (scene_main, T_MAIN), (scene_i, 9.5), (scene_end, 7.5)]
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
        picks = [(1, 3.0), (1, 9.0), (1, T_WAVE0 + 5.2), (1, T_WAVE1 + 0.9), (1, T_BORN0 + 1.6), (1, T_MAIN - 1.0),
                 (2, 8.5), (3, 6.5), (0, 3.0)]
        for i, (k, t) in enumerate(picks):
            frame(k, t).save(f"{OUT}/preview/p{i}.png")
        print("hits", N_HITS, "main", round(T_MAIN, 2), "total", round(sum(s[1] for s in SCENES), 1))
    else:
        which = [int(a) - 1 for a in sys.argv[2:]] or range(len(SCENES))
        for k in which:
            render_scene(k)
        with open(f"{OUT}/list.txt", "w") as fh:
            fh.writelines(f"file 'scene{k + 1}.mp4'\n" for k in range(len(SCENES)))
        subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i",
                               f"{OUT}/list.txt", "-c", "copy", "-movflags", "+faststart", f"{OUT}/final.tmp.mp4"])
        os.replace(f"{OUT}/final.tmp.mp4", f"{OUT}/double_slit.mp4")
        print("done")
