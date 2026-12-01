#!/usr/bin/env python3
"""Regenerates every texture, model and data file of the Dark Fountains mod.

    python3 tools/generate_assets.py

Needs Python 3.9+ and Pillow (pip install pillow). Writes into src/main/resources and two generated
Java files (client/model/MobModels.java and entity/DarkMobKind.java). Preview sheets go to docs/.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from dfgen import core, data, javagen, mobs, preview, sprites, visuals  # noqa: E402

PROJECT = core.PROJECT


def clean():
    for sub in ("assets", "data"):
        p = os.path.join(core.RES, sub)
        if os.path.isdir(p):
            shutil.rmtree(p)


def has_pixels(img):
    return img.getbbox() is not None


def main():
    clean()
    models = [f() for f in mobs.CREATURE_MODELS]
    creature_ids = [m.id for m in models]
    extra = [mobs.titan(), mobs.knight(), mobs.mantle(), mobs.dark_form()]
    entries = []
    for m in models + extra:
        core.pack(m)
        cv = core.paint_model(m)
        core.save_png(cv.img, f"assets/{core.MOD}/textures/entity/{m.id}.png")
        if has_pixels(cv.glow):
            core.save_png(cv.glow, f"assets/{core.MOD}/textures/entity/{m.id}_glow.png")
        if m.id not in ("mantle", "dark_form"):
            entries.append((m.id, preview.render(m, cv)))
    javagen.write_mob_models(models + extra, creature_ids)
    javagen.write_mob_kinds(mobs.MOBS)

    sp = sprites.write_all()
    visuals.write_all()
    data.write_all()

    docs = os.path.join(PROJECT, "docs")
    os.makedirs(docs, exist_ok=True)
    preview.sheet(entries, cols=5, title="Dark Fountains - creatures").save(os.path.join(docs, "preview_mobs.png"))
    _items_sheet(sp, os.path.join(docs, "preview_items.png"))
    print(f"generated {len(models)} creature models, {len(sp)} item sprites")


def _items_sheet(sp, path):
    from PIL import Image, ImageDraw
    names = [n for n in sp if not n.startswith("bolt_")] + [n for n in sp if n.startswith("bolt_")]
    cols, cell = 9, 96
    img = Image.new("RGB", (cols * cell, ((len(names) + cols - 1) // cols) * (cell + 14)), (24, 18, 34))
    d = ImageDraw.Draw(img)
    for i, n in enumerate(names):
        s = sp[n].resize((cell - 16, cell - 16), Image.NEAREST)
        x = (i % cols) * cell + 8
        y = (i // cols) * (cell + 14) + 4
        bg = Image.new("RGBA", s.size, (44, 36, 60, 255))
        bg.alpha_composite(s)
        img.paste(bg.convert("RGB"), (x, y))
        d.text((x, y + cell - 12), n[:15], fill=(220, 210, 240))
    img.save(path)


if __name__ == "__main__":
    main()
