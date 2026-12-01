"""Модели мобов: описание частей, упаковка развёрток, отрисовка текстур, генерация Java и превью.

Координаты как в Minecraft (Java-модели): пиксели, Y вниз, «земля» на y = 24, перед модели смотрит в -Z.
Развёртка коробки (box UV) для размеров (w, h, d) в точке (u, v):
  верх (u+d, v) w×d, низ (u+d+w, v) w×d,
  правый бок (u, v+d) d×h, перед (u+d, v+d) w×h, левый бок (u+d+w, v+d) d×h, зад (u+2d+w, v+d) w×h.
"""
import math

from common import hexc, mix, mul, new, rng

# роли анимации (совпадают с константами в PartAnim.java)
ROLES = {
    None: 0, "HEAD": 1, "LEG": 2, "ARM": 3, "ARM_ATTACK": 4, "WING": 5, "TAIL": 6, "BOB": 7,
    "SPIN": 8, "SPIN_Z": 9, "JAW": 10, "SWAY": 11, "LEG_SIDE": 12, "ANTENNA": 13, "DRUM": 14,
    "WOBBLE": 15, "CAPE": 16,
}


class Box:
    def __init__(self, x, y, z, w, h, d, paint=None, dil=0.0, uv=None):
        self.x, self.y, self.z, self.w, self.h, self.d = x, y, z, w, h, d
        self.paint = paint or {}
        self.dil = dil
        self.uv = uv  # фиксированная развёртка (для стандартных частей гуманоида)

    def footprint(self):
        w, h, d = (int(math.ceil(v)) for v in (self.w, self.h, self.d))
        return 2 * (d + w), d + h

    def faces(self):
        """Прямоугольники граней на текстуре: имя -> (x0, y0, ширина, высота)."""
        u, v = self.uv
        w, h, d = (int(math.ceil(t)) for t in (self.w, self.h, self.d))
        return {
            "top": (u + d, v, w, d),
            "bottom": (u + d + w, v, w, d),
            "right": (u, v + d, d, h),
            "front": (u + d, v + d, w, h),
            "left": (u + d + w, v + d, d, h),
            "back": (u + 2 * d + w, v + d, w, h),
        }


class Part:
    def __init__(self, name, boxes=(), pivot=(0, 0, 0), rot=(0, 0, 0), children=(), role=None, phase=0.0, amp=1.0,
                 existing=False):
        self.name = name
        self.boxes = list(boxes)
        self.pivot = pivot
        self.rot = rot
        self.children = list(children)
        self.role = role
        self.phase = phase
        self.amp = amp
        self.existing = existing  # часть уже есть в базовой модели (гуманоид), добавляем только детей
        self.preview_boxes = []  # коробки, которые рисуются только в превью (зеркальные конечности)

    def walk(self, path=""):
        p = f"{path}/{self.name}" if path else self.name
        yield p, self
        for c in self.children:
            yield from c.walk(p)


class Model:
    def __init__(self, mid, parts, tex=(64, 64), base=None, reserved=(), glow=True, scale_hint=1.0):
        self.id = mid
        self.parts = parts
        self.tex = tex
        self.base = base  # "biped" для рыцаря
        self.reserved = list(reserved)
        self.glow = glow
        self.scale_hint = scale_hint
        self.preview_parts = []

    def all_boxes(self):
        for path, part in self.walk():
            for b in part.boxes:
                yield path, part, b

    def walk(self):
        for p in self.parts:
            yield from p.walk()


# ------------------------------------------------------------------ упаковка

def pack(model):
    tw, th = model.tex
    occupied = [[False] * tw for _ in range(th)]

    def mark(x0, y0, w, h):
        for y in range(y0, y0 + h):
            for x in range(x0, x0 + w):
                occupied[y][x] = True

    def free(x0, y0, w, h):
        if x0 + w > tw or y0 + h > th:
            return False
        for y in range(y0, y0 + h):
            row = occupied[y]
            for x in range(x0, x0 + w):
                if row[x]:
                    return False
        return True

    for (x0, y0, w, h) in model.reserved:
        mark(x0, y0, w, h)
    boxes = [b for _, _, b in model.all_boxes()]
    for b in boxes:
        if b.uv is not None:
            fw, fh = b.footprint()
            mark(b.uv[0], b.uv[1], fw, fh)
    todo = sorted([b for b in boxes if b.uv is None], key=lambda b: -b.footprint()[1] * 1000 - b.footprint()[0])
    for b in todo:
        fw, fh = b.footprint()
        placed = False
        for y in range(0, th - fh + 1):
            for x in range(0, tw - fw + 1):
                if free(x, y, fw, fh):
                    b.uv = (x, y)
                    mark(x, y, fw, fh)
                    placed = True
                    break
            if placed:
                break
        if not placed:
            raise RuntimeError(f"{model.id}: не хватило места на текстуре для коробки {fw}x{fh}")


# ------------------------------------------------------------------ отрисовка

FACE_SHADE = {"top": 1.14, "bottom": 0.66, "front": 1.0, "back": 0.82, "right": 0.9, "left": 0.9}


class Canvas:
    def __init__(self, w, h):
        self.albedo = new(w, h)
        self.glow = new(w, h)

    def put(self, x, y, c):
        if 0 <= x < self.albedo.width and 0 <= y < self.albedo.height:
            self.albedo.putpixel((x, y), c)
            self.glow.putpixel((x, y), (0, 0, 0, 0))

    def get(self, x, y):
        return self.albedo.getpixel((x, y))

    def glow_put(self, x, y, c, also_albedo=True):
        if 0 <= x < self.glow.width and 0 <= y < self.glow.height:
            self.glow.putpixel((x, y), c)
            if also_albedo:
                self.albedo.putpixel((x, y), c)

    def clear(self, x, y):
        if 0 <= x < self.albedo.width and 0 <= y < self.albedo.height:
            self.albedo.putpixel((x, y), (0, 0, 0, 0))
            self.glow.putpixel((x, y), (0, 0, 0, 0))


def material_pixel(mat, base, fx, fy, fw, fh, r, face):
    """Цвет пикселя грани по материалу. fx, fy — координаты внутри грани."""
    n = r.random()
    c = base
    if mat == "stone":
        c = mul(base, 0.86 + n * 0.26)
        if r.random() < 0.06:
            c = mul(base, 0.7)
    elif mat == "metal":
        g = 1.12 - 0.3 * (fy / max(1, fh - 1))
        c = mul(base, g * (0.95 + n * 0.08))
        if fh >= 6 and fy % 4 == 3:
            c = mul(c, 0.78)
    elif mat == "cloth":
        fold = 0.9 + 0.12 * math.sin(fx * 1.7 + fy * 0.15)
        c = mul(base, fold * (0.94 + n * 0.1))
    elif mat == "paper":
        c = mul(base, 0.96 + n * 0.06)
    elif mat == "wood":
        grain = 0.9 + 0.12 * math.sin(fx * 2.3 + math.sin(fy * 0.7) * 1.2)
        c = mul(base, grain * (0.95 + n * 0.08))
    elif mat == "fur":
        streak = 0.85 + 0.3 * ((fx * 7 + (fy // 2) * 3) % 5) / 5
        c = mul(base, streak * (0.9 + n * 0.15))
    elif mat == "chitin":
        gloss = 1.0 + 0.35 * max(0.0, 1 - abs(fx - fw * 0.35) / max(1.0, fw * 0.25))
        c = mul(base, gloss * (0.95 + n * 0.08))
        if fh >= 6 and fy % 5 == 4:
            c = mul(c, 0.75)
    elif mat == "slime":
        gloss = 1.0 + 0.4 * max(0.0, 1 - math.hypot(fx - fw * 0.3, fy - fh * 0.3) / max(1.0, min(fw, fh) * 0.45))
        c = mul(base, gloss * (0.96 + n * 0.06))
    elif mat == "crystal":
        facet = 1.0 + 0.3 * (((fx + fy) // 2) % 2)
        c = mul(base, facet * (0.9 + n * 0.15))
    elif mat == "leaf":
        c = mul(base, 0.8 + n * 0.4)
        if (fx + fy * 2) % 7 == 0:
            c = mul(base, 0.65)
    elif mat == "flesh":
        c = mul(base, 0.92 + n * 0.12)
    elif mat == "flat":
        c = base
    else:
        c = mul(base, 0.92 + n * 0.12)
    return c


def paint_box(cv, box, seed):
    spec = box.paint
    base = spec.get("col", hexc("#555566"))
    mat = spec.get("mat", "stone")
    face_cols = spec.get("faces", {})  # переопределение цвета/материала отдельных граней
    r = rng(seed)
    faces = box.faces()
    for fname, (x0, y0, fw, fh) in faces.items():
        if fw <= 0 or fh <= 0:
            continue
        fc = face_cols.get(fname, {})
        fbase = fc.get("col", base)
        fmat = fc.get("mat", mat)
        shade = FACE_SHADE[fname] if not spec.get("noshade") else 1.0
        for fy in range(fh):
            for fx in range(fw):
                c = material_pixel(fmat, fbase, fx, fy, fw, fh, r, fname)
                c = mul(c, shade)
                if spec.get("grad"):
                    g2 = spec["grad"]
                    t = fy / max(1, fh - 1) if fname not in ("top", "bottom") else 0.0
                    c = mix(c, mul(g2, shade), t * spec.get("grad_k", 1.0))
                if not spec.get("noborder") and (fx == 0 or fy == 0 or fx == fw - 1 or fy == fh - 1) and fw > 2 and fh > 2:
                    c = mul(c, 0.82)
                cv.put(x0 + fx, y0 + fy, c)
    for feat in spec.get("features", []):
        apply_feature(cv, box, faces, feat, rng(seed * 31 + hash(feat[0]) % 997))


def face_rect(faces, name):
    return faces[name]


def apply_feature(cv, box, faces, feat, r):
    kind = feat[0]
    p = feat[1] if len(feat) > 1 else {}
    face = p.get("face", "front")
    if face not in faces:
        return
    x0, y0, fw, fh = faces[face]
    if kind == "eyes":
        col = p.get("col", hexc("#ffe066"))
        style = p.get("style", "dot")
        ey = p.get("y", fh // 3)
        sp = p.get("sp", max(1, fw // 4))
        sz = p.get("size", 1)
        cx = fw / 2.0
        glow = p.get("glow", True)
        for side in (-1, 1):
            ex = int(math.floor(cx + side * sp - (0 if side > 0 else sz)))
            for dy in range(sz if style != "slit" else 1):
                for dx in range(sz if style != "tall" else 1):
                    xx, yy = x0 + ex + dx, y0 + ey + dy
                    if glow:
                        cv.glow_put(xx, yy, col)
                    else:
                        cv.put(xx, yy, col)
            if style == "slit":
                for dx in range(sz + 1):
                    xx = x0 + ex + dx - (1 if side < 0 else 0)
                    cv.glow_put(xx, y0 + ey, col) if glow else cv.put(xx, y0 + ey, col)
            if style == "tall":
                for dy in range(sz + 1):
                    cv.glow_put(x0 + ex, y0 + ey + dy, col) if glow else cv.put(x0 + ex, y0 + ey + dy, col)
            if style == "sleepy":
                lid = p.get("lid", hexc("#3a2a5a"))
                for dx in range(sz):
                    cv.put(x0 + ex + dx, y0 + ey - 1, lid)
            if style == "hollow":
                ring = p.get("ring", hexc("#05060a"))
                for (dx, dy) in [(-1, 0), (sz, 0), (0, -1), (0, sz)]:
                    for k in range(sz):
                        xx = x0 + ex + (dx if dx in (-1, sz) else k)
                        yy = y0 + ey + (dy if dy in (-1, sz) else k)
                        cv.put(xx, yy, ring)
    elif kind == "mouth":
        col = p.get("col", hexc("#120a12"))
        my = p.get("y", fh * 2 // 3)
        mw = p.get("w", max(2, fw // 2))
        jag = p.get("jag", False)
        mx = int(fw / 2 - mw / 2)
        for i in range(mw):
            yy = my + ((i % 2) if jag else 0)
            cv.put(x0 + mx + i, y0 + yy, col)
            if p.get("teeth") and i % 2 == 0:
                cv.put(x0 + mx + i, y0 + yy - 1, p["teeth"])
    elif kind == "sigil":
        col = p.get("col", hexc("#e8c050"))
        glow = p.get("glow", False)
        cx, cy = x0 + fw // 2, y0 + p.get("y", fh // 2)
        pts = p.get("pts", [(0, -2), (0, -1), (-1, 0), (1, 0), (0, 0), (0, 1), (-2, 0), (2, 0), (0, 2)])
        for (dx, dy) in pts:
            (cv.glow_put if glow else cv.put)(cx + dx, cy + dy, col)
    elif kind == "cracks":
        col = p.get("col", hexc("#b06aff"))
        n = p.get("n", 3)
        faces_ = p.get("faces", ["front", "back", "left", "right", "top"])
        for f in faces_:
            if f not in faces:
                continue
            fx0, fy0, ffw, ffh = faces[f]
            if ffw < 2 or ffh < 2:
                continue
            for _ in range(n):
                x = r.randrange(ffw)
                y = r.randrange(ffh)
                for _ in range(r.randint(2, max(3, (ffw + ffh) // 3))):
                    cv.glow_put(fx0 + x, fy0 + y, col)
                    if r.random() < 0.5:
                        x += r.choice((-1, 1))
                    else:
                        y += r.choice((-1, 1))
                    x = max(0, min(ffw - 1, x))
                    y = max(0, min(ffh - 1, y))
    elif kind == "spots":
        col = p.get("col", hexc("#3af0ff"))
        n = p.get("n", 4)
        glow = p.get("glow", True)
        faces_ = p.get("faces", ["front", "back", "left", "right", "top"])
        for f in faces_:
            if f not in faces:
                continue
            fx0, fy0, ffw, ffh = faces[f]
            if ffw < 1 or ffh < 1:
                continue
            for _ in range(n):
                x, y = r.randrange(ffw), r.randrange(ffh)
                (cv.glow_put if glow else cv.put)(fx0 + x, fy0 + y, col)
                if p.get("big") and x + 1 < ffw:
                    (cv.glow_put if glow else cv.put)(fx0 + x + 1, fy0 + y, mul(col, 0.8))
    elif kind == "hstripe":
        col = p.get("col", hexc("#e8c050"))
        for f in p.get("faces", ["front", "back", "left", "right"]):
            if f not in faces:
                continue
            fx0, fy0, ffw, ffh = faces[f]
            for y in p.get("rows", []):
                yy = y if y >= 0 else ffh + y
                if 0 <= yy < ffh:
                    for x in range(ffw):
                        if p.get("zig") and (x + yy) % 2:
                            continue
                        (cv.glow_put if p.get("glow") else cv.put)(fx0 + x, fy0 + yy, col)
    elif kind == "vstripe":
        col = p.get("col", hexc("#e8c050"))
        for f in p.get("faces", ["front"]):
            if f not in faces:
                continue
            fx0, fy0, ffw, ffh = faces[f]
            for x in p.get("cols", []):
                xx = x if x >= 0 else ffw + x
                if 0 <= xx < ffw:
                    for y in range(ffh):
                        (cv.glow_put if p.get("glow") else cv.put)(fx0 + xx, fy0 + y, col)
    elif kind == "lines":  # строки текста / жабры
        col = p.get("col", hexc("#a89878"))
        for f in p.get("faces", [face]):
            if f not in faces:
                continue
            fx0, fy0, ffw, ffh = faces[f]
            step = p.get("step", 2)
            for y in range(1, ffh - 1, step):
                ln = r.randint(max(1, ffw // 2), max(1, ffw - 2))
                for x in range(1, 1 + ln):
                    if x < ffw - 1:
                        cv.put(fx0 + x, fy0 + y, col)
    elif kind == "tatter":  # рваный низ ткани (прозрачные «зубцы»)
        for f in p.get("faces", ["front", "back", "left", "right"]):
            if f not in faces:
                continue
            fx0, fy0, ffw, ffh = faces[f]
            depth = p.get("depth", 3)
            for x in range(ffw):
                cut = r.randint(0, depth)
                for k in range(cut):
                    cv.clear(fx0 + x, fy0 + ffh - 1 - k)
    elif kind == "teeth":
        col = p.get("col", hexc("#efe6d6"))
        for f in p.get("faces", ["front"]):
            if f not in faces:
                continue
            fx0, fy0, ffw, ffh = faces[f]
            for x in range(ffw):
                hgt = 2 - (x % 3 != 1) if p.get("pointy", True) else 1
                for k in range(hgt):
                    yy = (fy0 + k) if p.get("top", True) else (fy0 + ffh - 1 - k)
                    cv.put(fx0 + x, yy, col)
                for k in range(hgt, ffh):
                    yy = (fy0 + k) if p.get("top", True) else (fy0 + ffh - 1 - k)
                    if p.get("cut_rest", True):
                        cv.clear(fx0 + x, yy)
    elif kind == "core":
        col = p.get("col", hexc("#ffd27a"))
        rad = p.get("r", 1.5)
        cx, cy = fw / 2 - 0.5, p.get("y", fh / 2 - 0.5)
        for y in range(fh):
            for x in range(fw):
                d = math.hypot(x - cx, y - cy)
                if d <= rad:
                    cv.glow_put(x0 + x, y0 + y, mix(col, (255, 255, 255, 255), max(0.0, 0.6 - d / rad)))
    elif kind == "glow_face":  # вся грань светится
        col = p.get("col", hexc("#ffb43a"))
        for f in p.get("faces", [face]):
            if f not in faces:
                continue
            fx0, fy0, ffw, ffh = faces[f]
            for y in range(ffh):
                for x in range(ffw):
                    c = mul(col, 0.85 + 0.3 * r.random())
                    cv.glow_put(fx0 + x, fy0 + y, c)
    elif kind == "shape_mask":  # оставить только фигуру на плоской грани (крылья, лепестки, шестерня)
        shape = p.get("shape", "wing")
        for f in p.get("faces", ["top", "bottom", "front", "back"]):
            if f not in faces:
                continue
            fx0, fy0, ffw, ffh = faces[f]
            for y in range(ffh):
                for x in range(ffw):
                    u = (x + 0.5) / ffw
                    v = (y + 0.5) / ffh
                    keep = shape_test(shape, u, v, f, p)
                    if not keep:
                        cv.clear(fx0 + x, fy0 + y)
    elif kind == "dots_glow":
        col = p.get("col", hexc("#ffffff"))
        for f in p.get("faces", [face]):
            if f not in faces:
                continue
            fx0, fy0, ffw, ffh = faces[f]
            for _ in range(p.get("n", 5)):
                cv.glow_put(fx0 + r.randrange(max(1, ffw)), fy0 + r.randrange(max(1, ffh)), col)
    elif kind == "rim":
        col = p.get("col", hexc("#e8c050"))
        for f in p.get("faces", ["front", "back", "left", "right"]):
            if f not in faces:
                continue
            fx0, fy0, ffw, ffh = faces[f]
            for x in range(ffw):
                cv.put(fx0 + x, fy0 + (0 if p.get("top", True) else ffh - 1), col)
    elif kind == "corners":
        col = p.get("col", hexc("#e8c050"))
        for f in p.get("faces", ["front", "back"]):
            if f not in faces:
                continue
            fx0, fy0, ffw, ffh = faces[f]
            for (cx, cy) in [(0, 0), (ffw - 1, 0), (0, ffh - 1), (ffw - 1, ffh - 1)]:
                cv.put(fx0 + cx, fy0 + cy, col)
                if ffw > 3:
                    cv.put(fx0 + (1 if cx == 0 else ffw - 2), fy0 + cy, col)
                if ffh > 3:
                    cv.put(fx0 + cx, fy0 + (1 if cy == 0 else ffh - 2), col)
    elif kind == "pixels":  # точечные пиксели относительно грани
        for (dx, dy, c, g) in p.get("px", []):
            xx = x0 + (dx if dx >= 0 else fw + dx)
            yy = y0 + (dy if dy >= 0 else fh + dy)
            (cv.glow_put if g else cv.put)(xx, yy, c)
    elif kind == "clear_face":
        for f in p.get("faces", [face]):
            if f not in faces:
                continue
            fx0, fy0, ffw, ffh = faces[f]
            for y in range(ffh):
                for x in range(ffw):
                    cv.clear(fx0 + x, fy0 + y)
    elif kind == "hole":  # вырез посередине грани (лицо в капюшоне)
        hx, hy, hw, hh = p["rect"]
        for y in range(hy, hy + hh):
            for x in range(hx, hx + hw):
                cv.clear(x0 + x, y0 + y)


def shape_test(shape, u, v, f, p):
    if shape == "wing":
        # широкое крыло мотылька: от корня (u=0) к концу (u=1)
        uu = u if not p.get("flip") else 1 - u
        top = 0.5 - 0.48 * math.sin(math.pi * min(1, uu * 1.05)) ** 0.6
        bot = 0.5 + 0.45 * math.sin(math.pi * min(1, uu * 1.1)) ** 0.8
        notch = abs(v - 0.55) < 0.05 and uu > 0.75
        return top <= v <= bot and not notch
    if shape == "petals":
        cu, cv_ = u - 0.5, v - 0.5
        ang = math.atan2(cv_, cu)
        rad = math.hypot(cu, cv_)
        return rad < 0.18 + 0.32 * abs(math.cos(ang * 3))
    if shape == "gear":
        cu, cv_ = u - 0.5, v - 0.5
        ang = math.atan2(cv_, cu)
        rad = math.hypot(cu, cv_)
        outer = 0.42 + (0.08 if math.cos(ang * 8) > 0.2 else 0.0)
        return 0.12 < rad < outer
    if shape == "flag":
        return v < 0.7 - 0.4 * u
    if shape == "ellipse":
        return ((u - 0.5) / 0.5) ** 2 + ((v - 0.5) / 0.5) ** 2 <= 1.0
    if shape == "ear":
        return v > 1 - (1 - abs(u - 0.5) * 2) * 1.0
    return True


def paint_model(model, seed=1):
    cv = Canvas(*model.tex)
    for i, (path, part, box) in enumerate(model.all_boxes()):
        paint_box(cv, box, seed * 1000 + i * 17 + len(path))
    return cv


# ------------------------------------------------------------------ Java

def jf(v):
    s = ("%.4f" % v).rstrip("0").rstrip(".")
    if s in ("-0", ""):
        s = "0"
    return s + "F"


def java_method(model, name, dilation_all=0.0):
    lines = [f"\tpublic static TexturedModelData {name}() {{"]
    if model.base == "biped":
        lines.append("\t\tModelData data = BipedEntityModel.getModelData(Dilation.NONE, 0.0F);")
    else:
        lines.append("\t\tModelData data = new ModelData();")
    lines.append("\t\tModelPartData root = data.getRoot();")
    counter = [0]

    def emit(part, parent_var):
        counter[0] += 1
        var = f"p{counter[0]}"
        if part.existing:
            lines.append(f"\t\tModelPartData {var} = {parent_var}.getChild(\"{part.name}\");")
        else:
            b = "ModelPartBuilder.create()"
            for box in part.boxes:
                dil = box.dil + dilation_all
                b += f".uv({box.uv[0]}, {box.uv[1]})"
                if dil:
                    b += f".cuboid({jf(box.x)}, {jf(box.y)}, {jf(box.z)}, {jf(box.w)}, {jf(box.h)}, {jf(box.d)}, new Dilation({jf(dil)}))"
                else:
                    b += f".cuboid({jf(box.x)}, {jf(box.y)}, {jf(box.z)}, {jf(box.w)}, {jf(box.h)}, {jf(box.d)})"
            px, py, pz = part.pivot
            rx, ry, rz = part.rot
            lines.append(f"\t\tModelPartData {var} = {parent_var}.addChild(\"{part.name}\", {b}, "
                         f"ModelTransform.of({jf(px)}, {jf(py)}, {jf(pz)}, {jf(rx)}, {jf(ry)}, {jf(rz)}));")
        for c in part.children:
            emit(c, var)

    for p in model.parts:
        emit(p, "root")
    lines.append(f"\t\treturn TexturedModelData.of(data, {model.tex[0]}, {model.tex[1]});")
    lines.append("\t}")
    return "\n".join(lines)


def java_anims(model, const):
    items = []
    for path, part in model.walk():
        if part.role:
            items.append(f"new PartAnim(\"{path}\", PartAnim.{part.role}, {jf(part.phase)}, {jf(part.amp)})")
    body = ",\n\t\t\t".join(items)
    return f"\tpublic static final PartAnim[] {const} = {{\n\t\t\t{body}\n\t}};" if items else \
        f"\tpublic static final PartAnim[] {const} = new PartAnim[0];"


# ------------------------------------------------------------------ превью

def rot_matrix(pitch, yaw, roll):
    # Quaternionf.rotationZYX(roll, yaw, pitch): применяется X, затем Y, затем Z
    cx, sx = math.cos(pitch), math.sin(pitch)
    cy, sy = math.cos(yaw), math.sin(yaw)
    cz, sz = math.cos(roll), math.sin(roll)
    rx = [[1, 0, 0], [0, cx, -sx], [0, sx, cx]]
    ry = [[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]
    rz = [[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]
    return matmul(rz, matmul(ry, rx))


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def apply(m, v):
    return [sum(m[i][k] * v[k] for k in range(3)) for i in range(3)]


def cuboid_quads(box):
    """Вершины и UV граней — повторяет ModelPart.Cuboid из Minecraft 1.20.1."""
    x, y, z = box.x - box.dil, box.y - box.dil, box.z - box.dil
    f, g, h = box.x + box.w + box.dil, box.y + box.h + box.dil, box.z + box.d + box.dil
    u, v = box.uv
    sx, sy, sz = box.w, box.h, box.d
    v1 = (x, y, z); v2 = (f, y, z); v3 = (f, g, z); v4 = (x, g, z)
    v5 = (x, y, h); v6 = (f, y, h); v7 = (f, g, h); v8 = (x, g, h)
    j = u; k = u + sz; l = u + sz + sx; m = u + sz + sx + sx; n = u + sz + sx + sz; o = u + sz + sx + sz + sx
    p = v; q = v + sz; r = v + sz + sy
    quads = [
        ([v6, v5, v1, v2], k, p, l, q),   # DOWN  (верх в мире)
        ([v3, v4, v8, v7], l, q, m, p),   # UP    (низ в мире)
        ([v1, v5, v8, v4], j, q, k, r),   # WEST
        ([v2, v1, v4, v3], k, q, l, r),   # NORTH (перед)
        ([v6, v2, v3, v7], l, q, n, r),   # EAST
        ([v5, v6, v7, v8], n, q, o, r),   # SOUTH (зад)
    ]
    res = []
    for verts, u1, vv1, u2, vv2 in quads:
        uvs = [(u2, vv1), (u1, vv1), (u1, vv2), (u2, vv2)]
        res.append((verts, uvs))
    return res


def render_preview(model, cv, size=256, yaw_deg=-35, pitch_deg=20, scale=None, pose=None, glow=True, bg=(30, 26, 38, 255)):
    """Простой софт-рендер модели для проверки развёртки и вида."""
    from PIL import Image
    tex = cv.albedo
    gtex = cv.glow
    tw, th = tex.size
    tris = []

    def walk(part, m_parent, t_parent):
        rot = list(part.rot)
        if pose and part.name in pose:
            rot = [a + b for a, b in zip(rot, pose[part.name])]
        m_local = rot_matrix(*rot)
        piv = apply(m_parent, part.pivot)
        t = [t_parent[i] + piv[i] for i in range(3)]
        m = matmul(m_parent, m_local)
        for box in part.boxes + part.preview_boxes:
            for verts, uvs in cuboid_quads(box):
                pts = []
                for vtx in verts:
                    w = apply(m, vtx)
                    pts.append([w[0] + t[0], w[1] + t[1], w[2] + t[2]])
                tris.append((pts, uvs))
        for c in part.children:
            walk(c, m, t)

    ident = [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
    for p in model.parts + model.preview_parts:
        walk(p, ident, [0, 0, 0])
    # модельные координаты -> мир: Y вверх, перед модели (−Z) смотрит на камеру
    cyaw, syaw = math.cos(math.radians(yaw_deg)), math.sin(math.radians(yaw_deg))
    cp, sp = math.cos(math.radians(pitch_deg)), math.sin(math.radians(pitch_deg))

    def to_view(pt):
        x, y, z = pt[0], -pt[1], pt[2]
        # поворот вокруг Y
        x2 = x * cyaw - z * syaw
        z2 = x * syaw + z * cyaw
        # наклон камеры
        y3 = y * cp + z2 * sp
        z3 = -y * sp + z2 * cp
        return x2, y3, z3

    view_tris = []
    allpts = []
    for pts, uvs in tris:
        vp = [to_view(p) for p in pts]
        allpts.extend(vp)
        view_tris.append((vp, uvs))
    if not allpts:
        return new(size, size, bg)
    minx = min(p[0] for p in allpts); maxx = max(p[0] for p in allpts)
    miny = min(p[1] for p in allpts); maxy = max(p[1] for p in allpts)
    span = max(maxx - minx, maxy - miny, 1e-3)
    sc = scale or (size * 0.86 / span)
    ox = size / 2 - (minx + maxx) / 2 * sc
    oy = size / 2 + (miny + maxy) / 2 * sc
    img = Image.new("RGBA", (size, size), bg)
    zbuf = [[-1e9] * size for _ in range(size)]
    pix = img.load()
    texp = tex.load()
    gtexp = gtex.load()
    for vp, uvs in view_tris:
        # нормаль для затенения
        a, b, c = vp[0], vp[1], vp[2]
        ux, uy, uz = b[0] - a[0], b[1] - a[1], b[2] - a[2]
        vx, vy, vz = c[0] - a[0], c[1] - a[1], c[2] - a[2]
        nx, ny, nz = uy * vz - uz * vy, uz * vx - ux * vz, ux * vy - uy * vx
        nl = math.sqrt(nx * nx + ny * ny + nz * nz) or 1
        light = 0.55 + 0.45 * abs((nx * -0.3 + ny * 0.8 + nz * -0.5) / nl)
        sp2 = [(p[0] * sc + ox, -p[1] * sc + oy, p[2]) for p in vp]
        for tri in ((0, 1, 2), (0, 2, 3)):
            P = [sp2[i] for i in tri]
            UV = [uvs[i] for i in tri]
            x0 = max(0, int(min(p[0] for p in P))); x1 = min(size - 1, int(max(p[0] for p in P)) + 1)
            y0 = max(0, int(min(p[1] for p in P))); y1 = min(size - 1, int(max(p[1] for p in P)) + 1)
            (ax, ay, az), (bx, by, bz), (cx2, cy2, cz2) = P
            den = (by - cy2) * (ax - cx2) + (cx2 - bx) * (ay - cy2)
            if abs(den) < 1e-9:
                continue
            for py in range(y0, y1 + 1):
                for px in range(x0, x1 + 1):
                    fx, fy = px + 0.5, py + 0.5
                    w1 = ((by - cy2) * (fx - cx2) + (cx2 - bx) * (fy - cy2)) / den
                    w2 = ((cy2 - ay) * (fx - cx2) + (ax - cx2) * (fy - cy2)) / den
                    w3 = 1 - w1 - w2
                    if w1 < -1e-6 or w2 < -1e-6 or w3 < -1e-6:
                        continue
                    z = w1 * az + w2 * bz + w3 * cz2
                    zz = -z
                    if zz <= zbuf[py][px]:
                        continue
                    tu = w1 * UV[0][0] + w2 * UV[1][0] + w3 * UV[2][0]
                    tv = w1 * UV[0][1] + w2 * UV[1][1] + w3 * UV[2][1]
                    ix = min(tw - 1, max(0, int(tu)))
                    iy = min(th - 1, max(0, int(tv)))
                    col = texp[ix, iy]
                    if col[3] < 26:
                        continue
                    gcol = gtexp[ix, iy]
                    zbuf[py][px] = zz
                    if glow and gcol[3] > 0:
                        pix[px, py] = (gcol[0], gcol[1], gcol[2], 255)
                    else:
                        pix[px, py] = (int(col[0] * light), int(col[1] * light), int(col[2] * light), 255)
    return img
