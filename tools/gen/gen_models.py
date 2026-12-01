"""Генерация текстур существ, Java-кода моделей и превью."""
import math

from PIL import Image, ImageDraw

import mobs
from common import ASSETS, JAVA, PREVIEW, hexc, mix, new, out, rng, save, write_text
from modelkit import java_anims, java_method, pack, paint_model, render_preview

CONST = lambda mid: mid.upper()


def camel(mid):
    parts = mid.split("_")
    return parts[0] + "".join(p.capitalize() for p in parts[1:])


def has_glow(cv):
    return cv.glow.getbbox() is not None


def swirl_texture(path, base, accent, seed, stars=0, wisps=6, size=64):
    """Тайловая текстура для «энергетического» слоя (аура, звёзды мантии). Чёрный = прозрачный при сложении."""
    r = rng(seed)
    img = new(size, size, (0, 0, 0, 255))
    px = img.load()
    for _ in range(wisps):
        x, y = r.random() * size, r.random() * size
        ang = r.random() * math.tau
        for step in range(70):
            ang += (r.random() - 0.5) * 0.5
            x = (x + math.cos(ang) * 0.9) % size
            y = (y + math.sin(ang) * 0.9) % size
            t = step / 70
            c = mix(base, accent, t)
            k = 0.35 + 0.65 * math.sin(math.pi * t)
            ix, iy = int(x), int(y)
            o = px[ix, iy]
            px[ix, iy] = (min(255, o[0] + int(c[0] * k)), min(255, o[1] + int(c[1] * k)), min(255, o[2] + int(c[2] * k)), 255)
    for _ in range(stars):
        ix, iy = r.randrange(size), r.randrange(size)
        px[ix, iy] = (255, 250, 255, 255)
        for (dx, dy) in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            o = px[(ix + dx) % size, (iy + dy) % size]
            px[(ix + dx) % size, (iy + dy) % size] = (min(255, o[0] + 90), min(255, o[1] + 80), min(255, o[2] + 120), 255)
    save(img, path)


def build():
    models = [f() for f in mobs.ALL_MOBS] + [f() for f in mobs.SPECIAL]
    java_methods = []
    java_consts = []
    ids = []
    previews = {}
    for i, m in enumerate(models):
        pack(m)
        cv = paint_model(m, seed=101 + i * 7)
        save(cv.albedo, f"{ASSETS}/textures/entity/{m.id}.png")
        if m.glow and has_glow(cv):
            save(cv.glow, f"{ASSETS}/textures/entity/{m.id}_glow.png")
        java_methods.append(java_method(m, camel(m.id)))
        if m.id == "titan":
            java_methods.append(java_method(m, "titanAura", dilation_all=0.6))
        java_consts.append(java_anims(m, CONST(m.id)))
        ids.append(m.id)
        previews[m.id] = (m, cv)
    # энергетические текстуры
    swirl_texture(f"{ASSETS}/textures/entity/titan_aura.png", hexc("#3a0a6a"), hexc("#b06aff"), 11, stars=0, wisps=9)
    swirl_texture(f"{ASSETS}/textures/entity/mantle_stars.png", hexc("#1a1050"), hexc("#7a5ae0"), 12, stars=14, wisps=4)
    swirl_texture(f"{ASSETS}/textures/entity/dark_form_aura.png", hexc("#200838"), hexc("#6a2ab0"), 13, stars=4, wisps=7)

    creatures = [m.id for m in models if m.id not in ("knight", "dark_mantle", "dark_form", "titan")]
    cases_create = "\n".join(f"\t\t\tcase \"{mid}\": return {camel(mid)}();" for mid in ids)
    cases_anim = "\n".join(f"\t\t\tcase \"{mid}\": return {CONST(mid)};" for mid in ids)
    java = f"""package ru.danil.darkfountains.client.model;

import net.fabricmc.api.EnvType;
import net.fabricmc.api.Environment;
import net.minecraft.client.model.Dilation;
import net.minecraft.client.model.ModelData;
import net.minecraft.client.model.ModelPartBuilder;
import net.minecraft.client.model.ModelPartData;
import net.minecraft.client.model.ModelTransform;
import net.minecraft.client.model.TexturedModelData;
import net.minecraft.client.render.entity.model.BipedEntityModel;

/**
 * Геометрия всех моделей мода и описание их анимаций.
 * ФАЙЛ СГЕНЕРИРОВАН tools/gen/gen_models.py — правьте описания в tools/gen/mobs.py и перезапустите генератор.
 */
@Environment(EnvType.CLIENT)
@SuppressWarnings("unused")
public final class MobModels {{
	private MobModels() {{
	}}

{chr(10).join(java_methods)}

{chr(10).join(java_consts)}

	public static TexturedModelData create(String id) {{
		switch (id) {{
{cases_create}
			case "titan_aura": return titanAura();
			default: throw new IllegalArgumentException("Unknown model " + id);
		}}
	}}

	public static PartAnim[] anims(String id) {{
		switch (id) {{
{cases_anim}
			default: return new PartAnim[0];
		}}
	}}
}}
"""
    write_text(f"{JAVA}/client/model/MobModels.java", java)

    # превью
    sheet_items = []
    for mid, (m, cv) in previews.items():
        img = render_preview(m, cv, size=220)
        img2 = render_preview(m, cv, size=220, yaw_deg=150, pitch_deg=15)
        sheet_items.append((mid, img, img2, cv))
    cols = 4
    cell_w, cell_h = 220 * 2 + 16, 220 + 26
    rows = (len(sheet_items) + cols - 1) // cols
    sheet = Image.new("RGBA", (cols * cell_w, rows * cell_h), (22, 20, 28, 255))
    d = ImageDraw.Draw(sheet)
    for idx, (mid, a, b, cv) in enumerate(sheet_items):
        x = (idx % cols) * cell_w
        y = (idx // cols) * cell_h
        sheet.paste(a, (x + 4, y + 22))
        sheet.paste(b, (x + 228, y + 22))
        d.text((x + 8, y + 4), mid, fill=(230, 220, 255, 255))
    sheet.save(out(f"{PREVIEW}/mobs.png"))
    # развёртки
    for mid, (m, cv) in previews.items():
        tw, th = m.tex
        k = max(1, 512 // tw)
        big = Image.new("RGBA", (tw * k, th * k), (60, 50, 70, 255))
        big.alpha_composite(cv.albedo.resize((tw * k, th * k), 0))
        big.save(out(f"{PREVIEW}/uv_{mid}.png"))
    return models, creatures


if __name__ == "__main__":
    ms, cr = build()
    print("models:", len(ms), "creatures:", cr)
