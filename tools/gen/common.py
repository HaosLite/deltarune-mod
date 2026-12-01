"""Общие помощники генератора ресурсов Dark Fountains."""
import colorsys
import json
import math
import os
import random

from PIL import Image

PROJECT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RES = os.path.join(PROJECT, "src", "main", "resources")
ASSETS = os.path.join(RES, "assets", "darkfountains")
DATA = os.path.join(RES, "data")
JAVA = os.path.join(PROJECT, "src", "main", "java", "ru", "danil", "darkfountains")
PREVIEW = os.path.join(PROJECT, "tools", "preview")
MOD = "darkfountains"


def out(*parts):
    p = os.path.join(*parts)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    return p


def write_json(path, data):
    with open(out(path), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def write_text(path, text):
    with open(out(path), "w", encoding="utf-8") as f:
        f.write(text)


def hexc(h, a=255):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


def clamp(v, lo=0, hi=255):
    return max(lo, min(hi, int(round(v))))


def mul(c, k):
    return (clamp(c[0] * k), clamp(c[1] * k), clamp(c[2] * k), c[3] if len(c) > 3 else 255)


def mix(a, b, t):
    a = a if len(a) == 4 else a + (255,)
    b = b if len(b) == 4 else b + (255,)
    return tuple(clamp(a[i] + (b[i] - a[i]) * t) for i in range(4))


def hue_shift(c, dh=0.0, ds=0.0, dv=0.0):
    r, g, b = c[0] / 255, c[1] / 255, c[2] / 255
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    h = (h + dh) % 1.0
    s = max(0, min(1, s + ds))
    v = max(0, min(1, v + dv))
    r, g, b = colorsys.hsv_to_rgb(h, s, v)
    return (clamp(r * 255), clamp(g * 255), clamp(b * 255), c[3] if len(c) > 3 else 255)


def rng(seed):
    return random.Random(seed)


def save(img, path):
    img.save(out(path))


def new(w, h, color=(0, 0, 0, 0)):
    return Image.new("RGBA", (w, h), color)


def value_noise(w, h, scale, seed):
    """Плавный шум 0..1 (для пятен, трещин и т.п.)."""
    r = rng(seed)
    gw, gh = w // scale + 2, h // scale + 2
    grid = [[r.random() for _ in range(gw)] for _ in range(gh)]
    out_ = [[0.0] * w for _ in range(h)]
    for y in range(h):
        for x in range(w):
            gx, gy = x / scale, y / scale
            x0, y0 = int(gx), int(gy)
            tx, ty = gx - x0, gy - y0
            tx = tx * tx * (3 - 2 * tx)
            ty = ty * ty * (3 - 2 * ty)
            a = grid[y0][x0] * (1 - tx) + grid[y0][x0 + 1] * tx
            b = grid[y0 + 1][x0] * (1 - tx) + grid[y0 + 1][x0 + 1] * tx
            out_[y][x] = a * (1 - ty) + b * ty
    return out_
