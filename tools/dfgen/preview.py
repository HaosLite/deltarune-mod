"""Tiny software renderer for box models: used to check textures/UVs and make preview sheets."""
import math

from PIL import Image, ImageDraw


def _rot_zyx(roll, yaw, pitch):
    cz, sz = math.cos(roll), math.sin(roll)
    cy, sy = math.cos(yaw), math.sin(yaw)
    cx, sx = math.cos(pitch), math.sin(pitch)
    rz = [[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]
    ry = [[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]
    rx = [[1, 0, 0], [0, cx, -sx], [0, sx, cx]]
    return _mm(_mm(rz, ry), rx)


def _mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def _mv(m, v):
    return [sum(m[i][k] * v[k] for k in range(3)) for i in range(3)]


class Xf:
    def __init__(self, r=None, t=None):
        self.r = r or [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
        self.t = t or [0, 0, 0]

    def then(self, pivot, rot):
        # self * T(pivot) * R(rot)
        t = [self.t[i] + _mv(self.r, pivot)[i] for i in range(3)]
        r = _mm(self.r, _rot_zyx(rot[2], rot[1], rot[0]))
        return Xf(r, t)

    def apply(self, v):
        w = _mv(self.r, v)
        return [w[i] + self.t[i] for i in range(3)]


def quads_of(model, part, xf, extra_dil=0.0):
    x, y, z, w, h, d = part.box
    W, H = model.tex
    dil = part.dil + extra_dil
    x0, y0, z0 = x - dil, y - dil, z - dil
    x1, y1, z1 = x + w + dil, y + h + dil, z + d + dil
    if part.mirror_of is not None:
        x0, x1 = x1, x0
    u, v = part.uv
    w, h, d = part.size
    V = {
        1: (x0, y0, z0), 2: (x1, y0, z0), 3: (x1, y1, z0), 4: (x0, y1, z0),
        5: (x0, y0, z1), 6: (x1, y0, z1), 7: (x1, y1, z1), 8: (x0, y1, z1),
    }
    j, k, l, m, n, o = u, u + d, u + d + w, u + d + 2 * w, u + 2 * d + w, u + 2 * d + 2 * w
    p, q, r = v, v + d, v + d + h
    faces = [
        ((6, 5, 1, 2), (k, p, l, q)),
        ((3, 4, 8, 7), (l, q, m, p)),
        ((1, 5, 8, 4), (j, q, k, r)),
        ((2, 1, 4, 3), (k, q, l, r)),
        ((6, 2, 3, 7), (l, q, n, r)),
        ((5, 6, 7, 8), (n, q, o, r)),
    ]
    out = []
    for verts, (u1, v1, u2, v2) in faces:
        uvs = [(u2, v1), (u1, v1), (u1, v2), (u2, v2)]
        if part.mirror_of is not None:
            pass
        pts = [xf.apply(V[i]) for i in verts]
        rect = (min(u1, u2), min(v1, v2), max(u1, u2), max(v1, v2))
        out.append((pts, uvs, rect))
    return out


def render(model, cv, size=220, yaw=-0.55, pitch=0.35, bg=(26, 20, 38), extra_parts=None):
    """Render model with its Canvas (cv.img / cv.glow). Returns a PIL image."""
    by = model.by_name
    xfs = {}

    def xf_of(p):
        if p.name in xfs:
            return xfs[p.name]
        base = Xf()
        if p.parent and p.parent in by:
            base = xf_of(by[p.parent])
        elif p.parent in ("head", "hat", "body", "right_arm", "left_arm", "right_leg", "left_leg"):
            base = BIPED_XF[p.parent]
        res = base.then(p.pivot, p.rot)
        xfs[p.name] = res
        return res

    quads = []
    for p in model.parts:
        if p.box is None:
            continue
        if p.name in BIPED_PIVOT and model.base == "biped":
            xf = Xf().then(BIPED_PIVOT[p.name], (0, 0, 0))
            dil = 0.5 if p.name == "hat" else 0.0
            quads += quads_of(model, p, xf, dil)
            if p.name in ("right_arm", "right_leg"):
                mirror = _MirrorPart(p, "left" + p.name[5:])
                quads += quads_of(model, mirror, Xf().then(BIPED_PIVOT[mirror.name], (0, 0, 0)))
            continue
        quads += quads_of(model, p, xf_of(p))
    view = _mm(_rot_zyx(0, 0, pitch), _rot_zyx(0, yaw, 0))
    tq = []
    for pts, uvs, rect in quads:
        vp = [_mv(view, pt) for pt in pts]
        tq.append((vp, uvs, rect))
    xs = [pt[0] for q in tq for pt in q[0]]
    ys = [pt[1] for q in tq for pt in q[0]]
    span = max(max(xs) - min(xs), max(ys) - min(ys), 1)
    scale = (size * 0.86) / span
    cx = (max(xs) + min(xs)) / 2
    cy = (max(ys) + min(ys)) / 2
    img = Image.new("RGB", (size, size), bg)
    zb = [[1e9] * size for _ in range(size)]
    pix = img.load()
    tex = cv.img.load()
    glow = cv.glow.load()
    L = _norm([-0.35, -0.85, -0.4])
    for vp, uvs, rect in tq:
        sp = [((pt[0] - cx) * scale + size / 2, (pt[1] - cy) * scale + size / 2, pt[2]) for pt in vp]
        n = _norm(_cross(_sub(vp[1], vp[0]), _sub(vp[2], vp[0])))
        shade = 0.62 + 0.38 * abs(n[0] * L[0] + n[1] * L[1] + n[2] * L[2])
        for tri in ((0, 1, 2), (0, 2, 3)):
            _raster(pix, zb, tex, glow, [sp[i] for i in tri], [uvs[i] for i in tri], rect, shade, size)
    return img


class _MirrorPart:
    def __init__(self, p, name):
        self.box = p.box
        self.uv = p.uv
        self.size = p.size
        self.dil = p.dil
        self.mirror_of = p.name
        self.name = name


BIPED_PIVOT = {"head": (0, 0, 0), "hat": (0, 0, 0), "body": (0, 0, 0), "right_arm": (-5, 2, 0), "left_arm": (5, 2, 0),
               "right_leg": (-1.9, 12, 0), "left_leg": (1.9, 12, 0)}
BIPED_XF = {k: Xf().then(v, (0, 0, 0)) for k, v in BIPED_PIVOT.items()}


def _sub(a, b):
    return [a[i] - b[i] for i in range(3)]


def _cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def _norm(a):
    l = math.sqrt(sum(x * x for x in a)) or 1.0
    return [x / l for x in a]


def _raster(pix, zb, tex, glow, P, UV, rect, shade, size):
    (x0, y0, z0), (x1, y1, z1), (x2, y2, z2) = P
    minx, maxx = int(max(0, math.floor(min(x0, x1, x2)))), int(min(size - 1, math.ceil(max(x0, x1, x2))))
    miny, maxy = int(max(0, math.floor(min(y0, y1, y2)))), int(min(size - 1, math.ceil(max(y0, y1, y2))))
    den = (y1 - y2) * (x0 - x2) + (x2 - x1) * (y0 - y2)
    if abs(den) < 1e-9:
        return
    ru0, rv0, ru1, rv1 = rect
    for py in range(miny, maxy + 1):
        for px in range(minx, maxx + 1):
            fx, fy = px + 0.5, py + 0.5
            a = ((y1 - y2) * (fx - x2) + (x2 - x1) * (fy - y2)) / den
            b = ((y2 - y0) * (fx - x2) + (x0 - x2) * (fy - y2)) / den
            c = 1 - a - b
            if a < -1e-6 or b < -1e-6 or c < -1e-6:
                continue
            z = a * z0 + b * z1 + c * z2
            if z >= zb[py][px]:
                continue
            u = a * UV[0][0] + b * UV[1][0] + c * UV[2][0]
            v = a * UV[0][1] + b * UV[1][1] + c * UV[2][1]
            tu = int(min(max(u, ru0), ru1 - 0.001))
            tv = int(min(max(v, rv0), rv1 - 0.001))
            try:
                r, g, bb, al = tex[tu, tv]
            except IndexError:
                continue
            if al < 128:
                continue
            gr, gg, gb, ga = glow[tu, tv]
            col = (min(255, int(r * shade + (gr if ga else 0))), min(255, int(g * shade + (gg if ga else 0))),
                   min(255, int(bb * shade + (gb if ga else 0))))
            zb[py][px] = z
            pix[px, py] = col


def sheet(entries, cols=6, cell=220, title=None):
    rows = (len(entries) + cols - 1) // cols
    top = 28 if title else 0
    img = Image.new("RGB", (cols * cell, rows * (cell + 18) + top), (14, 10, 22))
    d = ImageDraw.Draw(img)
    if title:
        d.text((8, 6), title, fill=(230, 220, 255))
    for i, (name, im) in enumerate(entries):
        x = (i % cols) * cell
        y = top + (i // cols) * (cell + 18)
        img.paste(im, (x, y))
        d.text((x + 6, y + cell + 2), name, fill=(200, 190, 230))
    return img
