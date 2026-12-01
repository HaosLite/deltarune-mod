"""Иконки предметов 16x16 (пиксель-арт): ASCII-шаблоны + процедурные спрайты."""
import math

from common import ASSETS, hexc, mix, mul, new, out, rng, save

T = (0, 0, 0, 0)


def from_ascii(rows, pal):
    assert len(rows) == 16, (len(rows), rows)
    img = new(16, 16)
    for y, row in enumerate(rows):
        assert len(row) == 16, (y, len(row), row)
        for x, ch in enumerate(row):
            if ch == ".":
                continue
            img.putpixel((x, y), pal[ch])
    return img


OUT = hexc("#160f22")

# --------------------------------------------------------------- клинки

KNIFE = [
    "................",
    "................",
    "................",
    "............oo..",
    "...........owao.",
    "..........owabo.",
    ".........owabo..",
    "........owabo...",
    ".......owabo....",
    "..oo..owabo.....",
    "..ogooowbo......",
    "...oggobo.......",
    "...ohgggo.......",
    "..ohhooo........",
    ".ohho...........",
    ".ooo............",
]
KNIFE_PAL = {"o": OUT, "w": hexc("#ffffff"), "a": hexc("#c9cede"), "b": hexc("#7d8298"),
             "g": hexc("#7b55b8"), "h": hexc("#4b3022")}

DUSK_BLADE = [
    "..............oo",
    ".............owo",
    "............owao",
    "...........owabo",
    "..........owabo.",
    ".........owabo..",
    "........owabo...",
    ".......owabo....",
    "......owabo.....",
    ".....owabo......",
    ".oo.owabo.......",
    ".oggowbo........",
    "..oggbo.........",
    "..ohgggo........",
    ".ohooggo........",
    "oeo..oo.........",
]
DUSK_BLADE_PAL = {"o": OUT, "w": hexc("#c7b0ff"), "a": hexc("#3f3a58"), "b": hexc("#221d33"),
                  "g": hexc("#8a6cc8"), "h": hexc("#2d2140"), "e": hexc("#d79bff")}

SHADOW_BLADE = [
    "..............oo",
    ".............owo",
    "............owro",
    "...........owrao",
    "..........owrao.",
    ".........owaao..",
    "........owrao...",
    ".......owrao....",
    "......owaao.....",
    ".....owrao......",
    ".oo.owrao.......",
    ".oggowao........",
    "..oggao.........",
    "..ohgggo........",
    ".ohhoggo........",
    "oho..oo.........",
]
SHADOW_BLADE_PAL = {"o": OUT, "w": hexc("#8ff3ff"), "r": hexc("#b47dff"), "a": hexc("#1b1729"),
                    "g": hexc("#3cb6c6"), "h": hexc("#2a2038")}

PENCIL = [
    "................",
    "..............o.",
    ".............oko",
    "............otto",
    "...........oYyto",
    "..........oYyzo.",
    ".........oYyzo..",
    "........oYyzo...",
    ".......oYyzo....",
    "......oYyzo.....",
    ".....oYyzo......",
    "....oYyzo.......",
    "...ommmo........",
    "..oppmo.........",
    "..oPpo..........",
    "..ooo...........",
]
PENCIL_PAL = {"o": hexc("#2a2016"), "k": hexc("#3a3a40"), "t": hexc("#e8c9a0"), "Y": hexc("#ffe27a"),
              "y": hexc("#f2c230"), "z": hexc("#c8961a"), "m": hexc("#b8bcc8"), "p": hexc("#f08aa8"),
              "P": hexc("#ffb3c8")}

DARK_STAFF = [
    "............ooo.",
    "...........oWAso",
    "...........oAAso",
    "...........osszo",
    "..........oogoo.",
    ".........owgo...",
    "........owbo....",
    ".......owbo.....",
    "......owbo......",
    ".....owbo.......",
    "....owbo........",
    "...owbo.........",
    "..owbo..........",
    ".owbo...........",
    ".obo............",
    ".oo.............",
]
DARK_STAFF_PAL = {"o": OUT, "W": hexc("#ffffff"), "A": hexc("#d6a6ff"), "s": hexc("#9b5cf0"),
                  "z": hexc("#5a2aa8"), "g": hexc("#c9a24a"), "w": hexc("#6b5a84"), "b": hexc("#3a2c4e")}

DARK_SWORD = [
    "..............oo",
    ".............oto",
    "............otao",
    "...........otabo",
    "..........otabo.",
    ".........otabo..",
    "........otabo...",
    ".......otabo....",
    "......otabo.....",
    ".....otabo......",
    ".oo.otabo.......",
    ".oggotbo........",
    "..oggbo.........",
    "..ohgggo........",
    ".ohooggo........",
    "oho..oo.........",
]
DARK_SWORD_PAL = {"o": OUT, "t": hexc("#e08cff"), "a": hexc("#4b3d66"), "b": hexc("#2a2140"),
                  "g": hexc("#6d4fb0"), "h": hexc("#1e1630")}

DARK_AXE = [
    "................",
    "...oo...........",
    "..otao..........",
    ".ottaao.....oo..",
    ".otaabbo...oho..",
    ".otabbbbooohho..",
    ".otabbbbbohho...",
    ".otabbbbohho....",
    ".ottabbohho.....",
    "..otaaohho......",
    "...ooohho.......",
    "....ohho........",
    "...ohho.........",
    "..ohho..........",
    ".ohho...........",
    ".oo.............",
]
DARK_AXE_PAL = {"o": OUT, "t": hexc("#e08cff"), "a": hexc("#5a4a78"), "b": hexc("#2e2446"),
                "h": hexc("#3b2a52")}

# --------------------------------------------------------------- броня

DARK_HELMET = [
    "................",
    "................",
    "....oooooooo....",
    "...oaaaaaaaao...",
    "..oabbbbbbbbao..",
    "..obbbbbbbbbbo..",
    "..obttttttttbo..",
    "..obbbbbbbbbbo..",
    "..obbbobbobbbo..",
    "..obbbbbbbbbbo..",
    "...obbbbbbbbo...",
    "....oooooooo....",
    "................",
    "................",
    "................",
    "................",
]
DARK_CHEST = [
    "................",
    "..ooo......ooo..",
    ".oaaao....oaaao.",
    ".obbbaooooabbbo.",
    ".obbbbaaaabbbbo.",
    ".ooobbbttbbbooo.",
    "...obbbttbbbo...",
    "...obbbttbbbo...",
    "...obbbbbbbbo...",
    "...obtbbbbtbo...",
    "...obbbbbbbbo...",
    "...obbbbbbbbo...",
    "...oooooooooo...",
    "................",
    "................",
    "................",
]
DARK_LEGS = [
    "................",
    "................",
    "...oooooooooo...",
    "...oaaaaaaaao...",
    "...obbbttbbbo...",
    "...obbboobbbo...",
    "...obbbo.obbo...",
    "...obbbo.obbo...",
    "...obtbo.obtbo..",
    "...obbbo.obbbo..",
    "...obbbo.obbbo..",
    "...obbbo.obbbo..",
    "...ooooo.ooooo..",
    "................",
    "................",
    "................",
]
DARK_BOOTS = [
    "................",
    "................",
    "................",
    "................",
    "................",
    "................",
    "..oooo....oooo..",
    "..oabo....oabo..",
    "..obbo....obbo..",
    "..obbo....obbo..",
    ".obbbo....obbbo.",
    "obtbbo....obtbbo",
    "oooooo....oooooo",
    "................",
    "................",
    "................",
]
ARMOR_PAL = {"o": OUT, "a": hexc("#6e5c92"), "b": hexc("#2e2446"), "t": hexc("#d08cff")}

# --------------------------------------------------------------- прочее

DARK_SHARD = [
    "................",
    "...........oo...",
    "..........oaao..",
    ".........oabbo..",
    "........oabbbo..",
    ".......oabbbco..",
    "......oabbbco...",
    ".....oabbbco....",
    "....oabbbco.....",
    "....obbbco..oo..",
    "...obbbco..oaco.",
    "...obbco...obco.",
    "..obcco.....oo..",
    "..occo..........",
    "..ooo...........",
    "................",
]
DARK_SHARD_PAL = {"o": hexc("#1c0c34"), "a": hexc("#f0d8ff"), "b": hexc("#9a5ce6"), "c": hexc("#4d2496")}

MANTLE = [
    ".....oooooo.....",
    "....oaaaaaao....",
    "...oabbbbbbao...",
    "...obbddddbbo...",
    "...obddddddbo...",
    "..oobbddddbboo..",
    ".obbbbbyybbbbbo.",
    ".obbbbbyybbbbbo.",
    ".obsbbbbbbbbsbo.",
    "obbbbbbbbbbbbbbo",
    "obbbsbbbbbbbbsbo",
    "obbbbbbbbsbbbbbo",
    "obbsbbbbbbbbbbbo",
    "obbbbbbbbbbbbsbo",
    "obcbcbcbcbcbcbco",
    ".o.o.o.o.o.o.o..",
]
MANTLE_PAL = {"o": hexc("#0d0716"), "a": hexc("#5b3d8c"), "b": hexc("#2a1846"), "d": hexc("#0a0612"),
              "y": hexc("#e8b84a"), "s": hexc("#d8c8ff"), "c": hexc("#1a0e2c")}

LIGHT_SCROLL = [
    "................",
    "................",
    "..oooooooooooo..",
    ".oaabbbbbbbbaao.",
    ".oabooooooooobo.",
    "..obpppppppppo..",
    "..obpqqqqqqppo..",
    "..obpppppppppo..",
    "..obpqqqqqpppo..",
    "..obppppprrppo..",
    "..obppppprRrpo..",
    "..obpppppprrpo..",
    ".oabooooooooobo.",
    ".oaabbbbbbbbaao.",
    "..oooooooooooo..",
    "................",
]
LIGHT_SCROLL_PAL = {"o": hexc("#3a2a18"), "a": hexc("#f5e6c0"), "b": hexc("#cdb68a"), "p": hexc("#f2e2bb"),
                    "q": hexc("#b49a70"), "r": hexc("#ffd75e"), "R": hexc("#fffbe0")}


def candy(body_a, body_b, wrap, wrap_dark, outline, star=False):
    img = new(16, 16)
    cx, cy = 7.5, 7.5
    # обёртка: два «бантика»-треугольника
    for side in (-1, 1):
        for k in range(4):
            x = int(round(cx + side * (4.5 + k)))
            hh = 1.0 + k * 0.9
            for y in range(16):
                if abs(y - cy) <= hh:
                    edge = abs(y - cy) > hh - 0.9 or k == 3
                    c = wrap_dark if edge else (wrap if (k % 2 == 0) else mix(wrap, wrap_dark, 0.35))
                    if 0 <= x < 16:
                        img.putpixel((x, y), c)
    # конфета (круг со спиралью)
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - cx, y - cy)
            if d <= 4.2:
                ang = math.atan2(y - cy, x - cx)
                band = int(((ang / math.pi) * 3 + d * 0.55) * 2) % 2
                c = body_a if band else body_b
                if d > 3.3:
                    c = mul(c, 0.8)
                if x < cx and y < cy and d < 2.6:
                    c = mix(c, (255, 255, 255, 255), 0.25)
                img.putpixel((x, y), c)
            elif d <= 5.0 and abs(x - cx) < 4.6:
                img.putpixel((x, y), outline)
    if star:
        for (x, y) in [(6, 6), (9, 8), (7, 9)]:
            img.putpixel((x, y), hexc("#fff6c8"))
    return img


def orb(core, mid, edge, trail=None, r=4.2, seed=1):
    img = new(16, 16)
    cx, cy = 8.5, 7.5
    if trail:
        for i, t in enumerate(range(0, 6)):
            x, y = int(cx - 2 - t), int(cy + 2 + t * 0.8)
            for dx in (0, 1):
                if 0 <= x + dx < 16 and 0 <= y < 16:
                    img.putpixel((x + dx, y), mix(trail, (0, 0, 0, 0), t / 7))
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - cx, y - cy)
            if d <= r:
                t = d / r
                c = mix(core, mid, min(1, t * 1.4)) if t < 0.7 else mix(mid, edge, (t - 0.7) / 0.3)
                img.putpixel((x, y), c)
    img.putpixel((int(cx - 1), int(cy - 2)), (255, 255, 255, 255))
    return img


def star_sprite(core, glow, size=7):
    img = new(16, 16)
    cx, cy = 7.5, 7.5
    for y in range(16):
        for x in range(16):
            dx, dy = abs(x - cx), abs(y - cy)
            v = max(0.0, 1 - (dx * dy) / 2.2 - (dx + dy) / (size * 1.6))
            if dx < 0.6 or dy < 0.6:
                v = max(v, 1 - max(dx, dy) / size)
            if v > 0.05:
                c = mix(glow, core, min(1, v * 1.6))
                a = int(min(255, 90 + v * 200))
                img.putpixel((x, y), (c[0], c[1], c[2], a))
    return img


def note_sprite():
    rows = [
        "................",
        "................",
        ".......oooooo...",
        ".......oaaaaao..",
        ".......oaooooao.",
        ".......oao..oao.",
        ".......oao..oao.",
        ".......oao..oao.",
        ".......oao..oao.",
        "...oooooao..oao.",
        "..oaaaaaao.ooao.",
        "..oaaaaaao.oaaao",
        "..oaaaaaao.oaaao",
        "...ooooooo..ooo.",
        "................",
        "................",
    ]
    return from_ascii(rows, {"o": hexc("#3a1040"), "a": hexc("#ff7ad9")})


def spore_sprite():
    img = new(16, 16)
    r = rng(7)
    for (cx, cy, rad) in [(7, 8, 3.2), (10.5, 5.5, 2.2), (4.5, 5, 1.8), (11, 10.5, 1.8), (5, 11.5, 1.5)]:
        for y in range(16):
            for x in range(16):
                d = math.hypot(x - cx, y - cy)
                if d <= rad:
                    c = mix(hexc("#d9ff8a"), hexc("#4f8a2a"), d / rad)
                    if r.random() < 0.15:
                        c = hexc("#f4ffd0")
                    img.putpixel((x, y), c)
    return img


def bubble_sprite():
    img = new(16, 16)
    cx, cy, rad = 7.5, 7.5, 5.2
    for y in range(16):
        for x in range(16):
            d = math.hypot(x - cx, y - cy)
            if rad - 1.2 <= d <= rad:
                img.putpixel((x, y), hexc("#7ff0e0", 230))
            elif d < rad - 1.2:
                img.putpixel((x, y), hexc("#2aa8a0", 90))
    for (x, y) in [(5, 5), (6, 4), (5, 6)]:
        img.putpixel((x, y), (255, 255, 255, 255))
    return img


def ink_sprite():
    img = new(16, 16)
    blobs = [(8, 8, 4.0), (5, 11, 2.0), (11, 4, 1.6), (12, 11, 1.3)]
    for (cx, cy, rad) in blobs:
        for y in range(16):
            for x in range(16):
                d = math.hypot(x - cx, y - cy)
                if d <= rad:
                    c = mix(hexc("#2a2440"), hexc("#07060c"), d / rad)
                    img.putpixel((x, y), c)
    img.putpixel((7, 6), hexc("#6a5ea0"))
    img.putpixel((6, 7), hexc("#4a4078"))
    return img


def light_spark():
    img = star_sprite(hexc("#ffffff"), hexc("#ffd84a"), size=7.5)
    for (x, y) in [(2, 2), (13, 3), (3, 13)]:
        img.putpixel((x, y), hexc("#fff3b0"))
    return img


def build_all():
    sprites = {
        "knife": from_ascii(KNIFE, KNIFE_PAL),
        "dusk_blade": from_ascii(DUSK_BLADE, DUSK_BLADE_PAL),
        "shadow_blade": from_ascii(SHADOW_BLADE, SHADOW_BLADE_PAL),
        "pencil": from_ascii(PENCIL, PENCIL_PAL),
        "dark_staff": from_ascii(DARK_STAFF, DARK_STAFF_PAL),
        "dark_sword": from_ascii(DARK_SWORD, DARK_SWORD_PAL),
        "dark_axe": from_ascii(DARK_AXE, DARK_AXE_PAL),
        "dark_helmet": from_ascii(DARK_HELMET, ARMOR_PAL),
        "dark_chestplate": from_ascii(DARK_CHEST, ARMOR_PAL),
        "dark_leggings": from_ascii(DARK_LEGS, ARMOR_PAL),
        "dark_boots": from_ascii(DARK_BOOTS, ARMOR_PAL),
        "dark_shard": from_ascii(DARK_SHARD, DARK_SHARD_PAL),
        "dark_mantle": from_ascii(MANTLE, MANTLE_PAL),
        "light_scroll": from_ascii(LIGHT_SCROLL, LIGHT_SCROLL_PAL),
        "light_spark": light_spark(),
        "candy": candy(hexc("#ff4a5e"), hexc("#fff4f4"), hexc("#ff9cc0"), hexc("#d86a94"), hexc("#5a1424")),
        "dark_candy": candy(hexc("#7a3ad8"), hexc("#1c1030"), hexc("#3a2a6a"), hexc("#241848"), hexc("#0c0618"), star=True),
        "dark_bolt": orb(hexc("#f0d0ff"), hexc("#8a3ae0"), hexc("#2a0a5a"), trail=hexc("#6a2ac0")),
        "ember_bolt": orb(hexc("#fff3a0"), hexc("#ff8a1e"), hexc("#a8200a"), trail=hexc("#ff5a10")),
        "star_bolt": star_sprite(hexc("#ffffff"), hexc("#9ad8ff"), size=7),
        "note_bolt": note_sprite(),
        "spore_bolt": spore_sprite(),
        "bubble_bolt": bubble_sprite(),
        "ink_bolt": ink_sprite(),
    }
    for name, img in sprites.items():
        save(img, f"{ASSETS}/textures/item/{name}.png")
    return sprites


def contact_sheet(sprites, path, scale=8):
    names = list(sprites)
    cols = 8
    rows = (len(names) + cols - 1) // cols
    sheet = new(cols * (16 * scale + 8) + 8, rows * (16 * scale + 8) + 8, (40, 36, 48, 255))
    for i, n in enumerate(names):
        img = sprites[n].resize((16 * scale, 16 * scale), 0)
        x = 8 + (i % cols) * (16 * scale + 8)
        y = 8 + (i // cols) * (16 * scale + 8)
        sheet.alpha_composite(img, (x, y))
    sheet.save(out(path))
