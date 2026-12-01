"""Core helpers: paths, colours, model specs, UV packing and the box-UV texture painter.

Model coordinates follow Minecraft entity models: Y points DOWN, the ground is at y = 24 for
root parts, the entity faces -Z (north), the entity's right hand side is -X.
"""
import json
import math
import os
import random

from PIL import Image

PROJECT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RES = os.path.join(PROJECT, "src", "main", "resources")
JAVA = os.path.join(PROJECT, "src", "main", "java", "ru", "danil", "darkfountains")
MOD = "darkfountains"


# ----------------------------------------------------------------------------- io

def out_path(*parts):
    p = os.path.join(RES, *parts)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    return p


def write_json(rel, data):
    with open(out_path(*rel.split("/")), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")


def save_png(img, rel):
    img.save(out_path(*rel.split("/")))


# ------------------------------------------------------------------------- colours

def hexc(h):
    h = h.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def clamp(v):
    return max(0, min(255, int(round(v))))


def mul(c, k):
    return tuple(clamp(x * k) for x in c[:3])


def mix(a, b, t):
    return tuple(clamp(a[i] + (b[i] - a[i]) * t) for i in range(3))


def add(c, d):
    return tuple(clamp(c[i] + d) for i in range(3))


def rgba(c, a=255):
    return (c[0], c[1], c[2], a)


# ---------------------------------------------------------------------- model spec

class Part:
    """One cuboid (or an empty group when box is None).

    box   = (x, y, z, w, h, d) offset and size relative to the pivot (sizes must be integers)
    pivot = position relative to the parent's pivot
    rot   = (pitch, yaw, roll) in radians
    """

    def __init__(self, name, box=None, pivot=(0, 0, 0), rot=(0, 0, 0), parent=None, mat="stone",
                 col=None, faces=None, feats=None, dil=0.0, anim=None, phase=0.0, amp=1.0,
                 uv=None, mirror_of=None, glow=False, outline=True, shade=True):
        self.name = name
        self.box = box
        self.pivot = pivot
        self.rot = rot
        self.parent = parent
        self.mat = mat
        self.col = col or {}
        self.faces = faces or {}
        self.feats = feats or []
        self.dil = dil
        self.anim = anim
        self.phase = phase
        self.amp = amp
        self.uv = uv
        self.mirror_of = mirror_of
        self.glow = glow  # whole part glows
        self.outline = outline
        self.shade = shade
        if box is not None:
            for s in box[3:]:
                if abs(s - round(s)) > 1e-6:
                    raise ValueError(f"{name}: box sizes must be integers: {box}")

    @property
    def size(self):
        return tuple(int(round(s)) for s in self.box[3:])

    def footprint(self):
        w, h, d = self.size
        return (2 * (d + w), d + h)


class Model:
    def __init__(self, mid, parts, base="custom", tex=None, fixed=None, notes=""):
        self.id = mid
        self.parts = parts
        self.base = base          # "custom" or "biped"
        self.tex = tex            # (W, H) or None for automatic
        self.fixed = fixed or []  # list of (u, v, w, h) regions already used (biped)
        self.notes = notes
        self.by_name = {p.name: p for p in parts}
        for p in parts:
            if p.parent and p.parent not in self.by_name and base != "biped":
                raise ValueError(f"{mid}: unknown parent {p.parent} for {p.name}")

    def path_of(self, part):
        names = [part.name]
        p = part
        while p.parent:
            parent = self.by_name.get(p.parent)
            names.append(p.parent)
            if parent is None:
                break
            p = parent
        return "/".join(reversed(names))


# ------------------------------------------------------------------------ packing

def pack(model):
    """Assign UVs to every part without a fixed uv. Returns texture size (W, H)."""
    todo = [p for p in model.parts if p.box is not None and p.uv is None and p.mirror_of is None]
    todo.sort(key=lambda p: (-p.footprint()[1], -p.footprint()[0]))
    sizes = [model.tex] if model.tex else [(32, 32), (64, 32), (64, 64), (128, 64), (128, 128), (256, 128), (256, 256)]
    for (W, H) in sizes:
        grid = [[False] * W for _ in range(H)]
        ok = True

        def mark(u, v, w, h):
            for y in range(v, v + h):
                for x in range(u, u + w):
                    grid[y][x] = True

        for (u, v, w, h) in model.fixed:
            mark(u, v, w, h)
        for p in model.parts:
            if p.box is not None and p.uv is not None and p.mirror_of is None:
                fw, fh = p.footprint()
                if p.uv[0] + fw <= W and p.uv[1] + fh <= H:
                    mark(p.uv[0], p.uv[1], fw, fh)
        placed = {}
        for p in todo:
            fw, fh = p.footprint()
            spot = None
            for v in range(0, H - fh + 1):
                for u in range(0, W - fw + 1):
                    if not grid[v][u] and not grid[v][u + fw - 1] and not grid[v + fh - 1][u]:
                        if all(not grid[y][x] for y in range(v, v + fh) for x in range(u, u + fw)):
                            spot = (u, v)
                            break
                if spot:
                    break
            if spot is None:
                ok = False
                break
            placed[p.name] = spot
            mark(spot[0], spot[1], fw, fh)
        if ok:
            for p in todo:
                p.uv = placed[p.name]
            for p in model.parts:
                if p.mirror_of is not None:
                    p.uv = model.by_name[p.mirror_of].uv
            model.tex = (W, H)
            return (W, H)
    raise RuntimeError(f"cannot pack model {model.id}")


# ------------------------------------------------------------------------ painter

FACE_SHADE = {"top": 1.12, "bottom": 0.72, "front": 1.0, "back": 0.86, "right": 0.93, "left": 0.93}


def face_rects(part):
    u, v = part.uv
    w, h, d = part.size
    return {
        "top": (u + d, v, w, d),
        "bottom": (u + d + w, v, w, d),
        "right": (u, v + d, d, h),
        "front": (u + d, v + d, w, h),
        "left": (u + d + w, v + d, d, h),
        "back": (u + d + w + d, v + d, w, h),
    }


class Canvas:
    def __init__(self, w, h):
        self.img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        self.px = self.img.load()
        self.gx = self.glow.load()
        self.w = w
        self.h = h

    def put(self, x, y, c, a=255):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.px[x, y] = rgba(c, a)

    def get(self, x, y):
        return self.px[x, y]

    def glowput(self, x, y, c):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.gx[x, y] = rgba(c, 255)

    def clear(self, x, y):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.px[x, y] = (0, 0, 0, 0)


# Each material returns the colour of a pixel. (fx, fy) = position inside the face,
# (fw, fh) = face size, face = face name, r = random generator, col = colour dict.

def _n(r, amt):
    return 1.0 + (r.random() - 0.5) * amt


def m_stone(fx, fy, fw, fh, face, r, col):
    base = hexc(col.get("base", "#3a3646"))
    c = mul(base, _n(r, 0.22))
    if r.random() < 0.08:
        c = mul(base, 0.75)
    return c


def m_metal(fx, fy, fw, fh, face, r, col):
    base = hexc(col.get("base", "#4a4a58"))
    t = (fx / max(1, fw - 1)) * 0.5 + (fy / max(1, fh - 1)) * 0.5
    c = mul(base, 1.18 - t * 0.35)
    return mul(c, _n(r, 0.06))


def m_cloth(fx, fy, fw, fh, face, r, col):
    base = hexc(col.get("base", "#2a2238"))
    c = mul(base, _n(r, 0.12))
    if (fx + fy) % 4 == 0:
        c = mul(c, 0.9)
    return c


def m_wood(fx, fy, fw, fh, face, r, col):
    base = hexc(col.get("base", "#4a3020"))
    c = mul(base, _n(r, 0.1))
    if face in ("top", "bottom"):
        if fx % 4 == 0:
            c = mul(c, 0.82)
    elif fy % 4 == 3:
        c = mul(c, 0.78)
    elif r.random() < 0.12:
        c = mul(c, 0.9)
    return c


def m_fur(fx, fy, fw, fh, face, r, col):
    base = hexc(col.get("base", "#17131f"))
    hi = hexc(col.get("light", "#3a2a52"))
    c = mul(base, _n(r, 0.25))
    if r.random() < 0.16:
        c = mix(c, hi, 0.55)
    return c


def m_goo(fx, fy, fw, fh, face, r, col):
    base = hexc(col.get("base", "#10102a"))
    hi = hexc(col.get("light", "#3a3a7a"))
    c = mul(base, _n(r, 0.1))
    if face in ("top", "front") and fx <= 1 and fy <= 1:
        c = hi
    if r.random() < 0.05:
        c = mix(c, hi, 0.5)
    return c


def m_leaf(fx, fy, fw, fh, face, r, col):
    base = hexc(col.get("base", "#1f4a3f"))
    vein = hexc(col.get("accent", "#5a2a6b"))
    c = mul(base, _n(r, 0.3))
    if r.random() < 0.07:
        c = vein
    return c


def m_chitin(fx, fy, fw, fh, face, r, col):
    base = hexc(col.get("base", "#141a33"))
    c = mul(base, _n(r, 0.12))
    if face == "top" and fx == fw // 2:
        c = mul(base, 0.6)
    return c


def m_paper(fx, fy, fw, fh, face, r, col):
    base = hexc(col.get("base", "#e8dcc0"))
    c = mul(base, _n(r, 0.05))
    if fy % 2 == 1:
        c = mul(c, 0.9)
    return c


def m_flat(fx, fy, fw, fh, face, r, col):
    return mul(hexc(col.get("base", "#888888")), _n(r, 0.04))


def m_ember(fx, fy, fw, fh, face, r, col):
    base = hexc(col.get("base", "#ffb347"))
    return mul(base, _n(r, 0.18))


MATS = {
    "stone": m_stone, "metal": m_metal, "cloth": m_cloth, "wood": m_wood, "fur": m_fur, "goo": m_goo,
    "leaf": m_leaf, "chitin": m_chitin, "paper": m_paper, "flat": m_flat, "ember": m_ember,
}


def paint_model(model, seed=0):
    W, H = model.tex
    cv = Canvas(W, H)
    rng = random.Random(seed or hash(model.id) & 0xFFFF)
    for p in model.parts:
        if p.box is None or p.mirror_of is not None:
            continue
        paint_part(cv, p, rng)
    return cv


def paint_part(cv, p, rng):
    rects = face_rects(p)
    for face, (x0, y0, fw, fh) in rects.items():
        if fw <= 0 or fh <= 0:
            continue
        spec = p.faces.get(face, {})
        if isinstance(spec, str):
            spec = {"mat": spec}
        if spec.get("skip"):
            continue
        mat = MATS[spec.get("mat", p.mat)]
        col = dict(p.col)
        col.update(spec.get("col", {}))
        k = FACE_SHADE[face] if p.shade else 1.0
        for fy in range(fh):
            for fx in range(fw):
                c = mat(fx, fy, fw, fh, face, rng, col)
                c = mul(c, k)
                cv.put(x0 + fx, y0 + fy, c)
                if p.glow:
                    cv.glowput(x0 + fx, y0 + fy, mul(c, 1.0))
        if p.outline and fw > 2 and fh > 2:
            dark = spec.get("outline", p.col.get("outline"))
            for fy in range(fh):
                for fx in range(fw):
                    if fx in (0, fw - 1) or fy in (0, fh - 1):
                        r0, g0, b0, a0 = cv.get(x0 + fx, y0 + fy)
                        if a0:
                            c = hexc(dark) if dark else mul((r0, g0, b0), 0.72)
                            cv.put(x0 + fx, y0 + fy, c)
    for feat in p.feats:
        apply_feature(cv, p, rects, feat, rng)


def _faces_of(feat, rects):
    f = feat.get("face", "front")
    if f == "*":
        return list(rects.keys())
    if f == "sides":
        return ["front", "back", "left", "right"]
    if isinstance(f, (list, tuple)):
        return list(f)
    return [f]


def apply_feature(cv, p, rects, feat, rng):
    t = feat["type"]
    if t == "custom":
        feat["fn"](cv, p, rects, rng)
        return
    for face in _faces_of(feat, rects):
        x0, y0, fw, fh = rects[face]
        if fw <= 0 or fh <= 0:
            continue
        color = hexc(feat.get("color", "#ffffff"))
        glow = feat.get("glow", False)

        def put(x, y, c=color, g=glow):
            if 0 <= x < fw and 0 <= y < fh:
                cv.put(x0 + x, y0 + y, c)
                if g:
                    cv.glowput(x0 + x, y0 + y, c)

        if t == "eyes":
            ew, eh = feat.get("size", (1, 1))
            for (ex, ey) in feat["at"]:
                for dy in range(eh):
                    for dx in range(ew):
                        put(ex + dx, ey + dy)
                if "pupil" in feat:
                    pc = hexc(feat["pupil"])
                    px, py = feat.get("pupil_at", (0, 0))
                    put(ex + px, ey + py, pc, feat.get("pupil_glow", False))
                if "socket" in feat:
                    sc = hexc(feat["socket"])
                    for dy in range(-1, eh + 1):
                        for dx in range(-1, ew + 1):
                            if dx in (-1, ew) or dy in (-1, eh):
                                if 0 <= ex + dx < fw and 0 <= ey + dy < fh:
                                    cv.put(x0 + ex + dx, y0 + ey + dy, sc)
        elif t == "pixels":
            for (ex, ey) in feat["at"]:
                put(ex, ey)
        elif t == "rect":
            rx, ry, rw, rh = feat["at"]
            if rx < 0:
                rx = fw + rx
            if ry < 0:
                ry = fh + ry
            for y in range(ry, ry + rh):
                for x in range(rx, rx + rw):
                    put(x, y)
        elif t == "band":
            y = feat.get("y", 0)
            if y < 0:
                y = fh + y
            for yy in range(y, y + feat.get("h", 1)):
                for x in range(fw):
                    put(x, yy)
        elif t == "vband":
            x = feat.get("x", 0)
            if x == "mid":
                x = fw // 2 - feat.get("w", 1) // 2
            if x < 0:
                x = fw + x
            for xx in range(x, x + feat.get("w", 1)):
                for y in range(fh):
                    put(xx, y)
        elif t == "border":
            for y in range(fh):
                for x in range(fw):
                    if x in (0, fw - 1) or y in (0, fh - 1):
                        put(x, y)
        elif t == "spots":
            n = feat.get("n", 3)
            for _ in range(n):
                sx, sy = rng.randrange(fw), rng.randrange(fh)
                put(sx, sy)
                if feat.get("big") and fw > 2 and fh > 2:
                    put(sx + 1, sy)
                    put(sx, sy + 1)
                    put(sx + 1, sy + 1, mul(color, 0.8))
        elif t == "cracks":
            n = feat.get("n", 2)
            for _ in range(n):
                x, y = rng.randrange(fw), rng.randrange(fh)
                ln = feat.get("len", 4)
                for _ in range(ln):
                    put(x, y)
                    x += rng.choice((-1, 0, 1))
                    y += rng.choice((0, 1, 1))
        elif t == "diag":
            step = feat.get("step", 4)
            for y in range(fh):
                for x in range(fw):
                    if (x + y) % step == 0:
                        put(x, y)
        elif t == "checker":
            c2 = hexc(feat.get("color2", "#000000"))
            for y in range(fh):
                for x in range(fw):
                    if (x // 2 + y // 2) % 2 == 0:
                        put(x, y)
                    else:
                        put(x, y, c2, False)
        elif t == "rivets":
            for (rx, ry) in [(1, 1), (fw - 2, 1), (1, fh - 2), (fw - 2, fh - 2)]:
                put(rx, ry)
        elif t == "gradient":
            c2 = hexc(feat.get("color2", "#000000"))
            for y in range(fh):
                for x in range(fw):
                    r0, g0, b0, a0 = cv.get(x0 + x, y0 + y)
                    tt = y / max(1, fh - 1)
                    if feat.get("dir") == "x":
                        tt = x / max(1, fw - 1)
                    tgt = mix(color, c2, tt)
                    cv.put(x0 + x, y0 + y, mix((r0, g0, b0), tgt, feat.get("k", 0.5)))
        elif t == "lines":
            for y in range(feat.get("start", 1), fh - 1, feat.get("step", 2)):
                for x in range(1, fw - 1):
                    if rng.random() < feat.get("density", 0.7):
                        put(x, y)
        elif t == "clear":
            rx, ry, rw, rh = feat["at"]
            for y in range(ry, ry + rh):
                for x in range(rx, rx + rw):
                    if 0 <= x < fw and 0 <= y < fh:
                        cv.clear(x0 + x, y0 + y)
        elif t == "teeth":
            # zig-zag teeth along the top or bottom edge
            edge = feat.get("edge", "bottom")
            for x in range(fw):
                hgt = 2 if x % 3 == 1 else 1
                for k in range(hgt):
                    y = fh - 1 - k if edge == "bottom" else k
                    put(x, y)
        else:
            raise ValueError("unknown feature " + t)
