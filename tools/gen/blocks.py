"""Текстуры и модели блока тёмного фонтана, слои брони."""
import math

from common import ASSETS, MOD, RES, hexc, mix, mul, new, rng, save, write_json, write_text
from modelkit import Box, Model, paint_model, pack
from mobs import P, C

FRAMES = 8


def stone_tex(seed, base="#1c1824", line="#4a3a6a", engr=True):
    r = rng(seed)
    img = new(16, 16)
    b = hexc(base)
    for y in range(16):
        for x in range(16):
            c = mul(b, 0.88 + r.random() * 0.22)
            if x in (0, 15) or y in (0, 15):
                c = mul(b, 0.7)
            img.putpixel((x, y), c)
    if engr:
        lc = hexc(line)
        for x in range(2, 14):
            img.putpixel((x, 3), lc)
            img.putpixel((x, 12), lc)
        for (x, y) in [(4, 6), (5, 7), (6, 8), (7, 7), (8, 6), (9, 7), (10, 8), (11, 7)]:
            img.putpixel((x, y), mul(lc, 1.2))
    return img


def rim_tex(seed):
    r = rng(seed)
    img = new(16, 16)
    b = hexc("#2a2436")
    for y in range(16):
        for x in range(16):
            c = mul(b, 0.9 + r.random() * 0.2)
            img.putpixel((x, y), c)
    inlay = hexc("#7a5ac0")
    for i in range(16):
        img.putpixel((i, 1), inlay)
        img.putpixel((i, 14), inlay)
        img.putpixel((1, i), inlay)
        img.putpixel((14, i), inlay)
    for i in range(16):
        for j in (0, 15):
            img.putpixel((i, j), mul(b, 0.6))
            img.putpixel((j, i), mul(b, 0.6))
    return img


def seal_tex(seed):
    img = stone_tex(seed, base="#221c2e", engr=False)
    c = hexc("#9a6ae0")
    d = hexc("#5a3a90")
    cx, cy = 7.5, 7.5
    for y in range(16):
        for x in range(16):
            dd = math.hypot(x - cx, y - cy)
            if 5.2 < dd < 6.3:
                img.putpixel((x, y), d)
            if 2.6 < dd < 3.4:
                img.putpixel((x, y), c)
    for (x, y) in [(7, 1), (8, 1), (7, 14), (8, 14), (1, 7), (1, 8), (14, 7), (14, 8), (7, 7), (8, 8), (7, 8), (8, 7)]:
        img.putpixel((x, y), c)
    return img


def liquid_tex():
    img = new(16, 16 * FRAMES)
    for f in range(FRAMES):
        t = f / FRAMES
        for y in range(16):
            for x in range(16):
                cx, cy = x - 7.5, y - 7.5
                ang = math.atan2(cy, cx)
                d = math.hypot(cx, cy)
                swirl = math.sin(ang * 3 + d * 0.9 - t * math.tau)
                k = 0.5 + 0.5 * swirl
                c = mix(hexc("#08040e"), hexc("#3a1a6a"), k * (1 - d / 14))
                if swirl > 0.92 and d < 7:
                    c = mix(c, hexc("#c8a0ff"), 0.6)
                img.putpixel((x, y + f * 16), c)
    return img


def jet_tex():
    img = new(16, 16 * FRAMES)
    r = rng(5)
    streaks = [(r.randrange(16), r.random() * 16, 2 + r.random() * 5, r.random()) for _ in range(14)]
    for f in range(FRAMES):
        t = f / FRAMES
        for y in range(16):
            for x in range(16):
                center = 1 - abs(x - 7.5) / 8
                a = 0
                col = hexc("#120820")
                for (sx, sy, ln, ph) in streaks:
                    yy = (sy - t * 16 * 1.0 - y) % 16
                    if abs(x - sx) <= 0.5 and yy < ln:
                        a = max(a, int(220 * (1 - yy / ln)))
                        if ph > 0.7:
                            col = hexc("#6a3ab8")
                base_a = int(140 * center ** 1.5)
                a = max(a, base_a)
                if a > 0:
                    c = mix(hexc("#0a0412"), col, 0.6 if a > base_a else 0.2)
                    img.putpixel((x, y + f * 16), (c[0], c[1], c[2], min(255, a)))
    return img


def face_all(tex, uv=(0, 0, 16, 16), cull=None):
    return {d: {"texture": tex, "uv": list(uv)} for d in ("north", "south", "east", "west", "up", "down")}


def build_fountain():
    save(stone_tex(1), f"{ASSETS}/textures/block/dark_fountain_stone.png")
    save(rim_tex(2), f"{ASSETS}/textures/block/dark_fountain_rim.png")
    save(seal_tex(3), f"{ASSETS}/textures/block/dark_fountain_seal.png")
    save(liquid_tex(), f"{ASSETS}/textures/block/dark_fountain_liquid.png")
    save(jet_tex(), f"{ASSETS}/textures/block/dark_fountain_jet.png")
    write_json(f"{ASSETS}/textures/block/dark_fountain_liquid.png.mcmeta", {"animation": {"frametime": 3, "interpolate": True}})
    write_json(f"{ASSETS}/textures/block/dark_fountain_jet.png.mcmeta", {"animation": {"frametime": 2}})

    t = {
        "particle": f"{MOD}:block/dark_fountain_stone",
        "stone": f"{MOD}:block/dark_fountain_stone",
        "rim": f"{MOD}:block/dark_fountain_rim",
        "seal": f"{MOD}:block/dark_fountain_seal",
        "liquid": f"{MOD}:block/dark_fountain_liquid",
        "jet": f"{MOD}:block/dark_fountain_jet",
    }

    def box(fr, to, side="#stone", up="#rim", down="#stone"):
        faces = {}
        for d in ("north", "south", "east", "west"):
            faces[d] = {"texture": side}
        faces["up"] = {"texture": up}
        faces["down"] = {"texture": down}
        return {"from": fr, "to": to, "faces": faces}

    plinth = box([0, 0, 0], [16, 2, 16])
    closed = {
        "parent": "minecraft:block/block",
        "textures": t,
        "elements": [
            plinth,
            box([1, 2, 1], [15, 7, 15], up="#seal"),
            box([6, 7, 6], [10, 9, 10]),
        ],
    }
    jet_plane = lambda angle: {
        "from": [0.8, 6, 8], "to": [15.2, 30, 8],
        "rotation": {"origin": [8, 8, 8], "axis": "y", "angle": angle, "rescale": False},
        "shade": False,
        "faces": {"north": {"texture": "#jet", "uv": [0, 0, 16, 16]}, "south": {"texture": "#jet", "uv": [0, 0, 16, 16]}},
    }
    core = {
        "from": [6.5, 5, 6.5], "to": [9.5, 24, 9.5], "shade": False,
        "faces": {d: {"texture": "#jet", "uv": [6, 0, 10, 16]} for d in ("north", "south", "east", "west")},
    }
    opened = {
        "parent": "minecraft:block/block",
        "textures": t,
        "elements": [
            plinth,
            box([1, 2, 1], [15, 7, 3]),
            box([1, 2, 13], [15, 7, 15]),
            box([1, 2, 3], [3, 7, 13]),
            box([13, 2, 3], [15, 7, 13]),
            {"from": [3, 2, 3], "to": [13, 3, 13], "faces": {"up": {"texture": "#liquid"}, "down": {"texture": "#stone"}}},
            {"from": [3, 5.5, 3], "to": [13, 5.5, 13], "shade": False,
             "faces": {"up": {"texture": "#liquid", "uv": [3, 3, 13, 13]}, "down": {"texture": "#liquid", "uv": [3, 3, 13, 13]}}},
            core,
            jet_plane(45),
            jet_plane(-45),
        ],
    }
    write_json(f"{ASSETS}/models/block/dark_fountain_closed.json", closed)
    write_json(f"{ASSETS}/models/block/dark_fountain_open.json", opened)
    write_json(f"{ASSETS}/blockstates/dark_fountain.json", {"variants": {
        "open=false": {"model": f"{MOD}:block/dark_fountain_closed"},
        "open=true": {"model": f"{MOD}:block/dark_fountain_open"},
    }})
    write_json(f"{ASSETS}/models/item/dark_fountain.json", {"parent": f"{MOD}:block/dark_fountain_closed"})


def armor_layers():
    """Слои брони (стандартная развёртка гуманоида 64x32)."""
    steel = "#3a344c"
    trim = C("#b07ae8")

    def plate(feats=()):
        return P(steel, "metal", list(feats))

    # слой 1: шлем, нагрудник, руки, ботинки
    helm = Box(-4, -8, -4, 8, 8, 8, plate([
        ("hstripe", {"faces": ["front"], "rows": [3], "col": C("#d8b8ff")}),
        ("hstripe", {"faces": ["front", "back", "left", "right"], "rows": [-1], "col": trim}),
        ("vstripe", {"faces": ["top"], "cols": [3, 4], "col": trim}),
        ("hole", {"face": "front", "rect": (1, 4, 6, 3)}),
    ]), uv=(0, 0))
    chest = Box(-4, 0, -2, 8, 12, 4, plate([
        ("hstripe", {"faces": ["front", "back"], "rows": [0, 7], "col": trim}),
        ("sigil", {"face": "front", "col": C("#e0b44a"), "y": 3, "pts": [(0, -1), (-1, 0), (0, 0), (1, 0), (0, 1)]}),
    ]), uv=(16, 16))
    arm = Box(-3, -2, -2, 4, 12, 4, plate([("hstripe", {"faces": ["front", "back", "left", "right"], "rows": [3], "col": trim})]), uv=(40, 16))
    boot = Box(-2, 0, -2, 4, 12, 4, plate([("hstripe", {"faces": ["front", "back", "left", "right"], "rows": [8], "col": trim})]), uv=(0, 16))
    from modelkit import Part
    m1 = Model("armor1", [Part("a", [helm, chest, arm, boot])], tex=(64, 32), glow=False)
    cv1 = paint_model(m1, seed=77)
    # ботинкам нужна только нижняя часть ноги: верх ноги делаем прозрачным
    for y in range(20, 26):
        for x in range(0, 16):
            cv1.clear(x, y)
    save(cv1.albedo, f"{RES}/assets/minecraft/textures/models/armor/dark_plate_layer_1.png")
    # слой 2: поножи (ноги + пояс)
    legs = Box(-2, 0, -2, 4, 12, 4, plate([("hstripe", {"faces": ["front", "back", "left", "right"], "rows": [0, 5], "col": trim})]), uv=(0, 16))
    waist = Box(-4, 0, -2, 8, 12, 4, plate([("hstripe", {"faces": ["front", "back", "left", "right"], "rows": [-2], "col": trim})]), uv=(16, 16))
    m2 = Model("armor2", [Part("a", [legs, waist])], tex=(64, 32), glow=False)
    cv2 = paint_model(m2, seed=78)
    for y in range(16, 26):
        for x in range(16, 40):
            cv2.clear(x, y)
    save(cv2.albedo, f"{RES}/assets/minecraft/textures/models/armor/dark_plate_layer_2.png")
    # запасной слой для мантии (на случай, если особый рендер мантии не сработает)
    cloth = lambda: P("#1e1436", "cloth", [("spots", {"col": C("#a890e0"), "glow": False, "n": 3})])
    m3 = Model("armor3", [Part("a", [Box(-4, -8, -4, 8, 8, 8, cloth(), uv=(0, 0)), Box(-4, 0, -2, 8, 12, 4, cloth(), uv=(16, 16)),
                                     Box(-3, -2, -2, 4, 12, 4, cloth(), uv=(40, 16))])], tex=(64, 32), glow=False)
    cv3 = paint_model(m3, seed=79)
    for y in range(8, 16):
        for x in range(9, 15):
            cv3.clear(x, y)
    save(cv3.albedo, f"{RES}/assets/minecraft/textures/models/armor/dark_mantle_layer_1.png")
    save(new(64, 32), f"{RES}/assets/minecraft/textures/models/armor/dark_mantle_layer_2.png")
