"""Полная генерация ресурсов мода: python3 tools/gen/main.py"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import blocks  # noqa: E402
import data  # noqa: E402
import gen_models  # noqa: E402
import icon  # noqa: E402
import lang  # noqa: E402
import sprites  # noqa: E402
from common import ASSETS, DATA, PREVIEW, RES  # noqa: E402


def clean():
    # пересоздаём сгенерированные папки, чтобы не оставалось устаревших файлов
    for sub in ("textures", "models", "blockstates", "lang"):
        p = os.path.join(ASSETS, sub)
        if os.path.isdir(p):
            shutil.rmtree(p)
    for p in (os.path.join(DATA, "darkfountains"), os.path.join(RES, "assets", "minecraft", "textures", "models", "armor")):
        if os.path.isdir(p):
            shutil.rmtree(p)


if __name__ == "__main__":
    clean()
    s = sprites.build_all()
    sprites.contact_sheet(s, f"{PREVIEW}/sprites.png")
    icon.build_icon(s)
    blocks.build_fountain()
    blocks.armor_layers()
    gen_models.build()
    data.build()
    lang.build()
    print("OK: ресурсы сгенерированы")
