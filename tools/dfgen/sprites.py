"""16x16 item sprites (hand-placed pixel art + a few procedural ones). All original."""
import math

from PIL import Image

from .core import hexc, mul, mix, save_png


def ascii_sprite(rows, pal):
    assert len(rows) == 16, len(rows)
    img = Image.new("RGBA", (16, 16), (0, 0, 0, 0))
    px = img.load()
    for y, row in enumerate(rows):
        assert len(row) == 16, (y, row, len(row))
        for x, ch in enumerate(row):
            if ch == "." or ch == " ":
                continue
            c = pal[ch]
            if len(c) == 2:
                px[x, y] = (*hexc(c[0]), c[1])
            else:
                px[x, y] = (*hexc(c), 255)
    return img


# ------------------------------------------------------------------ diagonal tools

def _blank():
    return Image.new("RGBA", (16, 16), (0, 0, 0, 0))


def _put(img, x, y, c, a=255):
    if 0 <= x < 16 and 0 <= y < 16:
        rgb = hexc(c) if isinstance(c, str) else tuple(c[:3])
        img.load()[x, y] = (rgb[0], rgb[1], rgb[2], a)


def _outline(img, color):
    px = img.load()
    filled = {(x, y) for x in range(16) for y in range(16) if px[x, y][3] > 0}
    for (x, y) in list(filled):
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nx, ny = x + dx, y + dy
            if 0 <= nx < 16 and 0 <= ny < 16 and (nx, ny) not in filled and px[nx, ny][3] == 0:
                px[nx, ny] = (*hexc(color), 255)


def long_weapon(segments, tip=(14, 1), guard=None, outline="#14101c"):
    """segments: list of (length, (highlight, main, shadow)) from the tip downwards (diagonal to bottom-left).
    guard: (index_along_axis, half_length, colour) perpendicular bar."""
    img = _blank()
    tx, ty = tip
    t = 0
    for length, (hi, mid, sh) in segments:
        for _ in range(length):
            cx, cy = tx - t, ty + t
            if t == 0:
                _put(img, cx, cy, mid)
            else:
                _put(img, cx - 1, cy, hi)
                _put(img, cx, cy, mid)
                _put(img, cx, cy + 1, sh)
            t += 1
    if guard:
        gi, half, gc = guard
        cx, cy = tx - gi, ty + gi
        for k in range(-half, half + 1):
            _put(img, cx + k, cy + k, gc)
            _put(img, cx + k + 1, cy + k, mul(hexc(gc), 0.7))
    _outline(img, outline)
    return img


def star_sprite(core="#ffffff", mid="#ffe9a0", halo="#ffcf6a"):
    img = _blank()
    c = 7
    for y in range(16):
        for x in range(16):
            dx, dy = abs(x - c), abs(y - c)
            r = dx + dy
            arm = min(dx, dy)
            if (dx == 0 and dy <= 6) or (dy == 0 and dx <= 7):
                _put(img, x, y, mid if r > 2 else core)
            elif r <= 2:
                _put(img, x, y, core)
            elif arm == 1 and r <= 4:
                _put(img, x, y, mid)
            elif r <= 5 and arm <= 2:
                _put(img, x, y, halo, 120)
    return img


def orb(rim, body, core, r=3.4, cx=7.5, cy=7.5, hollow=False):
    img = _blank()
    for y in range(16):
        for x in range(16):
            d = math.hypot(x + 0.5 - cx - 0.5, y + 0.5 - cy - 0.5)
            if d <= r:
                if hollow and d < r - 1.2:
                    if (x, y) in ((int(cx) - 1, int(cy) - 1), (int(cx) - 1, int(cy))):
                        _put(img, x, y, "#ffffff")
                    continue
                if d > r - 1.0:
                    _put(img, x, y, rim)
                elif d < r * 0.45:
                    _put(img, x, y, core)
                else:
                    _put(img, x, y, body)
            elif d <= r + 1.0:
                _put(img, x, y, rim, 90)
    return img


# ---------------------------------------------------------------------- sprites

def make_all():
    sp = {}

    sp["knife"] = long_weapon([(7, ("#f4f4ff", "#b8b8cc", "#6e6e86")), (3, ("#8a5a3a", "#5a3a2a", "#3a2418")), (1, ("#9a7ae0", "#6a4ab0", "#3a2470"))],
                              tip=(13, 2), guard=(7, 1, "#6a4ab0"))
    sp["knight_blade"] = long_weapon([(10, ("#c8b4ff", "#3a3a4e", "#16161e")), (2, ("#4a3a2a", "#2a1f18", "#160f0a")), (1, ("#e0d0ff", "#9a7ae0", "#4a3a7a"))],
                                     tip=(14, 1), guard=(10, 2, "#4a3a7a"))
    sp["dark_sword"] = long_weapon([(9, ("#d8c0ff", "#5a2aa8", "#24124a")), (2, ("#3a3450", "#2a2238", "#14101c")), (1, ("#9af6ee", "#3ad6c6", "#1a7a72"))],
                                   tip=(14, 1), guard=(9, 2, "#3ad6c6"))
    sp["pencil"] = long_weapon([(1, ("#3a3a3a", "#2a2a2a", "#1a1a1a")), (1, ("#f6dcb8", "#e8c39a", "#b8905a")),
                                (8, ("#ffe98a", "#f2c12e", "#c9921a")), (1, ("#f0f0f0", "#b8b8c0", "#7a7a88")),
                                (2, ("#ffb8c8", "#f07a98", "#b84a68"))], tip=(14, 1), outline="#3a2a10")
    ruler = long_weapon([(13, ("#f4dca0", "#e0c080", "#a8884a"))], tip=(14, 1), outline="#5a4220")
    rp = ruler.load()
    for t in range(1, 13, 2):
        x, y = 14 - t, 1 + t + 1
        if 0 <= x < 16 and 0 <= y < 16:
            rp[x, y] = (*hexc("#5a4220"), 255)
    sp["ruler"] = ruler

    axe_pal = {"o": "#14101c", "h": "#d8c0ff", "m": "#5a2aa8", "s": "#24124a", "b": "#2a2238", "t": "#3ad6c6"}
    sp["dark_axe"] = ascii_sprite([
        "................",
        "......oooo......",
        ".....ohhhmo.....",
        "....ohmmmmmo....",
        "....ohmmmmmsoo..",
        "....ohmmmmsotbo.",
        ".....ohmmsobbo..",
        "......oooobbo...",
        "........obbo....",
        ".......obbo.....",
        "......obbo......",
        ".....obbo.......",
        "....obbo........",
        "...obbo.........",
        "...oto..........",
        "...oo...........",
    ], axe_pal)

    def helmet(pal, extra=None):
        rows = [
            "................",
            "................",
            "................",
            "....oooooooo....",
            "...ohhhhhhmmo...",
            "..ohmmmmmmmmso..",
            "..ohmoooooomso..",
            "..ohmo....omso..",
            "..ohmo....omso..",
            "..oooo....oooo..",
            "................",
            "................",
            "................",
            "................",
            "................",
            "................",
        ]
        return ascii_sprite(_apply(rows, extra), pal)

    def chest(pal, extra=None):
        rows = [
            "................",
            ".oooo......oooo.",
            "ohhmmo....ohmmso",
            "ohmmmmooooommmso",
            "ohmmmmmmmmmmmmso",
            ".ooommmmmmmmsoo.",
            "...ohmmmmmmmso..",
            "...ohmmmmmmmso..",
            "...ohmmmmmmmso..",
            "...ohmmmmmmmso..",
            "...ohmmmmmmmso..",
            "...ohmmmmmmmso..",
            "...oooooooooo...",
            "................",
            "................",
            "................",
        ]
        return ascii_sprite(_apply(rows, extra), pal)

    def legs(pal, extra=None):
        rows = [
            "................",
            "................",
            "...oooooooooo...",
            "...ohmmmmmmmso..",
            "...ohmmmmmmmso..",
            "...ohmsoohmmso..",
            "...ohmsoohmso...",
            "...ohmsoohmso...",
            "...ohmsoohmso...",
            "...ohmsoohmso...",
            "...ohmsoohmso...",
            "...ohmsoohmso...",
            "...oooo..oooo...",
            "................",
            "................",
            "................",
        ]
        return ascii_sprite(_apply(rows, extra), pal)

    def boots(pal, extra=None):
        rows = [
            "................",
            "................",
            "................",
            "................",
            "................",
            "...oooo...oooo..",
            "...ohso...ohso..",
            "...ohso...ohso..",
            "...ohso...ohso..",
            "..oohso..oohso..",
            ".ohmmso.ohmmso..",
            ".ohmmso.ohmmso..",
            ".oooooo.oooooo..",
            "................",
            "................",
            "................",
        ]
        return ascii_sprite(_apply(rows, extra), pal)

    dark = {"o": "#120c1e", "h": "#c8a8ff", "m": "#3a2a5a", "s": "#1e1430", "t": "#3ad6c6", "g": "#d6a63a"}
    sp["dark_helmet"] = helmet(dark, {(7, 7): "t", (8, 7): "t", (5, 4): "t", (10, 4): "t"})
    sp["dark_chestplate"] = chest(dark, {(7, 6): "t", (8, 6): "t", (7, 7): "t", (8, 7): "t", (5, 10): "g", (10, 10): "g"})
    sp["dark_leggings"] = legs(dark, {(6, 3): "g", (7, 3): "g", (8, 3): "g", (9, 3): "g", (5, 8): "t", (10, 8): "t"})
    sp["dark_boots"] = boots(dark, {(5, 9): "t", (12, 9): "t"})

    cap_pal = {"o": "#3a0e12", "h": "#ff6a6a", "m": "#d6262e", "s": "#8a1218", "w": "#ffffff", "b": "#f0f0f0"}
    sp["cap"] = ascii_sprite([
        "................",
        "................",
        "................",
        "................",
        "................",
        "......oooooo....",
        ".....ohhmmmmo...",
        "....ohmmmmmmso..",
        "....ohmmmwmmso..",
        "..oooohmmmmmso..",
        ".ohhhhooooooooo.",
        ".oooooo.........",
        "................",
        "................",
        "................",
        "................",
    ], cap_pal)
    sweater = {"o": "#2a1408", "h": "#ff9a5a", "m": "#e0602a", "s": "#a03a14", "w": "#fff0d8"}
    sp["sweater"] = chest(sweater, {**{(x, 7): "w" for x in range(4, 12)}, **{(x, 10): "w" for x in range(4, 12)}})
    jeans = {"o": "#0e1a30", "h": "#7aa8e0", "m": "#3a6ab0", "s": "#1e3a6a", "g": "#c8a040"}
    sp["jeans"] = legs(jeans, {(5, 3): "g", (10, 3): "g", (7, 4): "s", (8, 4): "s"})
    sneakers = {"o": "#2a2a30", "h": "#ffffff", "m": "#e8e8ee", "s": "#b0b0bc", "r": "#d6262e"}
    sp["sneakers"] = boots(sneakers, {(2, 11): "r", (3, 11): "r", (9, 11): "r", (10, 11): "r", (4, 7): "r", (11, 7): "r"})

    mantle_pal = {"o": "#08060f", "h": "#3a3070", "m": "#1a1634", "s": "#100c22", "g": "#d6c06a", "w": "#c8b8ff", "t": "#8a7ac8"}
    sp["dark_mantle"] = ascii_sprite([
        "................",
        "......oooo......",
        ".....ohhmmo.....",
        "....ohmoomso....",
        "....ohmoomso....",
        "...ohttgttmso...",
        "..ohmmmmmmmmso..",
        "..ohmmmwmmmmso..",
        ".ohmmmmmmmmmmso.",
        ".ohmmmmmmmwmmso.",
        ".ohmwmmmmmmmmso.",
        "ohmmmmmmmmmmmmso",
        "ohmmmmmmwmmmmmso",
        "ohmmmmmmmmmmmmso",
        "oommoommoommooo.",
        "..oo..oo..oo....",
    ], mantle_pal)

    sp["light_spark"] = star_sprite()
    shard_pal = {"o": "#1a0f30", "h": "#c8a8ff", "m": "#6a4ab0", "s": "#3a2470", "w": "#f4ecff"}
    sp["dark_shard"] = ascii_sprite([
        "................",
        "................",
        "..........oo....",
        ".........ohwo...",
        "........ohwmo...",
        ".......ohwmmo...",
        "......ohwmmso...",
        ".....ohwmmso....",
        "....ohwmmso.....",
        "...ohmmmso......",
        "...ommmso.......",
        "...omsso........",
        "....ooo.........",
        "................",
        "................",
        "................",
    ], shard_pal)

    # projectiles
    sp["bolt_dark"] = orb("#b68cff", "#3a1a6a", "#0a0412")
    ink = _blank()
    for y in range(16):
        for x in range(16):
            dx, dy = x - 7.5, y - 8.5
            if dx * dx + dy * dy <= 10 or (y < 8 and abs(dx) <= (y - 2) * 0.55 and y >= 3):
                _put(ink, x, y, "#1a1a40" if dx * dx + dy * dy > 5 else "#2a2a6a")
    _put(ink, 6, 7, "#bff6ff")
    _outline(ink, "#05050f")
    sp["bolt_ink"] = ink
    flame = ascii_sprite([
        "................",
        "................",
        ".......o........",
        "......oyo.......",
        "......oyyo......",
        ".....oyywyo.....",
        ".....oyywwyo....",
        "....oryywwyro...",
        "....oryywwyro...",
        "....orryyyrro...",
        ".....orrrrro....",
        "......ooooo.....",
        "................",
        "................",
        "................",
        "................",
    ], {"o": "#7a1a04", "r": "#ff5a1a", "y": "#ffb347", "w": "#fff2b0"})
    sp["bolt_ember"] = flame
    sp["bolt_note"] = ascii_sprite([
        "................",
        "................",
        "........oooo....",
        "........opppo...",
        "........opoppo..",
        "........opo.oo..",
        "........opo.....",
        "........opo.....",
        ".....oooopo.....",
        "....oppppppo....",
        "....opppppo.....",
        ".....oooooo.....",
        "................",
        "................",
        "................",
        "................",
    ], {"o": "#3a0a2a", "p": "#ff7ad9"})
    sp["bolt_star"] = _small_star()
    spore = _blank()
    for (cx, cy, r) in ((6.5, 7.5, 2.4), (9.5, 6.5, 2.0), (8.5, 9.5, 2.2)):
        for y in range(16):
            for x in range(16):
                if (x + 0.5 - cx) ** 2 + (y + 0.5 - cy) ** 2 <= r * r:
                    _put(spore, x, y, "#6af2ff" if (x + y) % 3 else "#c8fbff")
    _outline(spore, "#14485a")
    sp["bolt_spore"] = spore
    gear = _blank()
    for y in range(16):
        for x in range(16):
            dx, dy = x + 0.5 - 8, y + 0.5 - 8
            d = math.hypot(dx, dy)
            ang = math.atan2(dy, dx)
            tooth = (math.cos(ang * 6) > 0.3)
            if d <= 3.2 or (d <= 4.6 and tooth):
                if d <= 1.2:
                    continue
                _put(gear, x, y, "#d9a64a" if d < 2.6 else "#b8862b")
    _outline(gear, "#3a2a10")
    sp["bolt_gear"] = gear
    sp["bolt_bubble"] = orb("#9dff7a", "#5fe05a", "#c8ffb8", r=3.6, hollow=True)
    return sp


def _small_star():
    img = _blank()
    pts = {(7, 4): "#ffe9a0", (8, 4): "#ffe9a0", (7, 5): "#ffffff", (8, 5): "#ffffff", (7, 10): "#ffe9a0", (8, 10): "#ffe9a0",
           (7, 9): "#ffffff", (8, 9): "#ffffff", (4, 7): "#ffe9a0", (4, 8): "#ffe9a0", (5, 7): "#ffffff", (5, 8): "#ffffff",
           (10, 7): "#ffe9a0", (10, 8): "#ffe9a0", (9, 7): "#ffffff", (9, 8): "#ffffff"}
    for x in range(6, 10):
        for y in range(6, 10):
            pts[(x, y)] = "#ffffff"
    for (x, y), c in pts.items():
        _put(img, x, y, c)
    _outline(img, "#8a6a1a")
    return img


def _apply(rows, extra):
    if not extra:
        return rows
    rows = [list(r) for r in rows]
    for (x, y), ch in extra.items():
        if rows[y][x] != ".":
            rows[y][x] = ch
    return ["".join(r) for r in rows]


ITEM_SPRITES = ["knife", "knight_blade", "dark_sword", "pencil", "ruler", "dark_axe", "dark_helmet", "dark_chestplate",
                "dark_leggings", "dark_boots", "cap", "sweater", "jeans", "sneakers", "dark_mantle", "light_spark", "dark_shard",
                "bolt_dark", "bolt_ink", "bolt_ember", "bolt_note", "bolt_star", "bolt_spore", "bolt_gear", "bolt_bubble"]


def write_all():
    sp = make_all()
    for name, img in sp.items():
        save_png(img, f"assets/darkfountains/textures/item/{name}.png")
    return sp
