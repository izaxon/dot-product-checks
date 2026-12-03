#!/usr/bin/env python3
"""Chessboard explainer: the double slit with one signed number per cell.
   python3 make_chessboard_video.py frames            -> preview PNGs in build/preview/
   python3 make_chessboard_video.py render [n ...]    -> scene files + build/chessboard.mp4
Every picture is a seeded simulation (chess_data.py, chessboard.py); nothing is drawn by hand.
Needs numpy, Pillow, ffmpeg and the Inter font (path in gfx.FONT_DIR).
"""
import os
import subprocess
import sys
import numpy as np
from PIL import Image

import sim, signed
import chess_data as data
from gfx import (AMBER, BG, BLUE, DIM, FPS, H, PANEL, SS, TEAL, TXT, W,
                 dot, ease, line, mix, new_frame, ramp, rect, text, text_w)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build")
os.makedirs(OUT, exist_ok=True)
L = dict(
    title="The chessboard", title_sub="The double slit with one number per cell",
    rule_head="The rule", rule_sub="One number per cell. Colour shows the sign: plus or minus.",
    rule_w="white  −=  dt · sum of the black neighbours", rule_b="black  +=  dt · sum of the white neighbours",
    rule_slow="Two half-steps, over and over", rule_fast="A wave moves across the board. No complex numbers in the code.",
    plus="plus", minus="minus",
    main_head="Same double slit, two ways to compute",
    left="Complex wave", left_sub="two numbers per cell", right="Chessboard", right_sub="one number per cell",
    cap1=("Left: complex numbers. Right: the chessboard rule.", "Same grid, same starting wave."),
    cap2=("The wave passes the slits the same way", "Colour shows the sign of the number in each cell."),
    cap3=("Same fringes", "Fringe contrast {c1} and {c2}. The peaks land on the same rows."),
    walk_head="The same rule with walkers and anti-walkers",
    walk_n=("1 million walkers", "10 million", "100 million"), walk_c="fringe contrast {c}",
    walk_cap=("Every walker breeds one child on each neighbouring cell. Children on white flip sign.",
              "Plus and minus on the same cell cancel. White line: the rule with ordinary numbers."),
    end_head="What is left",
    end=[("Storage", "one signed number per cell: a plus plane and a minus plane"),
         ("Rule", "the chessboard: white subtracts, black adds"),
         ("Readout", "white cell squared plus black neighbour squared (the Born rule, put in by hand)")],
    end_line="The complex number is spread over two neighbouring cells.",
    foot="Simulation: chessboard.py  ·  github.com/izaxon/dot-product-checks",
    dec=".", out="chessboard.mp4",
)
num = lambda x: f"{x:.2f}".replace(".", L["dec"])

D = data.load()
NX, NY, SX = sim.NX, sim.NY, sim.SCREEN_X
CELL, BIN = 3, 4
PW, PH = NX * CELL, NY * CELL
LX0, RX0, PY0 = 55, 670, 122
WALL_C, DET_C, SCREEN_C = (96, 106, 120), (17, 21, 27), (150, 160, 172)
BASE = np.empty((NX, NY, 3), np.float32)
BASE[:] = PANEL
BASE[~sim.OPEN] = WALL_C
BASE[SX + 1:] = DET_C
BASE[SX] = SCREEN_C
F_WAVE = data.F_WAVE
C_REF = np.array([np.abs(f).max() for f in D["cf"]])
R_REF = np.array([np.abs(f).max() for f in D["rf"]])
CONTRAST = dict(c=signed.contrast(D["cs"][-1]), r=signed.contrast(D["rs"][-1]),
                **{str(k): signed.contrast(D[f"s{k}"]) for k in (6, 7, 8)})


def blend(field, alpha, colour):
    return field + alpha[..., None] * (np.array(colour, np.float32) - field)


def paste(img, field, x0, y0, cell):
    arr = np.clip(field, 0, 255).astype(np.uint8).transpose(1, 0, 2)
    w, h = int(round(arr.shape[1] * cell * SS)), int(round(arr.shape[0] * cell * SS))
    img.paste(Image.fromarray(arr).resize((w, h), Image.NEAREST), (int(round(x0 * SS)), int(round(y0 * SS))))


def signed_field(field, values, ref, alpha):
    re = values / (0.75 * ref)
    amp = np.clip(np.abs(re), 0, 1) ** 0.5 * alpha * sim.OPEN
    amp[SX:] = 0
    field = blend(field, amp * (re > 0), AMBER)
    return blend(field, amp * (re < 0), BLUE)


def intensity_field(field, amap, alpha, decades=3.0):
    v = np.clip((np.log10(amap / amap.max() + 1e-15) + decades) / decades, 0, 1) ** 1.5 * sim.OPEN
    v[SX:] = 0
    return blend(field, v * alpha * 0.9, TEAL)


def bars(d, bx, y0, cell, width, screen, vmax, colour, outline=None):
    prof = screen.reshape(-1, BIN).sum(1)
    for b, p in enumerate(prof):
        if p > 0:
            y = y0 + b * BIN * cell
            rect(d, bx, y + 1, bx + max(1.5, width * p / vmax), y + BIN * cell - 1, fill=colour)
    if outline is not None:
        o = outline.reshape(-1, BIN).sum(1)
        line(d, [(bx + width * p / o.max(), y0 + (b + 0.5) * BIN * cell) for b, p in enumerate(o)], (236, 240, 245), 1.6)


# ------------------------------------------------------------------ scene 1: title
def scene_title(t):
    img, d = new_frame()
    a = ease(ramp(t, 0.1, 1.2))
    s = 40
    for i in range(W // s):
        for j in range(H // s):
            if (i + j) % 2 == 0:
                rect(d, i * s, j * s, (i + 1) * s, (j + 1) * s, fill=mix(BG, (30, 36, 46), a))
    rect(d, 170, 250, 1110, 470, fill=BG, radius=18)
    text(d, 640, 320, L["title"], 68, "Bold", TXT, ease(ramp(t, 0.2, 0.9)))
    text(d, 640, 398, L["title_sub"], 32, "Regular", DIM, ease(ramp(t, 0.8, 1.5)))
    return img


# ------------------------------------------------------------------ scene 2: the rule on a small board
GX, GY, GC = 13, 7, 62
GX0, GY0 = (W - GX * GC) / 2, 132
gx, gy = np.arange(GX)[:, None], np.arange(GY)[None, :]
GWHITE = (gx + gy) % 2 == 0
_p = np.exp(-(gx - 3.0) ** 2 / (4 * 1.5**2) + 1j * (np.pi / 3) * gx) * np.ones((1, GY))
G0 = np.where(GWHITE, _p.real, _p.imag)
GDT = 0.35


def g_nb(f):
    out = np.zeros_like(f)
    out[1:] += f[:-1]; out[:-1] += f[1:]; out[:, 1:] += f[:, :-1]; out[:, :-1] += f[:, 1:]
    return out


G_STATES = [G0]
for _ in range(60):
    f = G_STATES[-1]
    G_STATES.append(f + np.where(GWHITE, -g_nb(f) * GDT, 0))        # white half-step
    f = G_STATES[-1]
    G_STATES.append(f + np.where(~GWHITE, g_nb(f) * GDT, 0))        # black half-step
T_SLOW0, HALF_SLOW, N_SLOW, HALF_FAST = 1.4, 0.8, 6, 0.14


def scene_rule(t):
    img, d = new_frame()
    text(d, 640, 52, L["rule_head"], 40, "SemiBold", TXT, ease(ramp(t, 0.0, 0.5)))
    text(d, 640, 96, L["rule_sub"], 22, "Regular", DIM, ease(ramp(t, 0.3, 0.8)))
    t_fast0 = T_SLOW0 + N_SLOW * HALF_SLOW
    if t < T_SLOW0:
        k, frac = 0, 0.0
    elif t < t_fast0:
        k, frac = divmod((t - T_SLOW0) / HALF_SLOW, 1)
        frac = ease(ramp(frac, 0.25, 0.9))
    else:
        k, frac = divmod((t - t_fast0) / HALF_FAST, 1)
        k += N_SLOW
    k = int(min(k, len(G_STATES) - 2))
    vals = G_STATES[k] + (G_STATES[k + 1] - G_STATES[k]) * frac
    white_turn = k % 2 == 0
    active = t >= T_SLOW0
    a = ease(ramp(t, 0.2, 0.9))
    for i in range(GX):
        for j in range(GY):
            x0, y0 = GX0 + i * GC, GY0 + j * GC
            w = GWHITE[i, j]
            base = (46, 53, 66) if w else (27, 32, 41)
            lit = active and t < t_fast0 and (w == white_turn)
            rect(d, x0 + 1.5, y0 + 1.5, x0 + GC - 1.5, y0 + GC - 1.5, fill=mix(BG, base, a), radius=5,
                 outline=mix(BG, TXT, 0.55) if lit else None, width=1.5)
            v = vals[i, j]
            r = 23 * min(1.0, abs(v)) ** 0.5
            if r > 1.2:
                dot(d, x0 + GC / 2, y0 + GC / 2, r, fill=mix(base, AMBER if v > 0 else BLUE, a))
    if active and t < t_fast0:                                         # arrows into one sample cell
        ci, cj = (6, 3) if not white_turn else (5, 3)
        if GWHITE[ci, cj] != white_turn:
            ci += 1
        cx, cy = GX0 + (ci + 0.5) * GC, GY0 + (cj + 0.5) * GC
        p = ramp(((t - T_SLOW0) / HALF_SLOW) % 1, 0.0, 0.3)
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            sx, sy = cx + di * GC * 0.72, cy + dj * GC * 0.72
            ex, ey = cx + di * GC * 0.36, cy + dj * GC * 0.36
            line(d, [(sx, sy), (sx + (ex - sx) * p, sy + (ey - sy) * p)], TXT, 2.5)
            if p > 0.95:
                for s in (-1, 1):
                    line(d, [(ex, ey), (ex + di * 9 + s * dj * 6, ey + dj * 9 + s * di * 6)], TXT, 2.5)
    ya = GY0 + GY * GC + 44
    aw = ease(ramp(t, 0.9, 1.4))
    on_w = active and (white_turn or t >= t_fast0)
    on_b = active and ((not white_turn) or t >= t_fast0)
    text(d, 640, ya, L["rule_w"], 28, "Medium", TXT if on_w else DIM, aw)
    text(d, 640, ya + 42, L["rule_b"], 28, "Medium", TXT if on_b else DIM, aw)
    cap = L["rule_slow"] if t < t_fast0 else L["rule_fast"]
    text(d, 640, 690, cap, 24, "Regular", AMBER if t >= t_fast0 else DIM, ease(ramp(t, T_SLOW0, T_SLOW0 + 0.4)))
    for k_, (lab, c) in enumerate(((L["plus"], AMBER), (L["minus"], BLUE))):
        dot(d, 72, 620 + k_ * 34, 9, fill=mix(BG, c, a))
        text(d, 92, 620 + k_ * 34, lab, 20, "Regular", DIM, a, "lm")
    return img


# ------------------------------------------------------------------ scene 3: complex wave vs chessboard
T_W0 = 1.3
T_W1 = T_W0 + F_WAVE / FPS
T_MAIN = T_W1 + 7.0


def scene_main(t):
    img, d = new_frame()
    fade = ease(ramp(t, 0.0, 0.6))
    text(d, 640, 44, L["main_head"], 36, "SemiBold", TXT, fade)
    fv = int(np.clip((t - T_W0) * FPS, 0, F_WAVE - 1))
    wave_a = ramp(t, T_W0 - 0.5, T_W0) * (1 - ramp(t, T_W1 - 0.2, T_W1 + 0.6))
    map_a = ease(ramp(t, T_W1 - 0.5, T_W1 + 0.9))
    for x0, frames, ref, amap, scr, lab, sub in (
            (LX0, D["cf"], C_REF, D["cm"], D["cs"], L["left"], L["left_sub"]),
            (RX0, D["rf"], R_REF, D["rm"], D["rs"], L["right"], L["right_sub"])):
        field = BASE.copy()
        if map_a > 0:
            field = intensity_field(field, amap, map_a)
        if wave_a > 0:
            field = signed_field(field, frames[fv], max(ref[fv], 0.45 * ref.max()), wave_a)
        paste(img, field, x0, PY0, CELL)
        cur = scr[fv] if t >= T_W0 else np.zeros(NY)
        bars(d, x0 + (SX + 4) * CELL, PY0, CELL, (NX - SX - 5) * CELL, cur, scr[-1].reshape(-1, BIN).sum(1).max(), TEAL)
        rect(d, x0 - 2, PY0 - 2, x0 + PW + 2, PY0 + PH + 2, outline=mix(BG, (60, 68, 80), fade), width=1.5, radius=4)
        text(d, x0, PY0 - 22, lab, 26, "SemiBold", TXT, fade, "lm")
        text(d, x0 + text_w(lab, 26, "SemiBold") + 14, PY0 - 21, sub, 20, "Regular", DIM, fade, "lm")
    caps = [(0.3, T_W0 + 3.2, L["cap1"]), (T_W0 + 3.2, T_W1 - 0.4, L["cap2"]),
            (T_W1 - 0.4, T_MAIN + 1, (L["cap3"][0], L["cap3"][1].format(c1=num(CONTRAST["c"]), c2=num(CONTRAST["r"]))))]
    for t0, t1, (big, small) in caps:
        a = ease(ramp(t, t0, t0 + 0.4)) * (1 - ease(ramp(t, t1 - 0.3, t1)))
        text(d, 640, 652, big, 30, "SemiBold", TXT, a)
        text(d, 640, 690, small, 21, "Regular", DIM, a)
    return img


# ------------------------------------------------------------------ scene 4: walkers and anti-walkers
X0C, WC = 55, 2.2


def scene_walkers(t):
    img, d = new_frame()
    text(d, 640, 52, L["walk_head"], 38, "SemiBold", TXT, ease(ramp(t, 0.0, 0.5)))
    mw, bw, gap = (SX + 1 - X0C) * WC, 104, 46
    total = 3 * (mw + 12 + bw) + 2 * gap
    for k, key in enumerate((6, 7, 8)):
        a = ease(ramp(t, 0.7 + k * 2.3, 1.5 + k * 2.3))
        px, py = (W - total) / 2 + k * (mw + 12 + bw + gap), 150
        amap = D[f"m{key}"][X0C:SX + 1]
        ref = amap[sim.WALL_X1 - X0C + 6:SX - X0C].max()
        v = np.clip((np.log10(amap / ref + 1e-15) + 2.2) / 2.2, 0, 1) ** 1.3 * a
        field = np.empty(amap.shape + (3,), np.float32)
        field[:] = mix(BG, PANEL, a)
        field = blend(field, v, TEAL)
        field[~sim.OPEN[X0C:SX + 1]] = mix(BG, WALL_C, a)
        field[SX - X0C] = mix(BG, SCREEN_C, a)
        paste(img, field, px, py, WC)
        grow = ease(ramp(t, 1.1 + k * 2.3, 2.3 + k * 2.3))
        scr = D[f"s{key}"]
        bars(d, px + mw + 12, py, WC, bw, scr * grow, scr.reshape(-1, BIN).sum(1).max(), mix(BG, TEAL, a),
             outline=D["rs"][-1] if a > 0.99 else None)
        text(d, px, py - 46, L["walk_n"][k], 24, "SemiBold", TXT, a, "lm")
        text(d, px, py - 18, L["walk_c"].format(c=num(CONTRAST[str(key)])), 20, "Regular", DIM, a, "lm")
    a = ease(ramp(t, 7.8, 8.5))
    text(d, 640, 574, L["walk_cap"][0], 25, "Regular", TXT, ease(ramp(t, 0.5, 1.1)))
    text(d, 640, 612, L["walk_cap"][1], 21, "Regular", DIM, ease(ramp(t, 0.9, 1.5)))
    return img


# ------------------------------------------------------------------ scene 5: what is left
def scene_end(t):
    img, d = new_frame()
    text(d, 640, 78, L["end_head"], 40, "SemiBold", TXT, ease(ramp(t, 0.0, 0.5)))
    for i, (head, sub) in enumerate(L["end"]):
        a = ease(ramp(t, 0.6 + i * 0.8, 1.2 + i * 0.8))
        y = 196 + i * 112
        rect(d, 130, y - 44, 1150, y + 44, fill=mix(BG, PANEL, a), radius=14)
        text(d, 166, y - 14, head, 30, "SemiBold", TEAL, a, "lm", PANEL)
        text(d, 166, y + 20, sub, 22, "Regular", TXT, a, "lm", PANEL)
    text(d, 640, 566, L["end_line"], 30, "Medium", AMBER, ease(ramp(t, 3.4, 4.1)))
    text(d, 640, 668, L["foot"], 19, "Regular", DIM, ease(ramp(t, 4.2, 4.8)))
    return img


SCENES = [(scene_title, 3.8), (scene_rule, 13.5), (scene_main, T_MAIN), (scene_walkers, 13.0), (scene_end, 8.0)]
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
        picks = [(1, 2.0), (1, 9.5), (2, T_W0 + 5.6), (2, T_MAIN - 1.0), (3, 12.0), (4, 7.0), (0, 3.0), (1, 4.3)]
        for i, (k, t) in enumerate(picks):
            frame(k, t).save(f"{OUT}/preview/p{i}.png")
        print("total", round(sum(s[1] for s in SCENES), 1), CONTRAST)
    else:
        which = [int(a) - 1 for a in sys.argv[2:]] or range(len(SCENES))
        for k in which:
            render_scene(k)
        with open(f"{OUT}/list.txt", "w") as fh:
            fh.writelines(f"file 'scene{k + 1}.mp4'\n" for k in range(len(SCENES)))
        subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i",
                               f"{OUT}/list.txt", "-c", "copy", "-movflags", "+faststart", f"{OUT}/final.tmp.mp4"])
        os.replace(f"{OUT}/final.tmp.mp4", f"{OUT}/{L['out']}")
        print("done")
