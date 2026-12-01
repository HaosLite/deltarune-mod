"""Block textures/models of the dark fountain, armor layer textures, mantle star overlay."""
import math
import random

from PIL import Image

from .core import MOD, Part, hexc, mix, mul, face_rects, Canvas, write_json, save_png, out_path

R = random.Random(4242)


# ------------------------------------------------------------------------ blocks

def _tex16(fn):
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = img.load()
    for y in range(16):
        for x in range(16):
            px[x, y] = fn(x, y)
    return img


def stone_tex():
    base = hexc("#2a2433")

    def f(x, y):
        c = mul(base, 0.85 + R.random() * 0.3)
        if y % 8 == 7 or (x + (4 if (y // 8) % 2 else 0)) % 8 == 7:
            c = mul(base, 0.6)
        if R.random() < 0.04:
            c = hexc("#5a3a8a")
        return (*c, 255)
    return _tex16(f)


def trim_tex():
    base = hexc("#3a3346")

    def f(x, y):
        c = mul(base, 0.92 + R.random() * 0.16)
        if x in (0, 15) or y in (0, 15):
            c = mul(base, 0.7)
        if y == 1:
            c = mul(base, 1.25)
        return (*c, 255)
    return _tex16(f)


def seal_tex():
    base = hexc("#1e1a28")
    sig = hexc("#7a5ac8")

    def f(x, y):
        c = mul(base, 0.9 + R.random() * 0.2)
        d = math.hypot(x - 7.5, y - 7.5)
        if 5.2 <= d <= 6.2:
            c = sig
        if abs(x - 7.5) + abs(y - 7.5) in (3.0, 4.0) and d < 5:
            c = mix(sig, (255, 255, 255), 0.35)
        if x in (0, 15) or y in (0, 15):
            c = mul(base, 0.6)
        return (*c, 255)
    return _tex16(f)


def liquid_frames(n=16):
    img = Image.new("RGBA", (16, 16 * n), (0, 0, 0, 0))
    px = img.load()
    stars = [(R.randrange(16), R.randrange(16), R.random() * math.tau) for _ in range(7)]
    for fi in range(n):
        t = fi / n * math.tau
        for y in range(16):
            for x in range(16):
                dx, dy = x - 7.5, y - 7.5
                ang = math.atan2(dy, dx)
                rr = math.hypot(dx, dy)
                swirl = 0.5 + 0.5 * math.sin(ang * 3 + rr * 0.9 - t * 2)
                c = mix(hexc("#07040f"), hexc("#3a1a7a"), swirl * 0.7)
                if rr < 2.2:
                    c = mix(c, hexc("#000000"), 0.6)
                px[x, fi * 16 + y] = (*c, 255)
        for (sx, sy, ph) in stars:
            b = 0.5 + 0.5 * math.sin(t * 2 + ph)
            px[sx, fi * 16 + sy] = (*mix(hexc("#3a1a7a"), hexc("#f0e6ff"), b), 255)
    return img


def jet_frames(n=16):
    img = Image.new("RGBA", (16, 16 * n), (0, 0, 0, 0))
    px = img.load()
    noise = [[R.random() for _ in range(16)] for _ in range(16)]
    for fi in range(n):
        off = fi  # flows upward one pixel per frame
        for y in range(16):
            for x in range(16):
                yy = (y + off) % 16
                v = noise[yy][x]
                edge = min(x, 15 - x)
                stripe = 0.5 + 0.5 * math.sin((x * 1.7) + (yy * 0.8))
                c = mix(hexc("#05030b"), hexc("#4a2a9a"), (v * 0.5 + stripe * 0.5) * 0.8)
                if v > 0.93:
                    c = hexc("#e6dcff")
                a = 255 if edge >= 4 else (215 if edge >= 2 else 150)
                px[x, fi * 16 + y] = (*c, a)
    return img


def write_blocks():
    save_png(stone_tex(), f"assets/{MOD}/textures/block/dark_fountain_stone.png")
    save_png(trim_tex(), f"assets/{MOD}/textures/block/dark_fountain_trim.png")
    save_png(seal_tex(), f"assets/{MOD}/textures/block/dark_fountain_seal.png")
    save_png(liquid_frames(), f"assets/{MOD}/textures/block/dark_fountain_liquid.png")
    save_png(jet_frames(), f"assets/{MOD}/textures/block/dark_fountain_jet.png")
    anim = {"animation": {"frametime": 2, "interpolate": True}}
    write_json(f"assets/{MOD}/textures/block/dark_fountain_liquid.png.mcmeta", anim)
    write_json(f"assets/{MOD}/textures/block/dark_fountain_jet.png.mcmeta", {"animation": {"frametime": 1}})

    def faces(tex, only=None, uv=None):
        out = {}
        for d in ("down", "up", "north", "south", "west", "east"):
            if only and d not in only:
                continue
            f = {"texture": tex}
            if uv and d in uv:
                f["uv"] = uv[d]
            out[d] = f
        return out

    base = [
        {"from": [1, 0, 1], "to": [15, 2, 15], "faces": faces("#stone")},
        {"from": [1, 2, 1], "to": [15, 6, 3], "faces": faces("#trim")},
        {"from": [1, 2, 13], "to": [15, 6, 15], "faces": faces("#trim")},
        {"from": [1, 2, 3], "to": [3, 6, 13], "faces": faces("#trim")},
        {"from": [13, 2, 3], "to": [15, 6, 13], "faces": faces("#trim")},
    ]
    tex = {"particle": f"{MOD}:block/dark_fountain_stone", "stone": f"{MOD}:block/dark_fountain_stone",
           "trim": f"{MOD}:block/dark_fountain_trim", "seal": f"{MOD}:block/dark_fountain_seal",
           "liquid": f"{MOD}:block/dark_fountain_liquid", "jet": f"{MOD}:block/dark_fountain_jet"}
    closed = base + [
        {"from": [3, 2, 3], "to": [13, 5, 13], "faces": faces("#seal", only=("up",))},
        {"from": [6, 5, 6], "to": [10, 12, 10], "faces": faces("#stone")},
        {"from": [5, 12, 5], "to": [11, 14, 11], "faces": faces("#trim")},
    ]
    side_uv = {d: [4, 0, 12, 16] for d in ("north", "south", "west", "east")}
    side_uv["up"] = [4, 4, 12, 12]
    opened = base + [
        {"from": [3, 2, 3], "to": [13, 5, 13], "faces": faces("#liquid", only=("up",))},
        {"from": [5.5, 5, 5.5], "to": [10.5, 30, 10.5], "faces": faces("#jet", only=("up", "north", "south", "west", "east"), uv=side_uv)},
        {"from": [4, 5, 4], "to": [12, 20, 12], "faces": faces("#jet", only=("north", "south", "west", "east"),
                                                               uv={d: [0, 0, 16, 16] for d in ("north", "south", "west", "east")})},
    ]
    write_json(f"assets/{MOD}/models/block/dark_fountain_closed.json", {"parent": "minecraft:block/block", "textures": tex, "elements": closed})
    write_json(f"assets/{MOD}/models/block/dark_fountain_open.json", {"parent": "minecraft:block/block", "textures": tex, "elements": opened})
    write_json(f"assets/{MOD}/blockstates/dark_fountain.json", {"variants": {
        "open=false": {"model": f"{MOD}:block/dark_fountain_closed"},
        "open=true": {"model": f"{MOD}:block/dark_fountain_open"}}})
    write_json(f"assets/{MOD}/models/item/dark_fountain.json", {"parent": f"{MOD}:block/dark_fountain_closed"})


# ------------------------------------------------------------------------ armor

def _armor_canvas():
    return Canvas(64, 32)


def _paint_box(cv, uv, size, fn, faces=("top", "bottom", "front", "back", "left", "right")):
    p = Part("x", box=(0, 0, 0, *size), uv=uv)
    rects = face_rects(p)
    for face in faces:
        x0, y0, fw, fh = rects[face]
        for fy in range(fh):
            for fx in range(fw):
                c = fn(face, fx, fy, fw, fh)
                if c is not None:
                    cv.put(x0 + fx, y0 + fy, c)


HEAD = ((0, 0), (8, 8, 8))
BODY = ((16, 16), (8, 12, 4))
ARM = ((40, 16), (4, 12, 4))
LEG = ((0, 16), (4, 12, 4))


def dark_armor():
    l1, l2 = _armor_canvas(), _armor_canvas()
    plate = hexc("#2e2448")
    dark = hexc("#18122a")
    trim = hexc("#9a7ae0")
    teal = hexc("#3ad6c6")

    def helm(face, x, y, w, h):
        c = mul(plate, 0.9 + R.random() * 0.2)
        if face == "front":
            if 3 <= y <= 4 and 1 <= x <= 6:
                return dark if y == 4 else mix(dark, teal, 0.6)
            if y == 7:
                return trim
        if face == "top" and x in (3, 4):
            return trim
        if face in ("left", "right", "back") and y == 7:
            return trim
        return c
    _paint_box(l1, *HEAD, helm)

    def chest(face, x, y, w, h):
        c = mul(plate, 0.85 + R.random() * 0.25)
        if face == "front":
            if (x, y) in ((3, 3), (4, 3), (3, 4), (4, 4)):
                return teal
            if y == 0 or x in (0, w - 1):
                return trim
            if y == 8:
                return hexc("#3a2a22")
        if face in ("back", "left", "right") and y == 8:
            return hexc("#3a2a22")
        return c
    _paint_box(l1, *BODY, chest)

    def arm(face, x, y, w, h):
        c = mul(plate, 0.85 + R.random() * 0.25)
        if y <= 3:
            c = mul(plate, 1.15)
        if y == 3:
            return trim
        if y >= 9:
            return dark
        return c
    _paint_box(l1, *ARM, arm)

    def boots(face, x, y, w, h):
        if y < 8 and face not in ("bottom",):
            return None
        if y == 8:
            return trim
        return mul(dark, 0.9 + R.random() * 0.2)
    _paint_box(l1, *LEG, boots)

    def legs(face, x, y, w, h):
        if y >= 10:
            return None
        c = mul(plate, 0.8 + R.random() * 0.2)
        if 4 <= y <= 5 and face == "front":
            return mul(plate, 1.3)
        return c
    _paint_box(l2, *LEG, legs)

    def waist(face, x, y, w, h):
        if face in ("top",) or y < 7:
            return None
        if y == 7:
            return trim
        return mul(plate, 0.8 + R.random() * 0.2)
    _paint_box(l2, *BODY, waist)
    save_png(l1.img, "assets/minecraft/textures/models/armor/df_dark_layer_1.png")
    save_png(l2.img, "assets/minecraft/textures/models/armor/df_dark_layer_2.png")


def cloth_armor():
    l1, l2 = _armor_canvas(), _armor_canvas()
    red = hexc("#d6262e")
    orange = hexc("#e0602a")
    white = hexc("#fff0d8")
    blue = hexc("#3a6ab0")

    def cap(face, x, y, w, h):
        if face == "top":
            return mul(red, 0.9 + R.random() * 0.15)
        if face == "bottom":
            return None
        if y <= 2:
            if face == "front" and y == 2:
                return mul(red, 0.7)
            if face == "front" and y == 1 and x in (3, 4):
                return (255, 255, 255)
            return mul(red, 0.9 + R.random() * 0.15)
        return None
    _paint_box(l1, *HEAD, cap)

    def sweater(face, x, y, w, h):
        c = mul(orange, 0.9 + R.random() * 0.15)
        if y in (4, 8):
            c = white
        if (x + y) % 2 == 0:
            c = mul(c, 0.94)
        return c
    _paint_box(l1, *BODY, sweater)

    def sleeve(face, x, y, w, h):
        c = mul(orange, 0.9 + R.random() * 0.15)
        if y in (4, 8):
            c = white
        if y >= 10:
            c = mul(orange, 0.75)
        return c
    _paint_box(l1, *ARM, sleeve)

    def sneakers(face, x, y, w, h):
        if face == "top" or y < 9:
            return None
        if y == 10 and face in ("left", "right", "front"):
            return red
        if y == 11 or face == "bottom":
            return hexc("#c8c8d0")
        return hexc("#f4f4f8")
    _paint_box(l1, *LEG, sneakers)

    def jeans(face, x, y, w, h):
        if y >= 11:
            return None
        c = mul(blue, 0.85 + R.random() * 0.25)
        if face in ("left", "right") and x == 1:
            c = hexc("#c8a040")
        return c
    _paint_box(l2, *LEG, jeans)

    def belt(face, x, y, w, h):
        if face == "top" or y < 8:
            return None
        if y == 8:
            return hexc("#3a2a1a")
        return mul(blue, 0.85 + R.random() * 0.2)
    _paint_box(l2, *BODY, belt)
    save_png(l1.img, "assets/minecraft/textures/models/armor/df_cloth_layer_1.png")
    save_png(l2.img, "assets/minecraft/textures/models/armor/df_cloth_layer_2.png")


def mantle_fallback():
    l1, l2 = _armor_canvas(), _armor_canvas()
    cloth = hexc("#120f24")

    def any_(face, x, y, w, h):
        return mul(cloth, 0.9 + R.random() * 0.2)
    _paint_box(l1, *BODY, any_)
    _paint_box(l1, *ARM, any_)
    save_png(l1.img, "assets/minecraft/textures/models/armor/df_mantle_layer_1.png")
    save_png(l2.img, "assets/minecraft/textures/models/armor/df_mantle_layer_2.png")


def mantle_stars():
    """Overlay scrolled over the mantle with the energy-swirl render layer (black = invisible)."""
    img = Image.new("RGBA", (64, 64), (0, 0, 0, 255))
    px = img.load()
    for _ in range(70):
        x, y = R.randrange(64), R.randrange(64)
        b = R.random()
        c = mix(hexc("#6a4ab0"), hexc("#ffffff"), b)
        px[x, y] = (*c, 255)
        if b > 0.75:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                px[(x + dx) % 64, (y + dy) % 64] = (*mul(c, 0.45), 255)
    for y in range(64):
        for x in range(64):
            w = 0.5 + 0.5 * math.sin(x * 0.2 + y * 0.13)
            if px[x, y][:3] == (0, 0, 0) and w > 0.92:
                px[x, y] = (*mul(hexc("#3a2a7a"), 0.6), 255)
    save_png(img, f"assets/{MOD}/textures/entity/mantle_stars.png")


def titan_aura():
    img = Image.new("RGBA", (64, 64), (0, 0, 0, 255))
    px = img.load()
    for y in range(64):
        for x in range(64):
            v = 0.5 + 0.5 * math.sin(x * 0.35 + math.sin(y * 0.2) * 2.0)
            if v > 0.82:
                px[x, y] = (*mix(hexc("#2a0a5a"), hexc("#8f5bff"), (v - 0.82) / 0.18), 255)
    save_png(img, f"assets/{MOD}/textures/entity/titan_aura.png")


def write_all():
    write_blocks()
    dark_armor()
    cloth_armor()
    mantle_fallback()
    mantle_stars()
    titan_aura()
