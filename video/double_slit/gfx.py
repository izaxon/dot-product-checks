"""Small drawing helpers shared by the video scripts (Pillow, 2x supersampled)."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS, SS = 1280, 720, 30, 2
BG, PANEL, TXT, DIM = (14, 17, 22), (24, 29, 37), (230, 237, 243), (139, 148, 158)
AMBER, BLUE, GREEN, RED, TEAL = (242, 163, 58), (88, 166, 255), (63, 185, 80), (248, 81, 73), (45, 212, 191)
FONT_DIR = "/usr/share/fonts/opentype/inter/"
OUT = os.path.dirname(os.path.abspath(__file__))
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


