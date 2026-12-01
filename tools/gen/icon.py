"""Иконка мода 128x128 для меню модов: открытый тёмный фонтан и нож на звёздном фоне."""
import math
import random

from PIL import Image, ImageDraw, ImageFilter

from common import ASSETS, hexc, mix, save


def build_icon(sprites):
    size = 128
    rnd = random.Random(7)
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    # фон: скруглённый квадрат с радиальным градиентом
    bg = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    px = bg.load()
    for y in range(size):
        for x in range(size):
            d = math.hypot(x - 64, y - 70) / 90.0
            px[x, y] = mix(hexc("#3b1f63"), hexc("#0c0814"), min(1.0, d))
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size - 1, size - 1), radius=22, fill=255)
    img.paste(bg, (0, 0), mask)
    d = ImageDraw.Draw(img)
    # звёзды
    for _ in range(40):
        x, y = rnd.randrange(8, 120), rnd.randrange(6, 70)
        c = rnd.choice(["#b9a3ff", "#ffffff", "#7a5cff"])
        d.point((x, y), fill=hexc(c, rnd.randrange(120, 255)))
    # струя фонтана (свечение)
    glow = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse((40, 18, 88, 108), fill=hexc("#9b5cff", 120))
    glow = glow.filter(ImageFilter.GaussianBlur(10))
    img.alpha_composite(glow)
    d = ImageDraw.Draw(img)
    d.rectangle((60, 24, 67, 92), fill=hexc("#1a0f2e"))
    d.rectangle((62, 24, 65, 92), fill=hexc("#c9a8ff"))
    for i in range(10):
        y = 30 + i * 6
        w = 2 + (i % 3)
        d.rectangle((63 - w - 2, y, 63 - w, y + 2), fill=hexc("#7a4cd8"))
        d.rectangle((64 + w, y + 3, 64 + w + 2, y + 5), fill=hexc("#7a4cd8"))
    # чаша
    d.rectangle((26, 88, 101, 110), fill=hexc("#120c1c"))
    d.rectangle((28, 90, 99, 108), fill=hexc("#2a2140"))
    d.rectangle((28, 90, 99, 93), fill=hexc("#4a3a6a"))
    d.rectangle((34, 94, 93, 99), fill=hexc("#6b3fd0"))
    d.rectangle((34, 94, 93, 95), fill=hexc("#b48cff"))
    d.rectangle((20, 108, 107, 116), fill=hexc("#120c1c"))
    d.rectangle((22, 109, 105, 114), fill=hexc("#221a33"))
    # нож поверх (из спрайта предмета, увеличенный)
    knife = sprites["knife"].resize((64, 64), Image.NEAREST)
    shadow = Image.new("RGBA", knife.size, (0, 0, 0, 0))
    shadow.paste((0, 0, 0, 150), (0, 0), knife.split()[3])
    img.alpha_composite(shadow, (70, 14))
    img.alpha_composite(knife, (66, 10))
    save(img, f"{ASSETS}/icon.png")
    return img
