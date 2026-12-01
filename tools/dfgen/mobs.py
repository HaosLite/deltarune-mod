"""Model specs, palettes and stats of every creature in the mod.

All designs are original. Each model is described once here; the generator paints the
texture from it AND writes the matching Java model code, so UVs always line up.
"""
import math

from .core import Model, Part, hexc, mul

PI = math.pi


def P(*a, **k):
    return Part(*a, **k)


def eyes(at, color, size=(1, 1), glow=True, face="front", **extra):
    d = {"type": "eyes", "at": at, "color": color, "size": size, "glow": glow, "face": face}
    d.update(extra)
    return d


# =============================================================================== mobs

def bookling():
    cover = {"base": "#4a1f3d"}
    return Model("bookling", [
        P("body", box=(-4, -5, -1.5, 8, 10, 3), pivot=(0, 17, 0), mat="cloth", col=cover, anim="WADDLE",
          faces={"right": {"mat": "paper"}, "top": {"mat": "paper"}, "bottom": {"mat": "paper"},
                 "left": {"mat": "cloth", "col": {"base": "#2e1226"}}},
          feats=[
              {"type": "border", "face": ["front", "back"], "color": "#c9a227"},
              {"type": "pixels", "face": "front", "at": [(3, 7), (4, 7), (3, 6), (4, 8)], "color": "#c9a227"},
              eyes([(2, 3), (5, 3)], "#ffe066", size=(1, 2), socket="#1a0712"),
              {"type": "band", "face": "left", "y": 1, "color": "#c9a227"},
              {"type": "band", "face": "left", "y": -2, "color": "#c9a227"},
              {"type": "lines", "face": ["right", "top", "bottom"], "color": "#9a8f7a", "density": 0.8},
          ]),
        P("leg_r", box=(-1, 0, -1, 2, 2, 2), pivot=(-2, 22, 0), mat="cloth", col={"base": "#2a1a24"}, anim="LEG"),
        P("leg_l", box=(-1, 0, -1, 2, 2, 2), pivot=(2, 22, 0), mat="cloth", col={"base": "#2a1a24"}, anim="LEG", phase=PI),
        P("arm_r", box=(-0.5, 0, -0.5, 1, 4, 1), pivot=(-4.5, 14, 0), mat="flat", col={"base": "#e8dcc0"}, anim="ARM_ATTACK", phase=PI, outline=False),
        P("arm_l", box=(-0.5, 0, -0.5, 1, 4, 1), pivot=(4.5, 14, 0), mat="flat", col={"base": "#e8dcc0"}, anim="ARM", outline=False),
        P("ribbon", box=(-0.5, 0, 0, 1, 5, 1), pivot=(1.5, 12, 1), parent=None, mat="flat", col={"base": "#a11d3a"}, anim="SWAY", outline=False),
    ])


def ink_wisp():
    ink = {"base": "#10102a", "light": "#4a4a9a"}
    return Model("ink_wisp", [
        P("head", box=(-3.5, -4, -3.5, 7, 7, 7), pivot=(0, 10, 0), mat="goo", col=ink, anim="BOB", feats=[
            eyes([(1, 2), (4, 2)], "#bff6ff", size=(2, 2), pupil="#151535", pupil_at=(1, 1)),
            {"type": "pixels", "face": "front", "at": [(3, 5)], "color": "#05050f"},
            {"type": "spots", "face": ["top", "left", "right", "back"], "n": 3, "color": "#2b2b6b"},
        ]),
        P("tail1", box=(-2.5, 0, -2.5, 5, 3, 5), pivot=(0, 3, 0), parent="head", mat="goo", col=ink, anim="TAIL"),
        P("tail2", box=(-1.5, 0, -1.5, 3, 3, 3), pivot=(0, 3, 0), parent="tail1", mat="goo", col=ink, anim="TAIL", phase=1.0),
        P("tail3", box=(-0.5, 0, -0.5, 1, 2, 1), pivot=(0, 3, 0), parent="tail2", mat="goo", col=ink, anim="TAIL", phase=2.0, outline=False),
        P("horn_r", box=(-0.5, -2, -0.5, 1, 2, 1), pivot=(-2, -4, 0), parent="head", mat="goo", col=ink, anim="SWAY", outline=False),
        P("horn_l", box=(-0.5, -2, -0.5, 1, 2, 1), pivot=(2, -4, 0), parent="head", mat="goo", col=ink, anim="SWAY", phase=PI, outline=False),
    ])


def cinder_smith():
    soot = {"base": "#2b2523"}
    ember = "#ff6a1f"
    return Model("cinder_smith", [
        P("leg_r", box=(-2, 0, -2, 4, 9, 4), pivot=(-2.5, 15, 0), mat="stone", col=soot, anim="LEG",
          feats=[{"type": "band", "face": "sides", "y": -3, "h": 3, "color": "#1a1513"},
                 {"type": "cracks", "face": ["front", "left"], "n": 1, "len": 3, "color": ember, "glow": True}]),
        P("leg_l", box=(-2, 0, -2, 4, 9, 4), pivot=(2.5, 15, 0), mat="stone", col=soot, anim="LEG", phase=PI,
          feats=[{"type": "band", "face": "sides", "y": -3, "h": 3, "color": "#1a1513"}]),
        P("body", box=(-5, 0, -3, 10, 12, 6), pivot=(0, 3, 0), mat="stone", col=soot, feats=[
            {"type": "cracks", "face": ["front", "back", "left", "right"], "n": 2, "len": 5, "color": ember, "glow": True},
        ]),
        P("apron", box=(-4, 5, -3.6, 8, 8, 1), pivot=(0, 0, 0), parent="body", mat="cloth", col={"base": "#6b4a2f"},
          feats=[{"type": "band", "face": "front", "y": 0, "color": "#3a2a1a"},
                 {"type": "rect", "face": "front", "at": (3, 3, 2, 2), "color": "#8a6a45"}]),
        P("vent_r", box=(-3, 1, 3, 2, 2, 1), parent="body", mat="ember", col={"base": "#ff8a3a"}, glow=True, outline=False),
        P("vent_l", box=(1, 1, 3, 2, 2, 1), parent="body", mat="ember", col={"base": "#ff8a3a"}, glow=True, outline=False),
        P("head", box=(-3.5, -6, -3.5, 7, 6, 7), pivot=(0, 0, -0.5), parent="body", mat="cloth", col={"base": "#3b2a20"}, anim="HEAD",
          feats=[{"type": "rect", "face": "front", "at": (1, 1, 5, 4), "color": "#5a5a62"},
                 {"type": "pixels", "face": "front", "at": (), "color": "#000000"},
                 eyes([(2, 2), (4, 2)], "#ffb03a"),
                 {"type": "band", "face": "front", "y": 4, "color": "#3a3a42"}]),
        P("arm_r", box=(-2.5, -1, -2, 4, 12, 4), pivot=(-6.5, 4, 0), mat="stone", col=soot, anim="ARM_ATTACK",
          feats=[{"type": "band", "face": "sides", "y": -3, "h": 3, "color": "#3a2e2a"},
                 {"type": "cracks", "face": "right", "n": 1, "len": 3, "color": ember, "glow": True}]),
        P("arm_l", box=(-1.5, -1, -2, 4, 12, 4), pivot=(6.5, 4, 0), mat="stone", col=soot, anim="ARM", phase=PI,
          feats=[{"type": "band", "face": "sides", "y": -3, "h": 3, "color": "#3a2e2a"}]),
        P("handle", box=(-0.5, 0, -6, 1, 1, 7), pivot=(-0.5, 10, 0), parent="arm_r", mat="wood", col={"base": "#6b4a2f"}, outline=False),
        P("hammer", box=(-1.5, -1.5, -9, 3, 4, 3), pivot=(0, 0, 0), parent="handle", mat="metal", col={"base": "#4a4a52"},
          feats=[{"type": "pixels", "face": ["left", "right"], "at": [(1, 1), (1, 2)], "color": ember, "glow": True}]),
    ])


def ember_sprite():
    core = {"base": "#ffb347"}
    rod = {"base": "#1c1424"}
    parts = [
        P("core", box=(-2.5, -2.5, -2.5, 5, 5, 5), pivot=(0, 12, 0), mat="ember", col={"base": "#ff8a2a"}, glow=True, anim="BOB", outline=False,
          feats=[{"type": "gradient", "face": "*", "color": "#ffd060", "color2": "#e0501a", "k": 0.8},
                 {"type": "border", "face": "*", "color": "#b8400f", "glow": True},
                 eyes([(1, 1), (3, 1)], "#2a0e04", size=(1, 2), glow=True),
                 {"type": "pixels", "at": [(2, 3)], "color": "#5a2008", "glow": True}]),
        P("crown", box=(-1.5, -3, -1.5, 3, 3, 3), pivot=(0, -2.5, 0), parent="core", mat="ember", col={"base": "#ffe08a"}, glow=True, outline=False),
        P("ring1", pivot=(0, 12, 0), anim="SPIN_Y"),
        P("ring2", pivot=(0, 17, 0), anim="SPIN_Y", amp=-1.5),
    ]
    tip = {"type": "band", "face": "sides", "y": 0, "color": "#ff7a2a", "glow": True}
    for i, (x, z) in enumerate([(5, 0), (-5, 0), (0, 5), (0, -5)]):
        parts.append(P(f"rod{i}", box=(-0.5, -3, -0.5, 1, 6, 1), pivot=(x, 0, z), parent="ring1", mat="stone", col=rod, feats=[tip], outline=False))
    for i, (x, z) in enumerate([(2.5, 2.5), (-2.5, 2.5), (2.5, -2.5), (-2.5, -2.5)]):
        parts.append(P(f"shard{i}", box=(-0.5, -2, -0.5, 1, 4, 1), pivot=(x, 0, z), parent="ring2", mat="stone", col=rod, feats=[tip], outline=False))
    return Model("ember_sprite", parts)


def thornling():
    bark = {"base": "#3b2d3f"}
    leaf = {"base": "#1f4a3f", "accent": "#5a2a6b"}
    vine = {"base": "#2f5a3a", "accent": "#a8d08d"}
    return Model("thornling", [
        P("leg_r", box=(-1, 0, -1, 2, 7, 2), pivot=(-1.5, 17, 0), mat="wood", col=bark, anim="LEG"),
        P("leg_l", box=(-1, 0, -1, 2, 7, 2), pivot=(1.5, 17, 0), mat="wood", col=bark, anim="LEG", phase=PI),
        P("body", box=(-2.5, -9, -2, 5, 9, 4), pivot=(0, 17, 0), mat="wood", col=bark, anim="WADDLE",
          feats=[{"type": "spots", "face": "*", "n": 4, "color": "#3f6b3a"}]),
        P("head", box=(-3.5, -6, -3.5, 7, 6, 7), pivot=(0, -9, 0), parent="body", mat="leaf", col=leaf, anim="HEAD",
          feats=[eyes([(1, 2), (4, 2)], "#c6ff5a", size=(2, 1), socket="#0f241e"),
                 {"type": "rect", "face": "front", "at": (2, 4, 3, 1), "color": "#0a1612"}]),
        P("leaf_l", box=(0, -0.5, -2, 4, 1, 4), pivot=(3.5, -3, 0), rot=(0, 0, -0.35), parent="head", mat="leaf",
          col={"base": "#2b6b5a", "accent": "#7a3a8a"}, anim="SWAY"),
        P("leaf_r", box=(-4, -0.5, -2, 4, 1, 4), pivot=(-3.5, -3, 0), rot=(0, 0, 0.35), parent="head", mat="leaf",
          col={"base": "#2b6b5a", "accent": "#7a3a8a"}, anim="SWAY", phase=PI),
        P("sprout", box=(-1, -3, -1, 2, 3, 2), pivot=(0, -6, 0), parent="head", mat="leaf", col={"base": "#3a8a5a"},
          feats=[{"type": "rect", "face": "top", "at": (0, 0, 2, 2), "color": "#ff7ad9", "glow": True}], outline=False),
        P("arm_r", box=(-0.5, 0, -0.5, 1, 9, 1), pivot=(-3, 9.5, 0), mat="leaf", col=vine, anim="ARM_ATTACK", outline=False,
          feats=[{"type": "pixels", "face": "sides", "at": [(0, 2), (0, 5), (0, 7)], "color": "#d9f0b0"}]),
        P("arm_l", box=(-0.5, 0, -0.5, 1, 9, 1), pivot=(3, 9.5, 0), mat="leaf", col=vine, anim="ARM", phase=PI, outline=False,
          feats=[{"type": "pixels", "face": "sides", "at": [(0, 1), (0, 4), (0, 6)], "color": "#d9f0b0"}]),
    ])


def sporecap():
    stalk = {"base": "#c9bfd4"}
    cap = {"base": "#4b2a6b"}
    return Model("sporecap", [
        P("body", box=(-2.5, -8, -2.5, 5, 8, 5), pivot=(0, 20, 0), mat="flat", col=stalk, anim="WADDLE",
          feats=[eyes([(1, 2), (3, 2)], "#6af2ff", socket="#4b2a6b"),
                 {"type": "pixels", "face": "front", "at": [(2, 4)], "color": "#3b2a4b"},
                 {"type": "gradient", "face": "sides", "color": "#e0d8ea", "color2": "#9a8eac", "k": 0.4}]),
        P("cap", box=(-6, -4, -6, 12, 4, 12), pivot=(0, -8, 0), parent="body", mat="flat", col=cap,
          faces={"bottom": {"mat": "paper", "col": {"base": "#8a6aa8"}}},
          feats=[{"type": "spots", "face": "top", "n": 7, "color": "#6af2ff", "glow": True, "big": True},
                 {"type": "spots", "face": "sides", "n": 2, "color": "#6af2ff", "glow": True},
                 {"type": "band", "face": "sides", "y": -1, "color": "#2e1a42"}]),
        P("leg_r", box=(-1, 0, -1, 2, 4, 2), pivot=(-1.5, 20, 0), mat="flat", col={"base": "#a89cb8"}, anim="LEG"),
        P("leg_l", box=(-1, 0, -1, 2, 4, 2), pivot=(1.5, 20, 0), mat="flat", col={"base": "#a89cb8"}, anim="LEG", phase=PI),
        P("arm_r", box=(-0.5, 0, -0.5, 1, 4, 1), pivot=(-3, 14, 0), mat="flat", col=stalk, anim="ARM_ATTACK", phase=PI, outline=False),
        P("arm_l", box=(-0.5, 0, -0.5, 1, 4, 1), pivot=(3, 14, 0), mat="flat", col=stalk, anim="ARM", outline=False),
    ])


def cogwalker():
    copper = {"base": "#3f7a6a"}
    iron = {"base": "#555a63"}
    return Model("cogwalker", [
        P("leg_r", box=(-1.5, 0, -1.5, 3, 8, 3), pivot=(-2.5, 16, 0), mat="metal", col=iron, anim="LEG",
          feats=[{"type": "band", "face": "sides", "y": 3, "color": "#3a3e45"}]),
        P("leg_l", box=(-1.5, 0, -1.5, 3, 8, 3), pivot=(2.5, 16, 0), mat="metal", col=iron, anim="LEG", phase=PI,
          feats=[{"type": "band", "face": "sides", "y": 3, "color": "#3a3e45"}]),
        P("body", box=(-4.5, -9, -3.5, 9, 9, 7), pivot=(0, 16, 0), mat="metal", col=copper, anim="WADDLE", feats=[
            {"type": "rivets", "face": "sides", "color": "#c9e3d9"},
            {"type": "rect", "face": "front", "at": (1, 1, 7, 4), "color": "#10201c"},
            {"type": "rect", "face": "front", "at": (2, 2, 5, 1), "color": "#7affd6", "glow": True},
            {"type": "lines", "face": "front", "start": 6, "step": 1, "color": "#2b5248", "density": 1.0},
        ]),
        P("head", box=(-2.5, -3, -2.5, 5, 3, 5), pivot=(0, -9, 0), parent="body", mat="metal", col=copper),
        P("antenna", box=(-0.5, -3, -0.5, 1, 3, 1), pivot=(0, -3, 0), parent="head", mat="metal", col=iron, anim="ANTENNA", outline=False),
        P("bulb", box=(-1, -2, -1, 2, 2, 2), pivot=(0, -3, 0), parent="antenna", mat="ember", col={"base": "#ff5a5a"}, glow=True, outline=False),
        P("gear", box=(-3, -3, 0, 6, 6, 1), pivot=(0, -4.5, 3.5), parent="body", mat="metal", col={"base": "#b8862b"}, anim="SPIN_Z",
          feats=[{"type": "checker", "face": ["back", "front"], "color": "#8a6220", "color2": "#d9a64a"},
                 {"type": "rect", "face": ["back", "front"], "at": (2, 2, 2, 2), "color": "#3a2a10"}]),
        P("arm_r", box=(-1, 0, -1, 2, 8, 2), pivot=(-5.5, 8.5, 0), mat="metal", col=iron, anim="ARM_ATTACK"),
        P("arm_l", box=(-1, 0, -1, 2, 8, 2), pivot=(5.5, 8.5, 0), mat="metal", col=iron, anim="ARM", phase=PI),
        P("claw_r", box=(-1.5, 0, -1.5, 3, 2, 3), pivot=(0, 8, 0), parent="arm_r", mat="metal", col={"base": "#3a3e45"}),
        P("claw_l", box=(-1.5, 0, -1.5, 3, 2, 3), pivot=(0, 8, 0), parent="arm_l", mat="metal", col={"base": "#3a3e45"}),
    ])


def sparkbug():
    shell = {"base": "#141a33"}
    spark = "#46d9ff"
    parts = [
        P("body", box=(-3.5, -3, -4, 7, 4, 9), pivot=(0, 20, 1), mat="chitin", col=shell, feats=[
            {"type": "vband", "face": "top", "x": "mid", "color": spark, "glow": True},
            {"type": "spots", "face": ["top", "left", "right"], "n": 3, "color": spark, "glow": True},
        ]),
        P("head", box=(-2, -2, -3, 4, 3, 3), pivot=(0, 0, -4), parent="body", mat="chitin", col={"base": "#0c1022"},
          feats=[eyes([(0, 0), (3, 0)], "#ffffff")]),
        P("mandibles", box=(-2, 0.5, -1, 4, 1, 1), pivot=(0, 0, -3), parent="head", mat="flat", col={"base": "#2a2f4a"}, outline=False),
        P("ant_r", box=(-0.5, -0.5, -4, 1, 1, 4), pivot=(-1, -2, -2.5), rot=(0.6, 0.2, 0), parent="head", mat="flat",
          col={"base": "#2a3a6a"}, anim="ANTENNA", outline=False),
        P("ant_l", box=(-0.5, -0.5, -4, 1, 1, 4), pivot=(1, -2, -2.5), rot=(0.6, -0.2, 0), parent="head", mat="flat",
          col={"base": "#2a3a6a"}, anim="ANTENNA", phase=1.2, outline=False),
    ]
    for i, z in enumerate((-2, 1, 4)):
        ph = 0 if i % 2 == 0 else PI
        parts.append(P(f"leg_l{i}", box=(0, -0.5, -0.5, 4, 1, 1), pivot=(3.5, 21, z), rot=(0, 0, 0.6), mat="flat",
                       col={"base": "#0a0e1e"}, anim="LEG_SIDE", phase=ph, outline=False))
        parts.append(P(f"leg_r{i}", box=(-4, -0.5, -0.5, 4, 1, 1), pivot=(-3.5, 21, z), rot=(0, 0, -0.6), mat="flat",
                       col={"base": "#0a0e1e"}, anim="LEG_SIDE", phase=ph + PI, outline=False))
    return Model("sparkbug", parts)


def drumling():
    lacquer = {"base": "#8a1f2b"}
    gold = "#d6a63a"
    return Model("drumling", [
        P("body", box=(-4.5, -9, -4.5, 9, 9, 9), pivot=(0, 19, 0), mat="flat", col=lacquer, anim="WADDLE",
          faces={"top": {"mat": "paper", "col": {"base": "#e6d8b8"}}, "bottom": {"mat": "wood", "col": {"base": "#4a2a1a"}}},
          feats=[{"type": "diag", "face": ["back", "left", "right"], "step": 4, "color": "#e8dcc0"},
                 {"type": "band", "face": "sides", "y": 0, "color": gold},
                 {"type": "band", "face": "sides", "y": -1, "color": gold},
                 {"type": "border", "face": "top", "color": gold},
                 {"type": "rect", "face": "top", "at": (3, 3, 3, 3), "color": "#cdbd98"},
                 eyes([(2, 3), (6, 3)], "#fff2d0", size=(1, 2), socket="#3a0a12"),
                 {"type": "rect", "face": "front", "at": (3, 6, 3, 1), "color": "#2a060c"}]),
        P("leg_r", box=(-1, 0, -1, 2, 5, 2), pivot=(-2, 19, 0), mat="wood", col={"base": "#3a2418"}, anim="LEG"),
        P("leg_l", box=(-1, 0, -1, 2, 5, 2), pivot=(2, 19, 0), mat="wood", col={"base": "#3a2418"}, anim="LEG", phase=PI),
        P("arm_r", box=(-1, 0, -0.5, 1, 5, 1), pivot=(-4.5, 12, 0), mat="wood", col={"base": "#3a2418"}, anim="DRUM", outline=False),
        P("arm_l", box=(0, 0, -0.5, 1, 5, 1), pivot=(4.5, 12, 0), mat="wood", col={"base": "#3a2418"}, anim="DRUM", phase=PI, outline=False),
        P("stick_r", box=(-0.5, -0.5, -5, 1, 1, 5), pivot=(-0.5, 5, 0), parent="arm_r", mat="wood", col={"base": "#c9a06a"}, outline=False),
        P("stick_l", box=(-0.5, -0.5, -5, 1, 1, 5), pivot=(0.5, 5, 0), parent="arm_l", mat="wood", col={"base": "#c9a06a"}, outline=False),
        P("tip_r", box=(-1, -1, -1, 2, 2, 2), pivot=(0, 0, -5), parent="stick_r", mat="flat", col={"base": "#f0e8d8"}, outline=False),
        P("tip_l", box=(-1, -1, -1, 2, 2, 2), pivot=(0, 0, -5), parent="stick_l", mat="flat", col={"base": "#f0e8d8"}, outline=False),
        P("cymbal", box=(-2.5, -1, -2.5, 5, 1, 5), pivot=(0, 10, 0), mat="metal", col={"base": "#d6a63a"}, anim="SWAY",
          feats=[{"type": "rect", "face": "top", "at": (2, 2, 1, 1), "color": "#fff0b0"}]),
    ])


def note_wraith():
    ghost = {"base": "#b9a8e0"}
    return Model("note_wraith", [
        P("head", box=(-3, -6, -3, 6, 6, 6), pivot=(0, 8, 0), mat="cloth", col=ghost, anim="BOB", feats=[
            eyes([(1, 2), (4, 2)], "#ff7ad9", size=(1, 2), socket="#6a5aa0"),
            {"type": "rect", "face": "front", "at": (2, 5, 2, 1), "color": "#5a4a8a"},
        ]),
        P("robe1", box=(-3.5, 0, -3.5, 7, 5, 7), pivot=(0, 0, 0), parent="head", mat="cloth", col={"base": "#a896d4"},
          feats=[{"type": "gradient", "face": "sides", "color": "#b9a8e0", "color2": "#7a68b0", "k": 0.6}]),
        P("robe2", box=(-2.5, 0, -2.5, 5, 4, 5), pivot=(0, 5, 0), parent="robe1", mat="cloth", col={"base": "#8a78c0"}, anim="TAIL", phase=0.5),
        P("robe3", box=(-1.5, 0, -1.5, 3, 3, 3), pivot=(0, 4, 0), parent="robe2", mat="cloth", col={"base": "#6a5aa0"}, anim="TAIL", phase=1.5),
        P("stem", box=(-0.5, -5, -0.5, 1, 5, 1), pivot=(1.5, -6, 0), parent="head", mat="flat", col={"base": "#1a1426"}, outline=False),
        P("flag", box=(0, 0, -0.5, 3, 2, 1), pivot=(0, -5, 0), parent="stem", mat="flat", col={"base": "#1a1426"}, anim="SWAY",
          feats=[{"type": "rect", "face": ["front", "back"], "at": (0, 0, 3, 1), "color": "#ff7ad9", "glow": True}], outline=False),
        P("arm_r", box=(-0.5, 0, -0.5, 1, 4, 1), pivot=(-3.5, 9, 0), mat="cloth", col={"base": "#a896d4"}, anim="SWAY", outline=False),
        P("arm_l", box=(-0.5, 0, -0.5, 1, 4, 1), pivot=(3.5, 9, 0), mat="cloth", col={"base": "#a896d4"}, anim="SWAY", phase=PI, outline=False),
    ])


def dreamer():
    fur = {"base": "#3b2a5a", "light": "#7a64a8"}

    def wing_paint(scale_spot):
        return [{"type": "gradient", "face": ["top", "bottom"], "dir": "x", "color": "#1e2552", "color2": "#e8a0c0", "k": 0.85},
                {"type": "border", "face": ["top", "bottom"], "color": "#14183a"},
                {"type": "rect", "face": ["top", "bottom"], "at": scale_spot, "color": "#ffd27a", "glow": True},
                {"type": "spots", "face": ["top", "bottom"], "n": 3, "color": "#fff3c8", "glow": True}]

    return Model("dreamer", [
        P("body", box=(-1.5, -1.5, -3, 3, 3, 7), pivot=(0, 14, 1), mat="fur", col=fur, anim="BOB"),
        P("head", box=(-2, -2, -3, 4, 4, 3), pivot=(0, 0, -3), parent="body", mat="fur", col={"base": "#4a3a6a", "light": "#9a84c8"},
          feats=[eyes([(0, 1), (3, 1)], "#ffd27a", size=(1, 2))]),
        P("ant_r", box=(-0.5, -4, -0.5, 1, 4, 1), pivot=(-1, -2, -2), rot=(-0.3, 0, -0.3), parent="head", mat="flat",
          col={"base": "#d8c8f0"}, anim="ANTENNA", outline=False),
        P("ant_l", box=(-0.5, -4, -0.5, 1, 4, 1), pivot=(1, -2, -2), rot=(-0.3, 0, 0.3), parent="head", mat="flat",
          col={"base": "#d8c8f0"}, anim="ANTENNA", phase=0.8, outline=False),
        P("wing_l", box=(0, -0.5, -3, 9, 1, 7), pivot=(1.5, -1, -1), parent="body", mat="flat", col={"base": "#1e2552"},
          anim="WING", feats=wing_paint((5, 2, 2, 2)), outline=False),
        P("wing_r", box=(-9, -0.5, -3, 9, 1, 7), pivot=(-1.5, -1, -1), parent="body", mat="flat", col={"base": "#1e2552"},
          anim="WING", amp=-1.0, feats=wing_paint((2, 2, 2, 2)), outline=False),
        P("hwing_l", box=(0, -0.5, 0, 6, 1, 5), pivot=(1.5, -0.5, 2), parent="body", mat="flat", col={"base": "#1e2552"},
          anim="WING", phase=0.6, feats=wing_paint((3, 1, 1, 1)), outline=False),
        P("hwing_r", box=(-6, -0.5, 0, 6, 1, 5), pivot=(-1.5, -0.5, 2), parent="body", mat="flat", col={"base": "#1e2552"},
          anim="WING", phase=0.6, amp=-1.0, feats=wing_paint((2, 1, 1, 1)), outline=False),
    ])


def mimic():
    wood = {"base": "#4a3020"}
    iron = "#2e2e34"
    inside = "#5a0f18"

    def teeth_on_edge(cv, p, rects, rng, face="top", edge="front"):
        x0, y0, fw, fh = rects[face]
        for fy in range(fh):
            for fx in range(fw):
                cv.put(x0 + fx, y0 + fy, hexc(inside) if (fx + fy) % 5 else hexc("#4a0a12"))
        row = fh - 1  # last row = front edge
        for fx in range(fw):
            cv.put(x0 + fx, y0 + row, hexc("#e8e2d0"))
            if fx % 2 == 0:
                cv.put(x0 + fx, y0 + row - 1, hexc("#cfc6b0"))

    return Model("mimic", [
        P("base", box=(-6, -7, -6, 12, 7, 12), pivot=(0, 21, 0), mat="wood", col=wood, anim="WADDLE", amp=0.5, feats=[
            {"type": "vband", "face": "sides", "x": 1, "color": iron},
            {"type": "vband", "face": "sides", "x": -2, "color": iron},
            {"type": "band", "face": "sides", "y": -1, "color": iron},
            {"type": "custom", "fn": lambda cv, p, r, g: teeth_on_edge(cv, p, r, g, "top")},
        ]),
        P("lid", box=(-6, -4, -12, 12, 4, 12), pivot=(0, -7, 6), parent="base", mat="wood", col=wood, anim="JAW", feats=[
            {"type": "vband", "face": ["top", "back", "left", "right"], "x": 1, "color": iron},
            {"type": "vband", "face": ["top", "back", "left", "right"], "x": -2, "color": iron},
            {"type": "custom", "fn": lambda cv, p, r, g: teeth_on_edge(cv, p, r, g, "bottom")},
            {"type": "rect", "face": "front", "at": (5, 1, 2, 3), "color": "#d4a52a"},
            {"type": "pixels", "face": "front", "at": [(5, 2)], "color": "#3a2a08"},
            eyes([(2, 1), (9, 1)], "#ffd23f", size=(1, 1), socket="#1a0e06"),
        ]),
        P("tongue", box=(-2, -0.5, -7, 4, 1, 6), pivot=(0, -7, -2), parent="base", mat="flat", col={"base": "#d8607a"},
          anim="SWAY", feats=[{"type": "vband", "face": "top", "x": "mid", "color": "#a8405a"}], outline=False),
        P("leg_fr", box=(-1, 0, -1, 2, 3, 2), pivot=(-4.5, 21, -4.5), mat="wood", col={"base": "#2e1c12"}, anim="LEG"),
        P("leg_fl", box=(-1, 0, -1, 2, 3, 2), pivot=(4.5, 21, -4.5), mat="wood", col={"base": "#2e1c12"}, anim="LEG", phase=PI),
        P("leg_br", box=(-1, 0, -1, 2, 3, 2), pivot=(-4.5, 21, 4.5), mat="wood", col={"base": "#2e1c12"}, anim="LEG", phase=PI),
        P("leg_bl", box=(-1, 0, -1, 2, 3, 2), pivot=(4.5, 21, 4.5), mat="wood", col={"base": "#2e1c12"}, anim="LEG"),
    ])


def cauldron_crawler():
    iron = {"base": "#2e2e36"}
    return Model("cauldron_crawler", [
        P("pot", box=(-5, -9, -5, 10, 9, 10), pivot=(0, 21, 0), mat="metal", col=iron, anim="WADDLE", feats=[
            {"type": "band", "face": "sides", "y": 0, "color": "#5a5a66"},
            {"type": "band", "face": "sides", "y": -1, "color": "#1c1c22"},
            {"type": "rect", "face": "top", "at": (1, 1, 8, 8), "color": "#5fe05a", "glow": True},
            {"type": "spots", "face": "top", "n": 5, "color": "#c8ffb8", "glow": True},
            eyes([(2, 3), (6, 3)], "#9dff7a", size=(2, 1), socket="#101014"),
            {"type": "rect", "face": "front", "at": (3, 6, 4, 1), "color": "#101014"},
        ]),
        P("leg_fr", box=(-1, 0, -1, 2, 3, 2), pivot=(-3.5, 21, -3.5), mat="metal", col=iron, anim="LEG"),
        P("leg_fl", box=(-1, 0, -1, 2, 3, 2), pivot=(3.5, 21, -3.5), mat="metal", col=iron, anim="LEG", phase=PI),
        P("leg_br", box=(-1, 0, -1, 2, 3, 2), pivot=(-3.5, 21, 3.5), mat="metal", col=iron, anim="LEG", phase=PI),
        P("leg_bl", box=(-1, 0, -1, 2, 3, 2), pivot=(3.5, 21, 3.5), mat="metal", col=iron, anim="LEG"),
        P("bubbles", pivot=(0, 10, 0), anim="BOB", phase=1.0),
        P("bubble1", box=(-1, -1, -1, 2, 2, 2), pivot=(1.5, 0, 0.5), parent="bubbles", mat="flat", col={"base": "#8dff7a"}, glow=True, outline=False),
        P("bubble2", box=(-0.5, -0.5, -0.5, 1, 1, 1), pivot=(-2, -2, -1), parent="bubbles", mat="flat", col={"base": "#c8ffb8"}, glow=True, outline=False),
    ])


def sculk_crawler():
    body = {"base": "#0e1f24"}
    cyan = "#2ee6e6"
    parts = [
        P("abdomen", box=(-4, -3, 0, 8, 6, 9), pivot=(0, 18, 1), mat="stone", col=body, feats=[
            {"type": "spots", "face": "top", "n": 4, "color": cyan, "glow": True, "big": True},
            {"type": "spots", "face": ["left", "right", "back"], "n": 2, "color": cyan, "glow": True},
        ]),
        P("head", box=(-3.5, -2.5, -6, 7, 5, 6), pivot=(0, 18, 1), mat="stone", col={"base": "#0b1619"}, anim="HEAD", amp=0.5,
          feats=[eyes([(1, 1), (5, 1), (2, 2), (4, 2), (3, 1)], "#7ffcff")]),
    ]
    for i, z in enumerate((-4.5, -2.5, -0.5, 1.5)):
        yaw = (0.5, 0.15, -0.15, -0.5)[i]
        ph = 0 if i % 2 == 0 else PI
        parts.append(P(f"leg_l{i}", box=(0, -0.5, -0.5, 11, 1, 1), pivot=(3, 18.5, z), rot=(0, yaw, 0.7), mat="stone",
                       col={"base": "#0a1416"}, anim="LEG_SIDE", phase=ph, outline=False,
                       feats=[{"type": "pixels", "face": "sides", "at": [(10, 0)], "color": cyan, "glow": True}]))
        parts.append(P(f"leg_r{i}", box=(-11, -0.5, -0.5, 11, 1, 1), pivot=(-3, 18.5, z), rot=(0, -yaw, -0.7), mat="stone",
                       col={"base": "#0a1416"}, anim="LEG_SIDE", phase=ph + PI, outline=False,
                       feats=[{"type": "pixels", "face": "sides", "at": [(0, 0)], "color": cyan, "glow": True}]))
    return Model("sculk_crawler", parts)


def echo_shade():
    robe = {"base": "#0b1a22"}
    echo = "#39d6c6"
    return Model("echo_shade", [
        P("head", box=(-3.5, -7, -3.5, 7, 7, 7), pivot=(0, 4, 0), mat="cloth", col=robe, anim="BOB", feats=[
            {"type": "rect", "face": "front", "at": (1, 2, 5, 4), "color": "#03080a"},
            eyes([(2, 3), (4, 3)], echo),
            {"type": "band", "face": "sides", "y": 0, "color": "#14303a"},
        ]),
        P("shroud", box=(-4, 0, -2.5, 8, 9, 5), pivot=(0, 0, 0), parent="head", mat="cloth", col=robe,
          feats=[{"type": "lines", "face": "sides", "start": 2, "step": 3, "density": 0.45, "color": echo, "glow": True}]),
        P("shred1", box=(-3, 0, -2, 6, 4, 4), pivot=(0, 9, 0), parent="shroud", mat="cloth", col={"base": "#081318"}, anim="TAIL"),
        P("shred2", box=(-2, 0, -1.5, 4, 3, 3), pivot=(0, 4, 0), parent="shred1", mat="cloth", col={"base": "#060e12"}, anim="TAIL", phase=1.0),
        P("arm_r", box=(-1, 0, -1, 2, 11, 2), pivot=(-4.5, 5.5, 0), mat="cloth", col={"base": "#09161c"}, anim="SWAY",
          feats=[{"type": "band", "face": "sides", "y": -1, "color": echo, "glow": True}]),
        P("arm_l", box=(-1, 0, -1, 2, 11, 2), pivot=(4.5, 5.5, 0), mat="cloth", col={"base": "#09161c"}, anim="SWAY", phase=PI,
          feats=[{"type": "band", "face": "sides", "y": -1, "color": echo, "glow": True}]),
    ])


def hollow_villager():
    robe = {"base": "#2a1f3a"}
    skin = {"base": "#6a6478"}
    return Model("hollow_villager", [
        P("leg_r", box=(-2, 0, -2, 4, 12, 4), pivot=(-2, 12, 0), mat="cloth", col={"base": "#1f1830"}, anim="LEG"),
        P("leg_l", box=(-2, 0, -2, 4, 12, 4), pivot=(2, 12, 0), mat="cloth", col={"base": "#1f1830"}, anim="LEG", phase=PI),
        P("body", box=(-4, 0, -3, 8, 12, 6), pivot=(0, 0, 0), mat="cloth", col=robe, feats=[
            {"type": "vband", "face": "front", "x": "mid", "w": 2, "color": "#5a3a7a"},
            {"type": "band", "face": "sides", "y": 7, "color": "#3a2a52"},
        ]),
        P("robe", box=(-4, 12, -3, 8, 6, 6), pivot=(0, 0, 0), parent="body", dil=0.25, mat="cloth", col={"base": "#241a33"},
          feats=[{"type": "band", "face": "sides", "y": -1, "color": "#5a3a7a"}]),
        P("head", box=(-4, -10, -4, 8, 10, 8), pivot=(0, 0, 0), parent="body", mat="flat", col=skin, anim="HEAD", feats=[
            {"type": "band", "face": "front", "y": 3, "color": "#3a3446"},
            eyes([(1, 4), (5, 4)], "#0a0610", size=(2, 2), glow=False, pupil="#c08aff", pupil_at=(1, 1), pupil_glow=True),
            {"type": "gradient", "face": "*", "color": "#7a7488", "color2": "#4a4458", "k": 0.3},
        ]),
        P("nose", box=(-1, -1, -2, 2, 4, 2), pivot=(0, -2, -4), parent="head", mat="flat", col={"base": "#5a5468"}),
        P("arm_r", box=(-1.5, 0, -1.5, 3, 11, 3), pivot=(-5.5, 1, 0), mat="cloth", col=robe, anim="ARM_ATTACK",
          feats=[{"type": "band", "face": "sides", "y": -2, "h": 2, "color": "#6a6478"}]),
        P("arm_l", box=(-1.5, 0, -1.5, 3, 11, 3), pivot=(5.5, 1, 0), mat="cloth", col=robe, anim="ARM", phase=PI,
          feats=[{"type": "band", "face": "sides", "y": -2, "h": 2, "color": "#6a6478"}]),
    ])


def shadow_hound():
    fur = {"base": "#15121c", "light": "#3a2a52"}
    return Model("shadow_hound", [
        P("body", box=(-3, -3, -6, 6, 6, 12), pivot=(0, 13, 0), mat="fur", col=fur),
        P("spines", box=(-0.5, -2, -5, 1, 2, 9), pivot=(0, -3, 0), parent="body", mat="stone", col={"base": "#2a2238"},
          feats=[{"type": "band", "face": "sides", "y": 0, "color": "#9a5aff", "glow": True}], outline=False),
        P("head", box=(-2.5, -3, -5, 5, 5, 5), pivot=(0, 12, -6), mat="fur", col=fur, anim="HEAD",
          feats=[eyes([(0, 1), (4, 1)], "#b46aff")]),
        P("snout", box=(-1.5, -0.5, -8, 3, 3, 3), parent="head", mat="fur", col={"base": "#0e0c14", "light": "#2a2238"},
          feats=[{"type": "rect", "face": "front", "at": (1, 0, 1, 1), "color": "#05040a"},
                 {"type": "rect", "face": "front", "at": (0, 2, 3, 1), "color": "#e8e0f0"}]),
        P("ear_r", box=(-0.5, -2, -0.5, 1, 2, 1), pivot=(-1.5, -3, -2.5), parent="head", mat="fur", col=fur, outline=False),
        P("ear_l", box=(-0.5, -2, -0.5, 1, 2, 1), pivot=(1.5, -3, -2.5), parent="head", mat="fur", col=fur, outline=False),
        P("leg_fr", box=(-1, 0, -1, 2, 8, 2), pivot=(-2, 16, -4.5), mat="fur", col=fur, anim="LEG"),
        P("leg_fl", box=(-1, 0, -1, 2, 8, 2), pivot=(2, 16, -4.5), mat="fur", col=fur, anim="LEG", phase=PI),
        P("leg_br", box=(-1, 0, -1, 2, 8, 2), pivot=(-2, 16, 4.5), mat="fur", col=fur, anim="LEG", phase=PI),
        P("leg_bl", box=(-1, 0, -1, 2, 8, 2), pivot=(2, 16, 4.5), mat="fur", col=fur, anim="LEG"),
        P("tail", box=(-1, -1, 0, 2, 2, 7), pivot=(0, 11, 6), rot=(0.5, 0, 0), mat="fur", col=fur, anim="TAIL",
          feats=[{"type": "band", "face": "sides", "y": 0, "color": "#3a2a52"}]),
    ])


def titanling():
    stone = {"base": "#2a2733"}
    crack = "#9a6aff"
    parts = [
        P("body", box=(-3, -3, -4, 6, 5, 8), pivot=(0, 19, 0), mat="stone", col=stone,
          feats=[{"type": "cracks", "face": "*", "n": 1, "len": 4, "color": crack, "glow": True}]),
        P("spikes", box=(-0.5, -2, -2, 1, 2, 4), pivot=(0, -3, 0), parent="body", mat="stone", col={"base": "#3a2e5a"},
          feats=[{"type": "pixels", "face": "sides", "at": [(0, 0), (2, 0)], "color": "#a888ff", "glow": True}], outline=False),
        P("head", box=(-2, -2, -3, 4, 4, 3), pivot=(0, 18.5, -4), mat="stone", col={"base": "#221f2a"}, anim="HEAD", amp=0.6,
          feats=[eyes([(1, 1)], "#d9c8ff", size=(2, 1), socket="#120f18"),
                 {"type": "pixels", "face": "front", "at": [(1, 3), (2, 3)], "color": "#0c0a10"}]),
    ]
    for i, z in enumerate((-2.5, 2.5)):
        ph = 0 if i == 0 else PI
        parts.append(P(f"leg_l{i}", box=(0, -0.5, -0.5, 4, 1, 1), pivot=(3, 20, z), rot=(0, 0, 0.6), mat="stone", col={"base": "#1c1a24"},
                       anim="LEG_SIDE", phase=ph, outline=False))
        parts.append(P(f"leg_r{i}", box=(-4, -0.5, -0.5, 4, 1, 1), pivot=(-3, 20, z), rot=(0, 0, -0.6), mat="stone", col={"base": "#1c1a24"},
                       anim="LEG_SIDE", phase=ph + PI, outline=False))
    return Model("titanling", parts)


def titan():
    stone = {"base": "#24212c"}
    crack = "#8f5bff"
    crystal = {"base": "#6a4ab0"}
    cr = {"type": "cracks", "face": "*", "n": 2, "len": 6, "color": crack, "glow": True}
    return Model("titan", [
        P("leg_r", box=(-3, 0, -3, 6, 14, 6), pivot=(-4.5, 10, 0), mat="stone", col=stone, anim="LEG", amp=0.6, feats=[cr]),
        P("leg_l", box=(-3, 0, -3, 6, 14, 6), pivot=(4.5, 10, 0), mat="stone", col=stone, anim="LEG", phase=PI, amp=0.6, feats=[cr]),
        P("torso", box=(-8, -22, -5, 16, 22, 10), pivot=(0, 10, 0), rot=(0.18, 0, 0), mat="stone", col=stone, anim="BREATHE", feats=[
            {"type": "cracks", "face": ["front", "back"], "n": 5, "len": 8, "color": crack, "glow": True},
            {"type": "cracks", "face": ["left", "right", "top"], "n": 2, "len": 5, "color": crack, "glow": True},
            {"type": "band", "face": "sides", "y": -2, "h": 2, "color": "#1a1820"},
        ]),
        P("core", box=(-3, -3, -1, 6, 6, 1), pivot=(0, -14, -5), parent="torso", mat="ember", col={"base": "#d6b8ff"}, glow=True,
          feats=[{"type": "rect", "face": "front", "at": (2, 2, 2, 2), "color": "#ffffff", "glow": True}]),
        P("head", box=(-4, -7, -5, 8, 7, 7), pivot=(0, -22, -3), parent="torso", mat="stone", col={"base": "#2c2836"}, anim="HEAD", amp=0.5,
          feats=[{"type": "band", "face": "front", "y": 2, "color": "#16141c"},
                 eyes([(1, 3), (5, 3)], "#f4ecff", size=(2, 1)),
                 {"type": "rect", "face": "front", "at": (2, 5, 4, 1), "color": "#0e0c12"}]),
        P("horn_r", box=(-1, -4, -1, 2, 4, 2), pivot=(-3, -7, -1), rot=(0, 0, -0.3), parent="head", mat="stone", col=crystal,
          feats=[{"type": "band", "face": "sides", "y": 0, "color": "#c8a8ff", "glow": True}], outline=False),
        P("horn_l", box=(-1, -4, -1, 2, 4, 2), pivot=(3, -7, -1), rot=(0, 0, 0.3), parent="head", mat="stone", col=crystal,
          feats=[{"type": "band", "face": "sides", "y": 0, "color": "#c8a8ff", "glow": True}], outline=False),
        P("arm_r", box=(-3, -2, -3, 6, 26, 6), pivot=(-11, -19, 0), parent="torso", mat="stone", col=stone, anim="ARM_ATTACK", amp=0.7, feats=[cr]),
        P("arm_l", box=(-3, -2, -3, 6, 26, 6), pivot=(11, -19, 0), parent="torso", mat="stone", col=stone, anim="ARM_ATTACK", phase=PI, amp=0.7, feats=[cr]),
        P("fist_r", box=(-4, 0, -4, 8, 6, 8), pivot=(0, 23, 0), parent="arm_r", mat="stone", col={"base": "#1e1b25"}, feats=[cr]),
        P("fist_l", box=(-4, 0, -4, 8, 6, 8), pivot=(0, 23, 0), parent="arm_l", mat="stone", col={"base": "#1e1b25"}, feats=[cr]),
        P("plate_r", box=(-4.5, -3, -4.5, 9, 5, 9), pivot=(0, -2, 0), parent="arm_r", mat="stone", col={"base": "#2e2a3a"},
          feats=[{"type": "band", "face": "sides", "y": -1, "color": crack, "glow": True}]),
        P("plate_l", box=(-4.5, -3, -4.5, 9, 5, 9), pivot=(0, -2, 0), parent="arm_l", mat="stone", col={"base": "#2e2a3a"},
          feats=[{"type": "band", "face": "sides", "y": -1, "color": crack, "glow": True}]),
        P("crystal1", box=(-1, -5, -1, 2, 5, 2), pivot=(-4, -20, 5), rot=(-0.4, 0, -0.2), parent="torso", mat="stone", col=crystal,
          feats=[{"type": "band", "face": "sides", "y": 0, "h": 2, "color": "#c8a8ff", "glow": True}], outline=False),
        P("crystal2", box=(-1, -6, -1, 2, 6, 2), pivot=(3, -16, 5), rot=(-0.5, 0, 0.25), parent="torso", mat="stone", col=crystal,
          feats=[{"type": "band", "face": "sides", "y": 0, "h": 2, "color": "#c8a8ff", "glow": True}], outline=False),
        P("crystal3", box=(-1, -4, -1, 2, 4, 2), pivot=(-1, -9, 5), rot=(-0.6, 0, 0), parent="torso", mat="stone", col=crystal,
          feats=[{"type": "band", "face": "sides", "y": 0, "color": "#c8a8ff", "glow": True}], outline=False),
    ])


# ====================================================================== biped based

BIPED_FIXED = [(0, 0, 32, 16), (32, 0, 32, 16), (16, 16, 24, 16), (40, 16, 16, 16), (0, 16, 16, 16)]


def biped_base_parts(col_head, col_hat, col_body, col_arm, col_leg):
    """Parts that come from BipedEntityModel.getModelData (painted, but not emitted)."""
    return [
        P("head", box=(-4, -8, -4, 8, 8, 8), uv=(0, 0), **col_head),
        P("hat", box=(-4, -8, -4, 8, 8, 8), uv=(32, 0), **col_hat),
        P("body", box=(-4, 0, -2, 8, 12, 4), uv=(16, 16), **col_body),
        P("right_arm", box=(-3, -2, -2, 4, 12, 4), uv=(40, 16), **col_arm),
        P("right_leg", box=(-2, 0, -2, 4, 12, 4), uv=(0, 16), **col_leg),
    ]


def knight():
    steel = {"base": "#2a2a36"}
    trim = "#6a4ab0"
    glow = "#e0d0ff"
    base = biped_base_parts(
        dict(mat="flat", col={"base": "#0c0a12"}),
        dict(mat="metal", col=steel, feats=[
            {"type": "rect", "face": "front", "at": (1, 3, 6, 1), "color": glow, "glow": True},
            {"type": "rect", "face": "front", "at": (3, 4, 2, 2), "color": "#100c18"},
            {"type": "band", "face": "sides", "y": -1, "color": trim},
            {"type": "vband", "face": "top", "x": "mid", "w": 2, "color": "#3a3a4a"},
        ]),
        dict(mat="metal", col=steel, feats=[
            {"type": "gradient", "face": "front", "color": "#4a4a5e", "color2": "#20202a", "k": 0.5},
            {"type": "pixels", "face": "front", "at": [(3, 3), (4, 3), (2, 4), (5, 4), (3, 5), (4, 5), (3, 4), (4, 4)], "color": "#b68cff", "glow": True},
            {"type": "band", "face": "sides", "y": 8, "color": "#3a2a22"},
            {"type": "pixels", "face": "front", "at": [(3, 8), (4, 8)], "color": "#d6a63a"},
            {"type": "border", "face": "front", "color": trim},
        ]),
        dict(mat="metal", col=steel, feats=[
            {"type": "band", "face": "sides", "y": 8, "color": trim},
            {"type": "band", "face": "sides", "y": 10, "h": 2, "color": "#1a1a22"},
        ]),
        dict(mat="metal", col=steel, feats=[
            {"type": "band", "face": "sides", "y": 4, "h": 2, "color": "#3a3a4a"},
            {"type": "band", "face": "sides", "y": 9, "h": 3, "color": "#18181f"},
            {"type": "pixels", "face": "front", "at": [(1, 4), (2, 4)], "color": trim},
        ]),
    )
    extras = [
        P("crest", box=(-1, -11.5, -4, 2, 3, 8), parent="head", mat="metal", col={"base": "#4a3a7a"},
          feats=[{"type": "band", "face": "sides", "y": 0, "color": "#9a7ae0"}]),
        P("pauldron_r", box=(-4, -3.5, -3, 5, 4, 6), parent="right_arm", mat="metal", col={"base": "#33334a"},
          feats=[{"type": "band", "face": "sides", "y": -1, "color": trim}, {"type": "rivets", "face": "top", "color": "#9a9ab0"}]),
        P("pauldron_l", box=(-1, -3.5, -3, 5, 4, 6), parent="left_arm", mirror_of="pauldron_r"),
        P("cape", box=(-5, 0, 0, 10, 20, 1), pivot=(0, 0.5, 2.6), parent="body", mat="cloth", col={"base": "#1c1640"},
          faces={"front": {"mat": "cloth", "col": {"base": "#3a2a7a"}}},
          feats=[{"type": "gradient", "face": "back", "color": "#241c52", "color2": "#0c0a1e", "k": 0.6},
                 {"type": "band", "face": "back", "y": 0, "color": trim},
                 {"type": "custom", "fn": _tatter_bottom}]),
        P("tasset", box=(-4.5, 9, -2.5, 9, 4, 5), parent="body", mat="metal", col={"base": "#2e2e3e"},
          feats=[{"type": "band", "face": "sides", "y": -1, "color": trim},
                 {"type": "vband", "face": "front", "x": "mid", "color": "#16161e"}]),
    ]
    return Model("dark_knight", base + extras, base="biped", tex=(64, 64), fixed=BIPED_FIXED)


def _tatter_bottom(cv, p, rects, rng):
    for face in ("front", "back"):
        x0, y0, fw, fh = rects[face]
        for fx in range(fw):
            cut = rng.choice((0, 0, 1, 1, 2, 3))
            for k in range(cut):
                cv.clear(x0 + fx, y0 + fh - 1 - k)


# =============================================================== worn: mantle & form

def mantle():
    cloth = {"base": "#120f24"}
    trim = "#8a7ac8"

    def hood_opening(cv, p, rects, rng):
        x0, y0, fw, fh = rects["front"]
        for fy in range(2, fh):
            for fx in range(1, fw - 1):
                cv.clear(x0 + fx, y0 + fy)
        for fx in range(fw):
            cv.put(x0 + fx, y0 + 1, hexc(trim))

    return Model("mantle", [
        P("hood", box=(-4.5, -8.5, -4.5, 9, 9, 9), dil=0.2, mat="cloth", col=cloth, outline=False, feats=[
            {"type": "custom", "fn": hood_opening},
            {"type": "band", "face": ["left", "right", "back"], "y": -1, "color": "#1e1838"},
            {"type": "vband", "face": "top", "x": "mid", "color": "#1e1838"},
        ]),
        P("capelet", box=(-4.5, -0.3, -2.5, 9, 6, 5), dil=0.35, mat="cloth", col=cloth, outline=False, feats=[
            {"type": "band", "face": "sides", "y": -1, "color": trim},
            {"type": "rect", "face": "front", "at": (4, 0, 1, 2), "color": "#d6c06a"},
            {"type": "diag", "face": ["back", "left", "right"], "step": 5, "color": "#1c1836"},
        ]),
        P("cape", box=(-5, 0, -0.5, 10, 18, 1), mat="cloth", col=cloth, outline=False,
          faces={"front": {"mat": "cloth", "col": {"base": "#2a2152"}}},
          feats=[{"type": "gradient", "face": "back", "color": "#1a1634", "color2": "#07060f", "k": 0.7},
                 {"type": "border", "face": "back", "color": "#241e44"},
                 {"type": "band", "face": "back", "y": 0, "color": trim},
                 {"type": "spots", "face": "back", "n": 6, "color": "#3a3070"},
                 {"type": "custom", "fn": _tatter_bottom}]),
    ], tex=(64, 64))


def dark_form():
    tunic = {"base": "#1c1830"}
    trim = "#6a4ab0"

    def circlet(cv, p, rects, rng):
        for face, (x0, y0, fw, fh) in rects.items():
            for fy in range(fh):
                for fx in range(fw):
                    if face in ("top", "bottom") or fy not in (1, 2):
                        cv.clear(x0 + fx, y0 + fy)
                    else:
                        cv.put(x0 + fx, y0 + fy, hexc("#b8b0d8") if fy == 1 else hexc("#7a72a0"))
        x0, y0, fw, fh = rects["front"]
        for (gx, gy) in ((3, 1), (4, 1), (3, 2), (4, 2)):
            cv.put(x0 + gx, y0 + gy, hexc("#3ad6c6"))
            cv.glowput(x0 + gx, y0 + gy, hexc("#3ad6c6"))

    return Model("dark_form", [
        P("circlet", box=(-4, -8, -4, 8, 8, 8), dil=0.55, mat="flat", outline=False, feats=[{"type": "custom", "fn": circlet}]),
        P("tunic", box=(-4, 0, -2, 8, 12, 4), dil=0.3, mat="cloth", col=tunic, outline=False, feats=[
            {"type": "pixels", "face": "front", "at": [(2, 0), (5, 0), (3, 1), (4, 1)], "color": trim},
            {"type": "pixels", "face": "front", "at": [(3, 3), (4, 3), (3, 4), (4, 4)], "color": "#3ad6c6", "glow": True},
            {"type": "band", "face": "sides", "y": 7, "color": "#3a2a22"},
            {"type": "pixels", "face": "front", "at": [(3, 7), (4, 7)], "color": "#d6a63a"},
            {"type": "band", "face": "sides", "y": -1, "color": trim},
        ]),
        P("sleeve_r", box=(-3, -2, -2, 4, 12, 4), dil=0.3, mat="cloth", col=tunic, outline=False, feats=[
            {"type": "band", "face": "sides", "y": 0, "color": trim},
            {"type": "band", "face": "sides", "y": 7, "h": 3, "color": "#3a3450"},
            {"type": "band", "face": "sides", "y": 8, "color": "#b68cff", "glow": True},
        ]),
        P("sleeve_l", box=(-1, -2, -2, 4, 12, 4), dil=0.3, mirror_of="sleeve_r"),
        P("leg_r", box=(-2, 0, -2, 4, 12, 4), dil=0.3, mat="cloth", col={"base": "#14121e"}, outline=False, feats=[
            {"type": "band", "face": "sides", "y": 8, "h": 4, "color": "#2a2238"},
            {"type": "band", "face": "sides", "y": 8, "color": trim},
        ]),
        P("leg_l", box=(-2, 0, -2, 4, 12, 4), dil=0.3, mirror_of="leg_r"),
        P("dcape", box=(-4.5, 0, -0.5, 9, 14, 1), mat="cloth", col={"base": "#2a1f52"}, outline=False,
          faces={"front": {"mat": "cloth", "col": {"base": "#3a2a6a"}}},
          feats=[{"type": "gradient", "face": "back", "color": "#2a1f52", "color2": "#110c24", "k": 0.6},
                 {"type": "band", "face": "back", "y": 0, "color": trim},
                 {"type": "band", "face": "back", "y": -2, "color": "#b68cff", "glow": True},
                 {"type": "custom", "fn": _tatter_bottom}]),
    ], tex=(64, 64))


CREATURE_MODELS = [bookling, ink_wisp, cinder_smith, ember_sprite, thornling, sporecap, cogwalker, sparkbug, drumling,
                   note_wraith, dreamer, mimic, cauldron_crawler, sculk_crawler, echo_shade, hollow_villager, shadow_hound,
                   titanling]


# ================================================================== stats & metadata
# id: ru, en, floater, hp, dmg, speed, armor, xp, width, height, scale, shadow, egg1, egg2, bolt, effect, eff_sec,
#     ignite, fire_immune, melee, sounds (ambient, hurt, death, step or None), loot (item, min, max, chance)

MOBS = [
    dict(id="bookling", ru="Книжник", en="Bookling", floater=False, hp=12, dmg=3, speed=0.32, armor=0, xp=6, w=0.6, h=0.7,
         scale=1.0, shadow=0.35, egg=(0x4a1f3d, 0xc9a227), bolt=None, effect="WEAKNESS", eff_sec=4, ignite=False, fire=False, melee=True,
         sounds=("ENTITY_SILVERFISH_AMBIENT", "ENTITY_SILVERFISH_HURT", "ENTITY_SILVERFISH_DEATH", "ENTITY_SILVERFISH_STEP"),
         loot=[("minecraft:paper", 1, 3, 0.6), ("minecraft:book", 1, 1, 0.15)]),
    dict(id="ink_wisp", ru="Чернильный дух", en="Ink Wisp", floater=True, hp=14, dmg=2, speed=0.3, armor=0, xp=7, w=0.6, h=0.9,
         scale=1.0, shadow=0.3, egg=(0x10102a, 0x5b4bd6), bolt="INK", effect=None, eff_sec=0, ignite=False, fire=False, melee=False,
         sounds=("ENTITY_VEX_AMBIENT", "ENTITY_VEX_HURT", "ENTITY_VEX_DEATH", None),
         loot=[("minecraft:ink_sac", 1, 2, 0.7)]),
    dict(id="cinder_smith", ru="Угольный подмастерье", en="Cinder Smith", floater=False, hp=28, dmg=6, speed=0.24, armor=4, xp=10, w=0.9, h=1.7,
         scale=1.0, shadow=0.6, egg=(0x2b1d18, 0xff7a2a), bolt=None, effect=None, eff_sec=0, ignite=True, fire=True, melee=True,
         sounds=("ENTITY_PIGLIN_BRUTE_AMBIENT", "ENTITY_PIGLIN_BRUTE_HURT", "ENTITY_PIGLIN_BRUTE_DEATH", "ENTITY_IRON_GOLEM_STEP"),
         loot=[("minecraft:coal", 1, 3, 0.8), ("minecraft:iron_nugget", 2, 6, 0.5)]),
    dict(id="ember_sprite", ru="Искряк", en="Ember Sprite", floater=True, hp=14, dmg=2, speed=0.32, armor=0, xp=7, w=0.6, h=1.0,
         scale=1.0, shadow=0.3, egg=(0x3a1a0a, 0xffb347), bolt="EMBER", effect=None, eff_sec=0, ignite=False, fire=True, melee=False,
         sounds=("ENTITY_BLAZE_AMBIENT", "ENTITY_BLAZE_HURT", "ENTITY_BLAZE_DEATH", None),
         loot=[("minecraft:blaze_powder", 1, 1, 0.4), ("minecraft:glowstone_dust", 1, 2, 0.5)]),
    dict(id="thornling", ru="Терновник", en="Thornling", floater=False, hp=18, dmg=4, speed=0.27, armor=0, xp=7, w=0.6, h=1.45,
         scale=1.0, shadow=0.4, egg=(0x1f4a3f, 0xc6ff5a), bolt=None, effect="POISON", eff_sec=3, ignite=False, fire=False, melee=True,
         sounds=("BLOCK_AZALEA_LEAVES_HIT", "BLOCK_AZALEA_LEAVES_BREAK", "BLOCK_MOSS_BREAK", "BLOCK_GRASS_STEP"),
         loot=[("minecraft:vine", 1, 2, 0.6), ("minecraft:wither_rose", 1, 1, 0.08)]),
    dict(id="sporecap", ru="Споровик", en="Sporecap", floater=False, hp=16, dmg=2, speed=0.22, armor=0, xp=7, w=0.7, h=1.15,
         scale=1.0, shadow=0.45, egg=(0x4b2a6b, 0x6af2ff), bolt="SPORE", effect=None, eff_sec=0, ignite=False, fire=False, melee=True,
         sounds=("ENTITY_SLIME_SQUISH", "ENTITY_SLIME_HURT", "ENTITY_SLIME_DEATH", "ENTITY_SLIME_SQUISH_SMALL"),
         loot=[("minecraft:red_mushroom", 1, 2, 0.6), ("minecraft:glow_berries", 1, 2, 0.3)]),
    dict(id="cogwalker", ru="Шестерёнщик", en="Cogwalker", floater=False, hp=26, dmg=5, speed=0.23, armor=6, xp=10, w=0.8, h=1.35,
         scale=1.0, shadow=0.5, egg=(0x3f7a6a, 0xb8862b), bolt=None, effect="SLOWNESS", eff_sec=3, ignite=False, fire=False, melee=True,
         sounds=("BLOCK_PISTON_EXTEND", "ENTITY_IRON_GOLEM_HURT", "ENTITY_IRON_GOLEM_DEATH", "ENTITY_IRON_GOLEM_STEP"),
         loot=[("minecraft:redstone", 2, 5, 0.8), ("minecraft:copper_ingot", 1, 2, 0.4)]),
    dict(id="sparkbug", ru="Искрящий жук", en="Sparkbug", floater=False, hp=10, dmg=3, speed=0.36, armor=2, xp=5, w=0.8, h=0.55,
         scale=1.0, shadow=0.35, egg=(0x141a33, 0x46d9ff), bolt=None, effect=None, eff_sec=0, ignite=False, fire=False, melee=True,
         sounds=("ENTITY_ENDERMITE_AMBIENT", "ENTITY_ENDERMITE_HURT", "ENTITY_ENDERMITE_DEATH", "ENTITY_ENDERMITE_STEP"),
         loot=[("minecraft:glowstone_dust", 1, 2, 0.5)]),
    dict(id="drumling", ru="Барабанщик", en="Drumling", floater=False, hp=20, dmg=4, speed=0.26, armor=2, xp=8, w=0.7, h=1.25,
         scale=1.0, shadow=0.45, egg=(0x8a1f2b, 0xd6a63a), bolt=None, effect="NAUSEA", eff_sec=5, ignite=False, fire=False, melee=True,
         sounds=("ENTITY_ILLUSIONER_AMBIENT", "ENTITY_ILLUSIONER_HURT", "ENTITY_ILLUSIONER_DEATH", None),
         loot=[("minecraft:leather", 1, 2, 0.5), ("minecraft:note_block", 1, 1, 0.15)]),
    dict(id="note_wraith", ru="Нотный дух", en="Note Wraith", floater=True, hp=14, dmg=2, speed=0.3, armor=0, xp=7, w=0.6, h=1.1,
         scale=1.0, shadow=0.3, egg=(0xb9a8e0, 0xff7ad9), bolt="NOTE", effect=None, eff_sec=0, ignite=False, fire=False, melee=False,
         sounds=("ENTITY_ALLAY_AMBIENT_WITHOUT_ITEM", "ENTITY_ALLAY_HURT", "ENTITY_ALLAY_DEATH", None),
         loot=[("minecraft:amethyst_shard", 1, 2, 0.5)]),
    dict(id="dreamer", ru="Дремотник", en="Dreamer", floater=True, hp=16, dmg=2, speed=0.3, armor=0, xp=8, w=1.0, h=0.8,
         scale=1.0, shadow=0.4, egg=(0x3b2a5a, 0xffd27a), bolt="STAR", effect=None, eff_sec=0, ignite=False, fire=False, melee=False,
         sounds=("ENTITY_PHANTOM_AMBIENT", "ENTITY_PHANTOM_HURT", "ENTITY_PHANTOM_DEATH", None),
         loot=[("minecraft:phantom_membrane", 1, 1, 0.45), ("minecraft:string", 1, 2, 0.5)]),
    dict(id="mimic", ru="Мимик", en="Mimic", floater=False, hp=32, dmg=7, speed=0.25, armor=4, xp=12, w=0.9, h=0.9,
         scale=1.0, shadow=0.55, egg=(0x4a3020, 0xffd23f), bolt=None, effect=None, eff_sec=0, ignite=False, fire=False, melee=True,
         sounds=("BLOCK_CHEST_OPEN", "BLOCK_CHEST_CLOSE", "BLOCK_WOOD_BREAK", "BLOCK_WOOD_STEP"),
         loot=[("minecraft:gold_nugget", 3, 8, 0.9), ("minecraft:emerald", 1, 1, 0.25)]),
    dict(id="cauldron_crawler", ru="Котельник", en="Cauldron Crawler", floater=False, hp=22, dmg=3, speed=0.22, armor=5, xp=9, w=0.8, h=0.95,
         scale=1.0, shadow=0.5, egg=(0x2e2e36, 0x7dff6a), bolt="BUBBLE", effect=None, eff_sec=0, ignite=False, fire=False, melee=True,
         sounds=("BLOCK_BUBBLE_COLUMN_BUBBLE_POP", "ENTITY_IRON_GOLEM_HURT", "BLOCK_ANVIL_DESTROY", "BLOCK_METAL_STEP"),
         loot=[("minecraft:glass_bottle", 1, 2, 0.6), ("minecraft:nether_wart", 1, 2, 0.3)]),
    dict(id="sculk_crawler", ru="Скалковый ползун", en="Sculk Crawler", floater=False, hp=20, dmg=4, speed=0.3, armor=2, xp=9, w=1.2, h=0.7,
         scale=1.0, shadow=0.6, egg=(0x0e1f24, 0x2ee6e6), bolt=None, effect="DARKNESS", eff_sec=4, ignite=False, fire=False, melee=True,
         sounds=("BLOCK_SCULK_SENSOR_CLICKING", "ENTITY_SPIDER_HURT", "ENTITY_SPIDER_DEATH", "ENTITY_SPIDER_STEP"),
         loot=[("minecraft:sculk", 1, 2, 0.6), ("minecraft:echo_shard", 1, 1, 0.05)]),
    dict(id="echo_shade", ru="Эхо-тень", en="Echo Shade", floater=True, hp=18, dmg=3, speed=0.28, armor=0, xp=9, w=0.7, h=1.45,
         scale=1.0, shadow=0.35, egg=(0x0b1a22, 0x39d6c6), bolt="DARK", effect=None, eff_sec=0, ignite=False, fire=False, melee=False,
         sounds=("ENTITY_WARDEN_NEARBY_CLOSE", "ENTITY_PHANTOM_HURT", "ENTITY_PHANTOM_DEATH", None),
         loot=[("minecraft:echo_shard", 1, 1, 0.08), ("minecraft:ender_pearl", 1, 1, 0.25)]),
    dict(id="hollow_villager", ru="Тень жителя", en="Hollow Villager", floater=False, hp=22, dmg=4, speed=0.25, armor=0, xp=8, w=0.6, h=1.95,
         scale=1.0, shadow=0.5, egg=(0x2a1f3a, 0xc08aff), bolt=None, effect="WEAKNESS", eff_sec=4, ignite=False, fire=False, melee=True,
         sounds=("ENTITY_ZOMBIE_VILLAGER_AMBIENT", "ENTITY_ZOMBIE_VILLAGER_HURT", "ENTITY_ZOMBIE_VILLAGER_DEATH", "ENTITY_ZOMBIE_VILLAGER_STEP"),
         loot=[("minecraft:emerald", 1, 1, 0.3), ("minecraft:bread", 1, 2, 0.5)]),
    dict(id="shadow_hound", ru="Тенепёс", en="Shadow Hound", floater=False, hp=18, dmg=4, speed=0.36, armor=0, xp=7, w=0.7, h=0.85,
         scale=1.0, shadow=0.45, egg=(0x15121c, 0xb46aff), bolt=None, effect=None, eff_sec=0, ignite=False, fire=False, melee=True,
         sounds=("ENTITY_WOLF_GROWL", "ENTITY_WOLF_HURT", "ENTITY_WOLF_DEATH", "ENTITY_WOLF_STEP"),
         loot=[("minecraft:bone", 1, 2, 0.6)]),
    dict(id="titanling", ru="Порождение титана", en="Titanling", floater=False, hp=12, dmg=3, speed=0.33, armor=2, xp=4, w=0.8, h=0.6,
         scale=1.0, shadow=0.35, egg=(0x2a2733, 0x9a6aff), bolt=None, effect=None, eff_sec=0, ignite=False, fire=False, melee=True,
         sounds=("ENTITY_SILVERFISH_AMBIENT", "ENTITY_SILVERFISH_HURT", "ENTITY_SILVERFISH_DEATH", "ENTITY_SILVERFISH_STEP"),
         loot=[]),
]

MOB_BY_ID = {m["id"]: m for m in MOBS}
