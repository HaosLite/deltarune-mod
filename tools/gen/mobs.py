"""Описания моделей всех существ, мантии и тёмного облика."""
import math

from common import hexc
from modelkit import Box, Model, Part

PI = math.pi


def P(col, mat="stone", feats=(), **kw):
    d = {"col": hexc(col), "mat": mat, "features": list(feats)}
    for k, v in kw.items():
        if k == "faces":
            d["faces"] = {f: {kk: (hexc(vv) if kk == "col" else vv) for kk, vv in spec.items()} for f, spec in v.items()}
        elif k == "grad":
            d["grad"] = hexc(v)
        else:
            d[k] = v
    return d


def C(h):
    return hexc(h)


GOLD = "#e0b44a"

# ======================================================================== КНИЖНИК

def bookling():
    gold = C(GOLD)
    body = Part("body", [Box(-4, -10, -2, 8, 10, 4, P("#5a1a3a", "cloth", [
        ("corners", {"faces": ["front", "back"], "col": gold}),
        ("lines", {"faces": ["left", "top"], "col": C("#a8977a"), "step": 1}),
        ("hstripe", {"faces": ["right"], "rows": [1, 2, -3, -2], "col": gold}),
        ("sigil", {"face": "back", "col": gold, "y": 5}),
        ("eyes", {"face": "front", "y": 3, "sp": 1, "size": 1, "style": "slit", "col": C("#ffd86a")}),
        ("mouth", {"face": "front", "y": 7, "w": 6, "jag": True, "col": C("#14060c"), "teeth": C("#efe2c4")}),
    ], faces={"top": {"col": "#efe2c4", "mat": "paper"}, "left": {"col": "#efe2c4", "mat": "paper"}}))],
        pivot=(0, 20, 0), role="WOBBLE", amp=0.7, children=[
            Part("ribbon", [Box(-0.5, 0, 0, 1, 4, 0, P("#c8343e", "cloth", noborder=True))], pivot=(1.5, 0, 1.9),
                 role="TAIL", amp=0.8),
        ])
    leg = lambda side, ph: Part(f"leg_{side}", [Box(-1, 0, -1, 2, 4, 2, P("#241a36", "flesh"))],
                                pivot=(-2 if side == "r" else 2, 20, 0), role="LEG", phase=ph)
    return Model("bookling", [body, leg("r", 0), leg("l", PI)], tex=(64, 32))


# ======================================================================== ЧЕРНИЛЬНЫЙ ДУХ

def ink_wisp():
    tip = Part("tip", [Box(-0.5, 0, -0.5, 1, 2, 1, P("#0c0a16", "slime"))], pivot=(0, 3, 0), role="TAIL", phase=3.0)
    t3 = Part("tail3", [Box(-1, 0, -1, 2, 3, 2, P("#100e1e", "slime"))], pivot=(0, 4, 0), role="TAIL", phase=2.0,
              children=[tip])
    t2 = Part("tail2", [Box(-1.5, 0, -1.5, 3, 4, 3, P("#14122a", "slime", [
        ("dots_glow", {"faces": ["front", "left", "right"], "col": C("#4ac8e8"), "n": 1})]))],
              pivot=(0, 4, 0), role="TAIL", phase=1.0, children=[t3])
    t1 = Part("tail1", [Box(-2, 0, -2, 4, 4, 4, P("#18152e", "slime"))], pivot=(0, 3, 0), role="TAIL", children=[t2])
    head = Part("head", [Box(-3, -3, -3, 6, 6, 6, P("#1d1934", "slime", [
        ("eyes", {"face": "front", "y": 2, "sp": 1, "size": 1, "col": C("#7ef0ff")}),
        ("pixels", {"face": "front", "px": [(2, 4, C("#0a0812"), False), (3, 4, C("#0a0812"), False)]}),
        ("dots_glow", {"faces": ["top"], "col": C("#9a8ae8"), "n": 2}),
        ("pixels", {"face": "front", "px": [(0, 0, C("#4a4078"), False), (1, 0, C("#3a3266"), False), (0, 1, C("#3a3266"), False)]}),
    ]))], role="HEAD", children=[t1])
    floater = Part("float", [], pivot=(0, 12, 0), role="BOB", amp=1.3, children=[head])
    return Model("ink_wisp", [floater], tex=(64, 32))


# ======================================================================== УГОЛЬНЫЙ ПОДМАСТЕРЬЕ

def cinder_smith():
    ember = C("#ff7a1a")
    char = lambda: P("#2b2421", "stone", [("cracks", {"col": ember, "n": 1})])
    hammer = Part("hammer", [
        Box(-0.5, -0.5, -6, 1, 1, 6, P("#6a4626", "wood")),
        Box(-2, -2, -9, 4, 4, 3, P("#4a4a54", "metal", [("glow_face", {"faces": ["front"], "col": C("#ff9a3a")})])),
    ], pivot=(-1.5, 9.5, 0))
    arm_r = Part("arm_r", [Box(-3, -1, -2, 3, 11, 4, char())], pivot=(-5, -9, 0), role="ARM_ATTACK", children=[hammer])
    arm_l = Part("arm_l", [Box(0, -1, -2, 3, 11, 4, char())], pivot=(5, -9, 0), role="ARM", phase=PI)
    head = Part("head", [Box(-3, -5, -3, 6, 5, 6, P("#1e1a18", "cloth", [
        ("eyes", {"face": "front", "y": 2, "sp": 1, "size": 1, "style": "slit", "col": C("#ffb03a")}),
        ("pixels", {"face": "front", "px": [(0, 0, C("#0e0c0a"), False), (5, 0, C("#0e0c0a"), False)]}),
    ]))], pivot=(0, -10, 0), role="HEAD")
    body = Part("body", [Box(-5, -10, -3, 10, 10, 6, P("#2b2421", "stone", [
        ("cracks", {"col": ember, "n": 2, "faces": ["back", "left", "right", "top"]}),
        ("hstripe", {"faces": ["front"], "rows": [0], "col": C("#3a2414")}),
        ("pixels", {"face": "front", "px": [(3, 5, C("#7a5232"), False), (6, 5, C("#7a5232"), False)]}),
    ], faces={"front": {"col": "#5a3a24", "mat": "wood"}}))], pivot=(0, 14, 0), children=[head, arm_r, arm_l])
    leg = lambda side, ph: Part(f"leg_{side}", [Box(-1.5, 0, -1.5, 3, 10, 3, char())],
                                pivot=(-2.5 if side == "r" else 2.5, 14, 0), role="LEG", phase=ph)
    return Model("cinder_smith", [body, leg("r", 0), leg("l", PI)], tex=(64, 64))


# ======================================================================== ИСКРЯК

def ember_sprite():
    hot = C("#ff8a1e")
    core = Part("core", [Box(-2.5, -2.5, -2.5, 5, 5, 5, P("#ffb43a", "slime", [
        ("glow_face", {"faces": ["front", "back", "left", "right", "top", "bottom"], "col": C("#ffb43a")}),
        ("eyes", {"face": "front", "y": 1, "sp": 1, "size": 1, "glow": False, "col": C("#3a0a00")}),
        ("pixels", {"face": "front", "px": [(2, 3, C("#3a0a00"), False)]}),
    ]))], role="HEAD")
    ring = Part("ring", [
        Box(4, -3, -0.5, 1, 6, 1, P("#ff6a1a", "slime", [("glow_face", {"faces": ["front", "back", "left", "right", "top", "bottom"], "col": C("#ff6a1a")})])),
        Box(-5, -3, -0.5, 1, 6, 1, P("#ff6a1a", "slime", [("glow_face", {"faces": ["front", "back", "left", "right", "top", "bottom"], "col": C("#ff6a1a")})])),
        Box(-0.5, -3, 4, 1, 6, 1, P("#ff6a1a", "slime", [("glow_face", {"faces": ["front", "back", "left", "right", "top", "bottom"], "col": C("#ff6a1a")})])),
        Box(-0.5, -3, -5, 1, 6, 1, P("#ff6a1a", "slime", [("glow_face", {"faces": ["front", "back", "left", "right", "top", "bottom"], "col": C("#ff6a1a")})])),
    ], role="SPIN")
    f3 = Part("flame3", [Box(-0.5, 0, -0.5, 1, 2, 1, P("#ffe08a", "slime", [("glow_face", {"faces": ["front", "back", "left", "right"], "col": C("#ffe08a")})]))],
              pivot=(0, 3, 0), role="TAIL", phase=2.0)
    f2 = Part("flame2", [Box(-1, 0, -1, 2, 3, 2, P("#ffc04a", "slime", [("glow_face", {"faces": ["front", "back", "left", "right"], "col": C("#ffc04a")})]))],
              pivot=(0, 3, 0), role="TAIL", phase=1.0, children=[f3])
    f1 = Part("flame", [Box(-1.5, 0, -1.5, 3, 3, 3, P("#ff7a1a", "slime", [("glow_face", {"faces": ["front", "back", "left", "right"], "col": hot})]))],
              pivot=(0, 2.5, 0), role="TAIL", children=[f2])
    floater = Part("float", [], pivot=(0, 12, 0), role="BOB", amp=1.5, children=[core, ring, f1])
    return Model("ember_sprite", [floater], tex=(64, 32))


# ======================================================================== ТЕРНОВНИК

def thornling():
    green = "#2c4a2a"
    head = Part("head", [Box(-4, -6, -4, 8, 6, 8, P("#3a2448", "flesh", [
        ("eyes", {"face": "front", "y": 2, "sp": 1, "size": 1, "style": "slit", "col": C("#ff6ab0")}),
        ("mouth", {"face": "front", "y": 4, "w": 4, "jag": True, "col": C("#14081a")}),
        ("spots", {"col": C("#5a3a6a"), "glow": False, "n": 3}),
    ]))], pivot=(0, -12, 0), role="HEAD", children=[
        Part("crown", [Box(-6, 0, -6, 12, 0, 12, P("#7a2a6a", "leaf", [
            ("shape_mask", {"shape": "petals", "faces": ["top", "bottom"]}),
            ("dots_glow", {"faces": ["top"], "col": C("#ff8ad0"), "n": 3}),
        ], noborder=True))], pivot=(0, -6, 0), role="SWAY", amp=0.6),
    ])
    arm = lambda side, ph: Part(f"arm_{side}", [Box(-0.5, 0, -0.5, 1, 9, 1, P(green, "leaf", [
        ("spots", {"col": C("#8ab85a"), "glow": False, "n": 1})]))],
        pivot=(-2.5 if side == "r" else 2.5, -11, 0), rot=(0, 0, 0.35 if side == "r" else -0.35), role="ARM", phase=ph)
    body = Part("body", [Box(-2, -12, -2, 4, 12, 4, P(green, "wood", [
        ("spots", {"col": C("#8ab85a"), "glow": False, "n": 3}),
        ("pixels", {"face": "left", "px": [(0, 3, C("#b8e07a"), False), (3, 7, C("#b8e07a"), False)]}),
    ]))], pivot=(0, 18, 0), role="SWAY", amp=0.5, children=[head, arm("r", 0), arm("l", PI)])
    leg = lambda side, ph: Part(f"leg_{side}", [Box(-1, 0, -1, 2, 6, 2, P("#3a2a1a", "wood"))],
                                pivot=(-1.2 if side == "r" else 1.2, 18, 0), role="LEG", phase=ph)
    return Model("thornling", [body, leg("r", 0), leg("l", PI)], tex=(64, 64))


# ======================================================================== СПОРОВИК

def sporecap():
    cap_paint = lambda: P("#6a1a4a", "flesh", [("spots", {"col": C("#c8ff7a"), "n": 3, "big": True})],
                          faces={"bottom": {"col": "#d8c8a8", "mat": "paper"}})
    cap = Part("cap", [Box(-6, -4, -6, 12, 4, 12, cap_paint())], pivot=(0, -8, 0), role="HEAD", amp=0.4, children=[
        Part("cap_top", [Box(-4, -2, -4, 8, 2, 8, P("#6a1a4a", "flesh", [("spots", {"col": C("#c8ff7a"), "n": 2, "faces": ["top", "front", "back"]})]))],
             pivot=(0, -4, 0)),
    ])
    stalk = Part("stalk", [Box(-3, -8, -3, 6, 8, 6, P("#d8ccb8", "flesh", [
        ("eyes", {"face": "front", "y": 2, "sp": 1, "size": 1, "col": C("#a8ff6a")}),
        ("pixels", {"face": "front", "px": [(1, 1, C("#5a4a3a"), False), (4, 1, C("#5a4a3a"), False)]}),
        ("mouth", {"face": "front", "y": 5, "w": 2, "col": C("#4a3a2a")}),
    ]))], pivot=(0, 20, 0), role="WOBBLE", amp=0.6, children=[cap])
    leg = lambda side, ph: Part(f"leg_{side}", [Box(-1, 0, -1, 2, 4, 2, P("#c8bca8", "flesh"))],
                                pivot=(-1.5 if side == "r" else 1.5, 20, 0), role="LEG", phase=ph)
    return Model("sporecap", [stalk, leg("r", 0), leg("l", PI)], tex=(64, 64))


# ======================================================================== ШЕСТЕРЁНЩИК

def cogwalker():
    iron = lambda: P("#4a4a56", "metal")
    copper = "#9a6a3a"
    head = Part("head", [Box(-3, -4, -3, 6, 4, 6, P("#3a3a46", "metal", [
        ("hstripe", {"faces": ["front"], "rows": [1], "col": C("#5af0ff"), "glow": True}),
        ("corners", {"faces": ["front", "back"], "col": C("#c8a060")}),
    ]))], pivot=(0, -8, 0), role="HEAD")
    gear = Part("gear", [Box(-4, -4, 0, 8, 8, 0, P(copper, "metal", [("shape_mask", {"shape": "gear", "faces": ["front", "back"]})], noborder=True))],
                pivot=(0, -4, 4.05), role="SPIN_Z")
    arm_r = Part("arm_r", [Box(-3, -1, -1.5, 3, 9, 3, iron())], pivot=(-5, -7, 0), role="ARM_ATTACK")
    arm_l = Part("arm_l", [Box(0, -1, -1.5, 3, 9, 3, iron())], pivot=(5, -7, 0), role="ARM", phase=PI)
    body = Part("body", [Box(-5, -8, -4, 10, 8, 8, P(copper, "metal", [
        ("spots", {"col": C("#3a8a7a"), "glow": False, "n": 4, "big": True}),
        ("corners", {"faces": ["front", "back", "left", "right"], "col": C("#d8b070")}),
        ("core", {"face": "front", "r": 1.3, "col": C("#5af0ff"), "y": 3.5}),
    ]))], pivot=(0, 14, 0), children=[head, gear, arm_r, arm_l])
    leg = lambda side, ph: Part(f"leg_{side}", [Box(-1.5, 0, -1.5, 3, 10, 3, iron())],
                                pivot=(-2.5 if side == "r" else 2.5, 14, 0), role="LEG", phase=ph)
    return Model("cogwalker", [body, leg("r", 0), leg("l", PI)], tex=(64, 64))


# ======================================================================== жучиные ноги

def insect_legs(prefix, length, roll, color, zs, y=0.0, x=4.0):
    parts = []
    for i, z in enumerate(zs):
        for s in (1, -1):
            box = Box(0 if s > 0 else -length, -0.5, -0.5, length, 1, 1, P(color, "chitin"))
            parts.append(Part(f"{prefix}{'l' if s > 0 else 'r'}{i}", [box], pivot=(x * s, y, z),
                              rot=(0, 0, roll * s), role="LEG_SIDE", phase=(i * 2 + (1 if s > 0 else 0)) * PI / 2))
    return parts


# ======================================================================== ИСКРОЖУК

def sparkbug():
    elec = C("#7af0ff")
    head = Part("head", [Box(-2.5, -2, -4, 5, 4, 4, P("#101418", "chitin", [
        ("eyes", {"face": "front", "y": 1, "sp": 1, "size": 1, "col": elec})]))],
                pivot=(0, -1, -6), role="HEAD", children=[
            Part("ant_r", [Box(-0.5, -5, -0.5, 1, 5, 1, P("#101418", "chitin", [("glow_face", {"faces": ["top"], "col": elec})]))],
                 pivot=(-1.5, -2, -3), rot=(-0.5, 0, -0.3), role="ANTENNA"),
            Part("ant_l", [Box(-0.5, -5, -0.5, 1, 5, 1, P("#101418", "chitin", [("glow_face", {"faces": ["top"], "col": elec})]))],
                 pivot=(1.5, -2, -3), rot=(-0.5, 0, 0.3), role="ANTENNA", phase=PI),
        ])
    body = Part("body", [Box(-4, -3, -6, 8, 4, 12, P("#1a3a44", "chitin", [
        ("vstripe", {"faces": ["top"], "cols": [1, -2], "col": elec, "glow": True}),
        ("hstripe", {"faces": ["left", "right"], "rows": [1], "col": elec, "glow": True}),
        ("spots", {"col": C("#c8ffff"), "n": 2, "faces": ["top"]}),
    ]))], pivot=(0, 20, 0), children=[head] + insect_legs("leg_", 5, 0.62, "#0e1216", (-4, 0, 4), y=0.5))
    return Model("sparkbug", [body], tex=(64, 32))


# ======================================================================== БАРАБАНЩИК

def drumling():
    gold = C(GOLD)
    stick = lambda side, ph: Part(f"stick_{side}", [
        Box(-0.5, -0.5, -7, 1, 1, 7, P("#8a6236", "wood")),
        Box(-1, -1, -8.5, 2, 2, 2, P("#f0ece0", "paper")),
    ], pivot=(-3.5 if side == "r" else 3.5, -8, -1), role="DRUM", phase=ph)
    drum = Part("drum", [Box(-4, -7, -4, 8, 7, 8, P("#a82a3a", "wood", [
        ("hstripe", {"faces": ["front", "back", "left", "right"], "rows": [4, 5], "col": gold, "zig": True}),
        ("eyes", {"face": "front", "y": 1, "sp": 1, "size": 1, "col": C("#fff2a0")}),
        ("mouth", {"face": "front", "y": 3, "w": 2, "col": C("#2a0a10")}),
    ], faces={"top": {"col": "#efe6d8", "mat": "paper"}}))], pivot=(0, 17, 0), role="WOBBLE", amp=0.5, children=[
        Part("rim", [Box(-4.5, -1, -4.5, 9, 1, 9, P(GOLD, "metal", faces={"top": {"col": "#efe6d8", "mat": "paper"}}))], pivot=(0, -7, 0)),
        stick("r", 0), stick("l", PI),
    ])
    leg = lambda side, ph: Part(f"leg_{side}", [Box(-1, 0, -1, 2, 7, 2, P("#2a1a24", "cloth"))],
                                pivot=(-2 if side == "r" else 2, 17, 0), role="LEG", phase=ph)
    return Model("drumling", [drum, leg("r", 0), leg("l", PI)], tex=(64, 64))


# ======================================================================== НОТНЫЙ ДУХ

def note_wraith():
    head = Part("head", [Box(-3, -2, -2, 6, 4, 4, P("#ff5ad0", "slime", [
        ("glow_face", {"faces": ["front", "back", "left", "right", "top", "bottom"], "col": C("#ff5ad0")}),
        ("eyes", {"face": "front", "y": 1, "sp": 1, "size": 1, "glow": False, "col": C("#2a0a2a")}),
    ]))], role="HEAD", children=[
        Part("stem", [Box(2, -11, -0.5, 1, 10, 1, P("#3a1040", "metal"))], children=[
            Part("flag", [Box(0, 0, 0, 4, 5, 0, P("#3a1040", "cloth", [("shape_mask", {"shape": "flag", "faces": ["front", "back"]})], noborder=True))],
                 pivot=(3, -11, 0), role="SWAY", amp=1.5),
        ]),
    ])
    t2 = Part("tail2", [Box(-1.5, 0, -1, 3, 5, 2, P("#200a30", "cloth", [("tatter", {"depth": 2})]))], pivot=(0, 7, 0), role="TAIL", phase=1.2)
    tail = Part("tail", [Box(-2.5, 0, -1.5, 5, 7, 3, P("#2a1040", "cloth", [("tatter", {"depth": 1})]))], pivot=(0, 2, 0), role="TAIL", children=[t2])
    floater = Part("float", [], pivot=(0, 9, 0), role="BOB", amp=1.5, children=[head, tail])
    return Model("note_wraith", [floater], tex=(64, 32))


# ======================================================================== ДРЕМОТНИК

def dreamer():
    wing = lambda side: Part(f"wing_{side}", [Box(0 if side == "l" else -10, 0, -5, 10, 0, 10, P("#6a62c8", "cloth", [
        ("vstripe", {"faces": ["top", "bottom"], "cols": [2, 5, 8] if side == "l" else [1, 4, 7], "col": C("#3a3480")}),
        ("pixels", {"face": "top", "px": [(6 if side == "l" else 3, 4, C("#f0e0a0"), True), (6 if side == "l" else 3, 5, C("#1a1440"), False)]}),
        ("dots_glow", {"faces": ["top", "bottom"], "col": C("#e8f0ff"), "n": 5}),
        ("shape_mask", {"shape": "wing", "faces": ["top", "bottom"], "flip": side == "r"}),
    ], noborder=True, grad="#2a2a6a"))], pivot=(2 if side == "l" else -2, -2, 0), rot=(0, 0, -0.35 if side == "l" else 0.35),
        role="WING", amp=1.0 if side == "l" else -1.0)
    head = Part("head", [Box(-2.5, -2.5, -3, 5, 5, 3, P("#b8a0e0", "fur", [
        ("eyes", {"face": "front", "y": 2, "sp": 1, "size": 1, "style": "sleepy", "col": C("#a8e8ff"), "lid": C("#6a5a9a")}),
    ]))], pivot=(0, 0, -4), role="HEAD", children=[
        Part("ant_r", [Box(-0.5, -4, -0.5, 1, 4, 1, P("#d8c8f8", "fur"))], pivot=(-1.5, -2.5, -2), rot=(-0.6, 0, -0.4), role="ANTENNA"),
        Part("ant_l", [Box(-0.5, -4, -0.5, 1, 4, 1, P("#d8c8f8", "fur"))], pivot=(1.5, -2.5, -2), rot=(-0.6, 0, 0.4), role="ANTENNA", phase=PI),
    ])
    body = Part("body", [Box(-2, -2, -4, 4, 4, 8, P("#9a84c8", "fur", [
        ("hstripe", {"faces": ["left", "right"], "rows": [1], "col": C("#6a5a9a")}),
        ("vstripe", {"faces": ["top"], "cols": [1], "col": C("#c8b8f0")}),
    ]))], children=[head, wing("l"), wing("r")])
    floater = Part("float", [], pivot=(0, 12, 0), role="BOB", amp=1.2, children=[body])
    return Model("dreamer", [floater], tex=(64, 64))


# ======================================================================== МИМИК

def mimic():
    wood = lambda: P("#5a3a22", "wood", [
        ("vstripe", {"faces": ["front", "back", "left", "right"], "cols": [1, -2], "col": C("#34343e")}),
    ])
    mouth = C("#7a1a2a")
    lid = Part("lid", [Box(-7, -5, -14, 14, 5, 14, P("#5a3a22", "wood", [
        ("vstripe", {"faces": ["front", "back", "left", "right"], "cols": [1, -2], "col": C("#34343e")}),
        ("sigil", {"face": "front", "col": C(GOLD), "y": 4, "pts": [(0, 0), (-1, 0), (0, -1), (-1, -1), (0, 1), (-1, 1)]}),
        ("eyes", {"face": "front", "y": 1, "sp": 3, "size": 1, "col": C("#ff4a4a")}),
    ], faces={"bottom": {"col": "#7a1a2a", "mat": "flesh"}}))], pivot=(0, -9, 7), rot=(-0.35, 0, 0), role="JAW", children=[
        Part("teeth_top", [Box(-6.5, 0, -13.5, 13, 2, 13, P("#efe6d6", "flat", [
            ("teeth", {"faces": ["front", "back", "left", "right"], "top": True}),
            ("clear_face", {"faces": ["top", "bottom"]}),
        ], noborder=True))]),
    ])
    base = Part("base", [Box(-7, -9, -7, 14, 9, 14, P("#5a3a22", "wood", [
        ("vstripe", {"faces": ["front", "back", "left", "right"], "cols": [1, -2], "col": C("#34343e")}),
    ], faces={"top": {"col": "#7a1a2a", "mat": "flesh"}}))], pivot=(0, 21, 0), children=[
        lid,
        Part("teeth_bottom", [Box(-6.5, -2, -6.5, 13, 2, 13, P("#efe6d6", "flat", [
            ("teeth", {"faces": ["front", "back", "left", "right"], "top": False}),
            ("clear_face", {"faces": ["top", "bottom"]}),
        ], noborder=True))], pivot=(0, -9, 0)),
        Part("tongue", [Box(-2, -1, -6, 4, 1, 7, P("#e86a8a", "flesh"))], pivot=(0, -9, 0), rot=(0.12, 0, 0), role="WOBBLE", amp=2.0),
    ])
    legs = []
    for name, (x, z), ph in [("leg_fl", (5, -5), 0), ("leg_br", (-5, 5), 0), ("leg_fr", (-5, -5), PI), ("leg_bl", (5, 5), PI)]:
        legs.append(Part(name, [Box(-1.5, 0, -1.5, 3, 3, 3, P("#3a2416", "wood"))], pivot=(x, 21, z), role="LEG", phase=ph))
    return Model("mimic", [base] + legs, tex=(128, 64))


# ======================================================================== КОТЕЛЬНИК

def cauldron_crawler():
    liquid = C("#6aff5a")
    bubbles = Part("bubbles", [
        Box(-1, -2, -1, 2, 2, 2, P("#9aff8a", "slime", [("glow_face", {"faces": ["front", "back", "left", "right", "top"], "col": C("#9aff8a")})])),
        Box(2, -1.5, 1, 1, 1, 1, P("#9aff8a", "slime", [("glow_face", {"faces": ["front", "back", "left", "right", "top"], "col": C("#9aff8a")})])),
        Box(-3, -1, 2, 1, 1, 1, P("#9aff8a", "slime", [("glow_face", {"faces": ["front", "back", "left", "right", "top"], "col": C("#9aff8a")})])),
    ], pivot=(0, -9.5, 0), role="BOB", amp=0.8)
    pot = Part("pot", [Box(-5.5, -9, -5.5, 11, 9, 11, P("#2e2e36", "metal", [
        ("glow_face", {"faces": ["top"], "col": liquid}),
        ("eyes", {"face": "front", "y": 2, "sp": 2, "size": 1, "col": liquid}),
        ("hstripe", {"faces": ["front", "back", "left", "right"], "rows": [-3], "col": C("#1c1c22")}),
    ]))], pivot=(0, 20, 0), role="WOBBLE", amp=0.4, children=[
        Part("rim", [Box(-6, -1, -6, 12, 1, 12, P("#4a4a56", "metal", [("clear_face", {"faces": ["top", "bottom"]})]))], pivot=(0, -9, 0)),
        bubbles,
    ])
    legs = []
    for name, (x, z), ph in [("leg_fl", (4.5, -4.5), 0), ("leg_br", (-4.5, 4.5), 0), ("leg_fr", (-4.5, -4.5), PI), ("leg_bl", (4.5, 4.5), PI)]:
        legs.append(Part(name, [Box(-1, 0, -1, 2, 4, 2, P("#26262e", "metal"))], pivot=(x, 20, z), role="LEG", phase=ph))
    return Model("cauldron_crawler", [pot] + legs, tex=(64, 64))


# ======================================================================== СКАЛКОВЫЙ ПОЛЗУН

def sculk_crawler():
    cyan = C("#3af0ff")
    head = Part("head", [Box(-3, -2, -4, 6, 4, 4, P("#0b2228", "chitin", [
        ("eyes", {"face": "front", "y": 1, "sp": 1, "size": 1, "col": cyan}),
        ("pixels", {"face": "front", "px": [(0, 2, cyan, True), (5, 2, cyan, True), (2, 0, cyan, True)]}),
    ]))], pivot=(0, -1, -5), role="HEAD")
    body = Part("body", [Box(-4, -3, -5, 8, 4, 10, P("#0e2a30", "chitin", [
        ("spots", {"col": cyan, "n": 3, "big": True}),
    ]))], pivot=(0, 19, 0), children=[head] + insect_legs("leg_", 7, 0.5, "#081a1e", (-3.5, 0, 3.5), y=0.5))
    return Model("sculk_crawler", [body], tex=(64, 32))


# ======================================================================== ЭХО-ТЕНЬ

def echo_shade():
    cyan = C("#5ae8ff")
    cloth = lambda d=1: P("#1a2a32", "cloth", [("tatter", {"depth": d})])
    head = Part("head", [Box(-3, -6, -3, 6, 6, 6, P("#1c2c34", "cloth", [
        ("eyes", {"face": "front", "y": 2, "sp": 1, "size": 1, "style": "hollow", "col": cyan}),
    ]))], pivot=(0, -8, 0), role="HEAD")
    t2 = Part("tail2", [Box(-1.5, 0, -1, 3, 5, 2, cloth(2))], pivot=(0, 6, 0), role="TAIL", phase=1.0)
    body = Part("body", [Box(-3, -8, -2, 6, 8, 4, P("#1a2a32", "cloth", [("spots", {"col": C("#2ad8e8"), "n": 1})]))], children=[
        head,
        Part("tail", [Box(-2.5, 0, -1.5, 5, 6, 3, cloth(1))], role="TAIL", children=[t2]),
        Part("arm_r", [Box(-2, 0, -1, 2, 7, 2, cloth(2))], pivot=(-3, -7, 0), role="ARM"),
        Part("arm_l", [Box(0, 0, -1, 2, 7, 2, cloth(2))], pivot=(3, -7, 0), role="ARM", phase=PI),
    ])
    floater = Part("float", [], pivot=(0, 10, 0), role="BOB", amp=1.5, children=[body])
    return Model("echo_shade", [floater], tex=(64, 32))


# ======================================================================== ТЕНЬ ЖИТЕЛЯ

def hollow_villager():
    robe = "#3a2a3a"
    head = Part("head", [Box(-4, -10, -4, 8, 10, 8, P("#8a8090", "flesh", [
        ("eyes", {"face": "front", "y": 4, "sp": 1, "size": 1, "style": "hollow", "col": C("#e8e0ff"), "ring": C("#1a141e")}),
        ("hstripe", {"faces": ["front"], "rows": [2], "col": C("#2a2228")}),
        ("hstripe", {"faces": ["front", "back", "left", "right"], "rows": [0], "col": C(robe)}),
    ]))], pivot=(0, -12, 0), role="HEAD", children=[
        Part("nose", [Box(-1, -1, -2, 2, 4, 2, P("#7a7080", "flesh"))], pivot=(0, -3, -4)),
    ])
    arm = lambda side, ph: Part(f"arm_{side}", [Box(-3 if side == "r" else 0, 0, -1.5, 3, 10, 3, P(robe, "cloth",
                                faces={"bottom": {"col": "#8a8090", "mat": "flesh"}}))],
                                pivot=(-4 if side == "r" else 4, -11, 0), role="ARM", phase=ph)
    body = Part("body", [Box(-4, -12, -3, 8, 12, 6, P(robe, "cloth", [
        ("hstripe", {"faces": ["front", "back", "left", "right"], "rows": [6], "col": C("#6a5432")}),
        ("vstripe", {"faces": ["front"], "cols": [3, 4], "col": C("#2a1e2a")}),
    ]))], pivot=(0, 18, 0), children=[head, arm("r", 0), arm("l", PI)])
    leg = lambda side, ph: Part(f"leg_{side}", [Box(-2, 0, -2, 4, 6, 4, P("#2a2030", "cloth"))],
                                pivot=(-2 if side == "r" else 2, 18, 0), role="LEG", phase=ph)
    return Model("hollow_villager", [body, leg("r", 0), leg("l", PI)], tex=(64, 64))


# ======================================================================== ТЕНЕПЁС

def shadow_hound():
    fur = lambda c="#1a1424": P(c, "fur")
    head = Part("head", [Box(-3, -3, -5, 6, 6, 5, P("#1e1828", "fur", [
        ("eyes", {"face": "front", "y": 2, "sp": 1, "size": 1, "col": C("#ff3a3a")}),
    ]))], pivot=(0, -2, -6), role="HEAD", children=[
        Part("snout", [Box(-1.5, -0.5, -3, 3, 3, 3, P("#2a2236", "fur", [
            ("pixels", {"face": "front", "px": [(0, 2, C("#efe6d6"), False), (2, 2, C("#efe6d6"), False), (1, 0, C("#08060c"), False)]})]))],
             pivot=(0, 1, -5)),
        Part("ear_r", [Box(-1, -3, 0, 2, 3, 1, fur("#14101c"))], pivot=(-2, -3, -2), role="ANTENNA", amp=0.6),
        Part("ear_l", [Box(-1, -3, 0, 2, 3, 1, fur("#14101c"))], pivot=(2, -3, -2), role="ANTENNA", amp=0.6, phase=PI),
    ])
    body = Part("body", [Box(-3, -3, -6, 6, 6, 12, P("#1a1424", "fur", [
        ("vstripe", {"faces": ["top"], "cols": [2, 3], "col": C("#3a2a4a")}),
    ]))], pivot=(0, 14, 0), children=[
        head,
        Part("tail", [Box(-1, -1, 0, 2, 2, 8, P("#241c30", "fur"))], pivot=(0, -2, 6), rot=(0.6, 0, 0), role="TAIL"),
    ])
    legs = []
    for name, (x, z), ph in [("leg_fl", (2, -4), 0), ("leg_br", (-2, 4), 0), ("leg_fr", (-2, -4), PI), ("leg_bl", (2, 4), PI)]:
        legs.append(Part(name, [Box(-1, 0, -1, 2, 7, 2, fur("#15101e"))], pivot=(x, 17, z), role="LEG", phase=ph))
    return Model("shadow_hound", [body] + legs, tex=(64, 32))


# ======================================================================== ПОРОЖДЕНИЕ ТИТАНА

def titanling():
    vio = C("#b06aff")
    body = Part("body", [Box(-4, -4, -4, 8, 5, 8, P("#1e1a26", "stone", [
        ("cracks", {"col": vio, "n": 1}),
        ("eyes", {"face": "front", "y": 1, "sp": 1, "size": 1, "col": C("#e8c8ff")}),
    ]))], pivot=(0, 20, 0), role="WOBBLE", amp=0.8, children=[
        Part("spikes", [
            Box(-3, -3, -1, 2, 3, 2, P("#2a2436", "stone", [("glow_face", {"faces": ["top"], "col": vio})])),
            Box(1, -3, 0, 2, 3, 2, P("#2a2436", "stone", [("glow_face", {"faces": ["top"], "col": vio})])),
            Box(-1, -4, 2, 2, 4, 2, P("#2a2436", "stone", [("glow_face", {"faces": ["top"], "col": vio})])),
        ], pivot=(0, -4, 0)),
    ])
    legs = []
    for name, (x, z), ph in [("leg_fl", (3, -3), 0), ("leg_br", (-3, 3), 0), ("leg_fr", (-3, -3), PI), ("leg_bl", (3, 3), PI)]:
        legs.append(Part(name, [Box(-1, 0, -1, 2, 3, 2, P("#16121c", "stone"))], pivot=(x, 21, z), role="LEG", phase=ph))
    return Model("titanling", [body] + legs, tex=(64, 32))


# ======================================================================== ТИТАН

def titan():
    vio = C("#b06aff")
    stone = lambda c="#1a1622", n=2: P(c, "stone", [("cracks", {"col": vio, "n": n})])
    head = Part("head", [Box(-4, -5, -6, 8, 6, 7, P("#16121e", "stone", [
        ("eyes", {"face": "front", "y": 2, "sp": 1, "size": 1, "style": "slit", "col": C("#f0e0ff")}),
        ("cracks", {"col": vio, "n": 1, "faces": ["top", "left", "right"]}),
    ]))], pivot=(0, -13, -2), role="HEAD", amp=0.6, children=[
        Part("horn_r", [Box(-1, -5, -1, 2, 5, 2, P("#3a3040", "stone"))], pivot=(-3, -4, -3), rot=(-0.3, 0, -0.4)),
        Part("horn_l", [Box(-1, -5, -1, 2, 5, 2, P("#3a3040", "stone"))], pivot=(3, -4, -3), rot=(-0.3, 0, 0.4)),
    ])
    torso = Part("torso", [Box(-8, -14, -5, 16, 14, 10, P("#1e1a28", "stone", [
        ("cracks", {"col": vio, "n": 3}),
        ("core", {"face": "front", "r": 2.2, "col": C("#e8c8ff"), "y": 5}),
    ]))], pivot=(0, 10, 0), rot=(0.25, 0, 0), role="WOBBLE", amp=0.3, children=[
        head,
        Part("shoulder_r", [Box(-5, -3, -4, 7, 5, 8, P("#141018", "metal", [("cracks", {"col": vio, "n": 1})]))], pivot=(-8, -13, 0)),
        Part("shoulder_l", [Box(-2, -3, -4, 7, 5, 8, P("#141018", "metal", [("cracks", {"col": vio, "n": 1})]))], pivot=(8, -13, 0)),
    ])
    arm = lambda side, ph: Part(f"arm_{side}", [Box(-5 if side == "r" else -1, -2, -3, 6, 20, 6, stone("#1c1824", 2))],
                                pivot=(-11 if side == "r" else 11, -2, 0), role="ARM_ATTACK", phase=ph, children=[
        Part(f"fist_{side}", [Box(-5.5 if side == "r" else -1.5, 18, -3.5, 7, 5, 7, stone("#221c2c", 2))]),
    ])
    leg = lambda side, ph: Part(f"leg_{side}", [Box(-3, 0, -3, 6, 14, 6, stone())],
                                pivot=(-4 if side == "r" else 4, 10, 0), role="LEG", phase=ph, amp=0.6)
    return Model("titan", [torso, arm("r", 0), arm("l", PI), leg("r", 0), leg("l", PI)], tex=(128, 128))


# ======================================================================== СУМРАЧНЫЙ РЫЦАРЬ (гуманоид)

def knight():
    steel = "#3c3c4e"
    trim = C("#8a6cc8")
    visor = C("#d8b8ff")
    plate = lambda feats=(), **kw: P(steel, "metal", list(feats), **kw)
    head = Part("head", [Box(-4, -8, -4, 8, 8, 8, P("#0a0810", "flat", noborder=True), uv=(0, 0))], existing=True, children=[
        Part("crest", [Box(-0.5, -12, -2, 1, 5, 7, P("#5a4a88", "metal", [("rim", {"col": trim, "faces": ["left", "right"]})]))]),
    ])
    hat = Part("hat", [Box(-4, -8, -4, 8, 8, 8, plate([
        ("hstripe", {"faces": ["front"], "rows": [3], "col": visor, "glow": True}),
        ("pixels", {"face": "front", "px": [(0, 3, C("#26263a"), False), (7, 3, C("#26263a"), False),
                                            (3, 5, C("#1a1a26"), False), (4, 5, C("#1a1a26"), False),
                                            (3, 6, C("#1a1a26"), False), (4, 6, C("#1a1a26"), False)]}),
        ("vstripe", {"faces": ["top"], "cols": [3, 4], "col": trim}),
        ("hstripe", {"faces": ["front", "back", "left", "right"], "rows": [-1], "col": trim}),
    ]), dil=0.5, uv=(32, 0))], existing=True)
    body = Part("body", [Box(-4, 0, -2, 8, 12, 4, plate([
        ("hstripe", {"faces": ["front", "back", "left", "right"], "rows": [7], "col": C("#2a1e3a")}),
        ("hstripe", {"faces": ["front", "back"], "rows": [0], "col": trim}),
        ("sigil", {"face": "front", "col": C(GOLD), "y": 3, "pts": [(0, -1), (-1, 0), (0, 0), (1, 0), (0, 1)]}),
    ]), uv=(16, 16))], existing=True, children=[
        Part("cape", [Box(-4.5, 0, 0, 9, 20, 1, P("#2a1040", "cloth", [("tatter", {"depth": 4, "faces": ["front", "back", "left", "right"]})],
                                                   grad="#0e0618", faces={"front": {"col": "#40205e"}}))],
             pivot=(0, 0.5, 2.2), role="CAPE"),
        Part("skirt", [Box(-4.5, 10, -2.5, 9, 5, 5, plate([
            ("vstripe", {"faces": ["front", "back"], "cols": [2, 6], "col": C("#20202c")}),
            ("hstripe", {"faces": ["front", "back", "left", "right"], "rows": [-1], "col": trim}),
        ]))]),
    ])
    rarm = Part("right_arm", [Box(-3, -2, -2, 4, 12, 4, plate([
        ("hstripe", {"faces": ["front", "back", "left", "right"], "rows": [8, -1], "col": C("#26263a")}),
    ]), uv=(40, 16))], existing=True, children=[
        Part("pauldron_r", [Box(-4, -3.5, -3, 5, 3, 6, plate([("rim", {"col": trim, "top": False})]))]),
    ])
    larm = Part("left_arm", [], existing=True, children=[
        Part("pauldron_l", [Box(-1, -3.5, -3, 5, 3, 6, plate([("rim", {"col": trim, "top": False})]))]),
    ])
    rleg = Part("right_leg", [Box(-2, 0, -2, 4, 12, 4, plate([
        ("hstripe", {"faces": ["front", "back", "left", "right"], "rows": [5, 6], "col": C("#26263a")}),
    ]), uv=(0, 16))], existing=True)
    # позиции стандартных частей гуманоида (для превью; в Java их задаёт BipedEntityModel)
    rarm.pivot, larm.pivot, rleg.pivot = (-5, 2, 0), (5, 2, 0), (-1.9, 12, 0)
    larm.preview_boxes = [Box(-1, -2, -2, 4, 12, 4, uv=(40, 16))]
    model = Model("knight", [head, hat, body, rarm, larm, rleg], tex=(64, 64), base="biped", reserved=[(0, 0, 64, 32)])
    model.preview_parts = [Part("left_leg", [Box(-2, 0, -2, 4, 12, 4, uv=(0, 16))], pivot=(1.9, 12, 0))]
    return model


# ======================================================================== МАНТИЯ (надетая)

def mantle():
    cloth = "#1e1436"
    lining = "#3a2266"
    specks = ("spots", {"col": C("#a890e0"), "glow": False, "n": 3})
    hood = Part("hood", [Box(-4, -8, -4, 8, 8, 8, P(cloth, "cloth", [
        specks,
        ("hole", {"face": "front", "rect": (1, 2, 6, 6)}),
        ("rim", {"col": C(lining), "faces": ["front"], "top": True}),
    ]), dil=0.65)])
    robe = Part("robe", [Box(-4, 0, -2, 8, 12, 4, P(cloth, "cloth", [
        specks,
        ("vstripe", {"faces": ["front"], "cols": [3, 4], "col": C("#120c22")}),
        ("pixels", {"face": "front", "px": [(3, 1, C(GOLD), False), (4, 1, C(GOLD), False), (3, 2, C("#b8862a"), False), (4, 2, C("#b8862a"), False)]}),
        ("hstripe", {"faces": ["front", "back", "left", "right"], "rows": [-1], "col": C(lining)}),
    ]), dil=0.6)])
    cape = Part("cape", pivot=(0, 0.3, 2.9), boxes=[Box(-5, 0, -0.5, 10, 19, 1, P(cloth, "cloth", [
        ("spots", {"col": C("#b8a4f0"), "glow": False, "n": 6, "faces": ["back"]}),
        ("hstripe", {"faces": ["back"], "rows": [1], "col": C(GOLD)}),
        ("tatter", {"depth": 3, "faces": ["front", "back", "left", "right"]}),
    ], grad="#0c0818", grad_k=0.6, faces={"front": {"col": lining}}))])
    return Model("dark_mantle", [hood, robe, cape], tex=(64, 64), glow=False)


# ======================================================================== ТЁМНЫЙ ОБЛИК ИГРОКА

def dark_form():
    cape = Part("cape", pivot=(0, 0.3, 2.6), boxes=[Box(-5, 0, -0.5, 10, 17, 1, P("#0c0814", "cloth", [
        ("vstripe", {"faces": ["back"], "cols": [0, -1], "col": C("#6a3ab0"), "glow": True}),
        ("tatter", {"depth": 4, "faces": ["front", "back", "left", "right"]}),
    ], faces={"front": {"col": "#1a1030"}}))])
    eyes = Part("eyes", [Box(-4, -8, -4.15, 8, 8, 0, P("#000000", "flat", [
        ("clear_face", {"faces": ["front", "back", "top", "bottom", "left", "right"]}),
        ("pixels", {"face": "front", "px": [(1, 4, C("#b89aff"), True), (2, 4, C("#f0e4ff"), True),
                                            (5, 4, C("#f0e4ff"), True), (6, 4, C("#b89aff"), True)]}),
    ], noborder=True))])
    return Model("dark_form", [cape, eyes], tex=(64, 32))


ALL_MOBS = [bookling, ink_wisp, cinder_smith, ember_sprite, thornling, sporecap, cogwalker, sparkbug, drumling,
            note_wraith, dreamer, mimic, cauldron_crawler, sculk_crawler, echo_shade, hollow_villager, shadow_hound,
            titanling]
SPECIAL = [titan, knight, mantle, dark_form]
