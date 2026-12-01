"""Datapack + resource JSON: dimensions, biomes, loot, recipes, tags, worldgen, item models, language files."""
from .core import MOD, write_json, hexc
from .mobs import MOBS
from .sprites import ITEM_SPRITES

# --------------------------------------------------------------------- themes
# Keep ids in sync with DarkTheme.java.
THEMES = [
    dict(id="library", ru="Тёмная библиотека", en="Dark Library", fog="#2a2350", sky="#1a1438", water="#3a3a8a",
         grass="#4a3a7a", foliage="#3a2a6a", particle="minecraft:enchant", prob=0.03, top="minecraft:dark_oak_planks",
         sub="minecraft:spruce_planks"),
    dict(id="forge", ru="Тёмная кузня", en="Dark Forge", fog="#4a1a10", sky="#2a0c08", water="#8a3a1a",
         grass="#5a2a1a", foliage="#4a1a10", particle="minecraft:lava", prob=0.004, top="minecraft:blackstone",
         sub="minecraft:basalt"),
    dict(id="garden", ru="Тёмный сад", en="Dark Garden", fog="#1a3a30", sky="#0e221c", water="#1a5a4a",
         grass="#2a6a4a", foliage="#1a5a3a", particle="minecraft:spore_blossom_air", prob=0.02, top="minecraft:moss_block",
         sub="minecraft:rooted_dirt"),
    dict(id="machine", ru="Тёмный механизм", en="Dark Machine", fog="#13303a", sky="#0a1a20", water="#1a4a5a",
         grass="#2a4a5a", foliage="#1a3a4a", particle="minecraft:electric_spark", prob=0.01, top="minecraft:oxidized_cut_copper",
         sub="minecraft:polished_deepslate"),
    dict(id="music", ru="Тёмная сцена", en="Dark Stage", fog="#3a1a3a", sky="#22102a", water="#6a2a7a",
         grass="#6a2a6a", foliage="#4a1a4a", particle="minecraft:note", prob=0.006, top="minecraft:black_concrete",
         sub="minecraft:purple_concrete"),
    dict(id="dream", ru="Мир снов", en="Dream World", fog="#4a3a6a", sky="#2a2050", water="#7a6ac8",
         grass="#8a6ab8", foliage="#a87ac8", particle="minecraft:cherry_leaves", prob=0.02, top="minecraft:pink_wool",
         sub="minecraft:white_wool"),
    dict(id="treasure", ru="Сокровищница", en="Treasury", fog="#3a2a10", sky="#1e1408", water="#6a5a1a",
         grass="#6a5a2a", foliage="#5a4a1a", particle="minecraft:wax_on", prob=0.01, top="minecraft:polished_blackstone",
         sub="minecraft:blackstone"),
    dict(id="alchemy", ru="Тёмная алхимия", en="Dark Alchemy", fog="#1e3a1a", sky="#10220e", water="#3a8a2a",
         grass="#3a6a2a", foliage="#2a5a1a", particle="minecraft:witch", prob=0.01, top="minecraft:mud_bricks",
         sub="minecraft:packed_mud"),
    dict(id="deep", ru="Тёмная глубина", en="Dark Deep", fog="#08181c", sky="#040c0e", water="#0a3a3a",
         grass="#0a3a3a", foliage="#0a2a2a", particle="minecraft:sculk_soul", prob=0.004, top="minecraft:sculk",
         sub="minecraft:deepslate"),
    dict(id="village", ru="Тёмная деревня", en="Dark Village", fog="#2a2440", sky="#161226", water="#3a3a7a",
         grass="#3a3a5a", foliage="#2a2a4a", particle="minecraft:white_ash", prob=0.01, top="minecraft:podzol",
         sub="minecraft:dirt"),
    dict(id="house", ru="Тёмный дом", en="Dark House", fog="#241c30", sky="#120e1a", water="#2a2a5a",
         grass="#3a2a4a", foliage="#2a1a3a", particle="minecraft:ash", prob=0.008, top="minecraft:deepslate_tiles",
         sub="minecraft:deepslate"),
    dict(id="wild", ru="Тёмные земли", en="Dark Lands", fog="#2a1a40", sky="#140a24", water="#2a1a5a",
         grass="#3b2a4a", foliage="#2a1a3a", particle="minecraft:warped_spore", prob=0.012, top=None, sub=None, noise=True),
]

PLACES = {"indoors": ("в помещении", "indoors"), "village": ("в деревне", "in a village"),
          "city": ("в древнем городе", "in an ancient city"), "outdoors": ("под открытым небом", "outdoors")}


def color_int(h):
    r, g, b = hexc(h)
    return (r << 16) | (g << 8) | b


def dimensions():
    common = {
        "ultrawarm": False, "natural": False, "coordinate_scale": 1.0, "has_skylight": True, "has_ceiling": False,
        "ambient_light": 0.12, "fixed_time": 18000, "piglin_safe": False, "bed_works": False,
        "respawn_anchor_works": False, "has_raids": False, "infiniburn": "#minecraft:infiniburn_overworld",
        "effects": "minecraft:overworld", "monster_spawn_light_level": 0, "monster_spawn_block_light_limit": 0,
    }
    write_json(f"data/{MOD}/dimension_type/dark_flat.json", dict(common, min_y=0, height=256, logical_height=256))
    write_json(f"data/{MOD}/dimension_type/dark_wild.json", dict(common, min_y=-64, height=384, logical_height=384))
    for t in THEMES:
        biome_id = f"{MOD}:{t['id']}"
        write_json(f"data/{MOD}/worldgen/biome/{t['id']}.json", {
            "has_precipitation": False,
            "temperature": 0.5,
            "downfall": 0.0,
            "effects": {
                "sky_color": color_int(t["sky"]),
                "fog_color": color_int(t["fog"]),
                "water_color": color_int(t["water"]),
                "water_fog_color": color_int(t["fog"]),
                "grass_color": color_int(t["grass"]),
                "foliage_color": color_int(t["foliage"]),
                "particle": {"options": {"type": t["particle"]}, "probability": t["prob"]},
                "mood_sound": {"sound": "minecraft:ambient.cave", "tick_delay": 6000, "block_search_extent": 8, "offset": 2.0},
            },
            "spawners": {k: [] for k in ("ambient", "axolotls", "creature", "misc", "monster", "underground_water_creature",
                                         "water_ambient", "water_creature")},
            "spawn_costs": {},
            "carvers": {},
            "features": [[] for _ in range(11)],
        })
        if t.get("noise"):
            gen = {"type": "minecraft:noise", "settings": "minecraft:overworld",
                   "biome_source": {"type": "minecraft:fixed", "biome": biome_id}}
            dtype = f"{MOD}:dark_wild"
        else:
            gen = {"type": "minecraft:flat", "settings": {
                "biome": biome_id, "features": False, "lakes": False, "structure_overrides": [],
                "layers": [{"block": "minecraft:bedrock", "height": 1}, {"block": "minecraft:deepslate", "height": 59},
                           {"block": t["sub"], "height": 3}, {"block": t["top"], "height": 1}]}}
            dtype = f"{MOD}:dark_flat"
        write_json(f"data/{MOD}/dimension/{t['id']}.json", {"type": dtype, "generator": gen})


# ---------------------------------------------------------------------- loot

def _count(lo, hi):
    if lo == hi:
        return {"function": "minecraft:set_count", "count": float(lo)}
    return {"function": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": float(lo), "max": float(hi)}}


def _pool(item, lo, hi, chance=1.0, looting=True, extra_functions=None):
    entry = {"type": "minecraft:item", "name": item, "functions": [_count(lo, hi)] + (extra_functions or [])}
    if looting:
        entry["functions"].append({"function": "minecraft:looting_enchant", "count": {"type": "minecraft:uniform", "min": 0.0, "max": 1.0}})
    pool = {"rolls": 1.0, "bonus_rolls": 0.0, "entries": [entry]}
    if chance < 1.0:
        pool["conditions"] = [{"condition": "minecraft:killed_by_player"}, {"condition": "minecraft:random_chance", "chance": chance}]
    return pool


def entity_loot():
    shard = f"{MOD}:dark_shard"
    for m in MOBS:
        pools = []
        if m["id"] == "titanling":
            pools.append(_pool(f"{MOD}:light_spark", 1, 2, 1.0, looting=False))
            pools.append(_pool(shard, 1, 1, 0.3))
        else:
            pools.append(_pool(shard, 1, 2, 0.45))
        for (item, lo, hi, ch) in m["loot"]:
            pools.append(_pool(item, lo, hi, ch))
        write_json(f"data/{MOD}/loot_tables/entities/{m['id']}.json", {"type": "minecraft:entity", "pools": pools})
    write_json(f"data/{MOD}/loot_tables/entities/dark_knight.json", {"type": "minecraft:entity", "pools": [
        _pool(f"{MOD}:knight_blade", 1, 1, 1.0, looting=False), _pool(shard, 3, 6, 1.0), _pool(f"{MOD}:light_spark", 1, 2, 1.0)]})
    write_json(f"data/{MOD}/loot_tables/entities/titan.json", {"type": "minecraft:entity", "pools": [
        _pool(shard, 8, 14, 1.0), _pool(f"{MOD}:light_spark", 3, 5, 1.0, looting=False),
        _pool("minecraft:crying_obsidian", 2, 5, 1.0)]})
    write_json(f"data/{MOD}/loot_tables/blocks/dark_fountain.json", {"type": "minecraft:block", "pools": [{
        "rolls": 1.0, "bonus_rolls": 0.0, "entries": [{"type": "minecraft:item", "name": f"{MOD}:dark_fountain"}],
        "conditions": [{"condition": "minecraft:survives_explosion"}]}]})


def _e(item, w, lo=1, hi=1, funcs=None):
    e = {"type": "minecraft:item", "name": item, "weight": w}
    fs = []
    if (lo, hi) != (1, 1):
        fs.append(_count(lo, hi))
    if funcs:
        fs += funcs
    if fs:
        e["functions"] = fs
    return e


ENCH = [{"function": "minecraft:enchant_randomly"}]

THEME_LOOT = {
    "library": [_e("minecraft:book", 20, 1, 4), _e("minecraft:paper", 20, 2, 6), _e("minecraft:enchanted_book", 8, funcs=ENCH),
                _e("minecraft:experience_bottle", 10, 1, 3), _e("minecraft:lapis_lazuli", 12, 2, 6), _e("minecraft:name_tag", 3)],
    "forge": [_e("minecraft:iron_ingot", 20, 1, 5), _e("minecraft:gold_ingot", 10, 1, 3), _e("minecraft:coal", 20, 2, 8),
              _e("minecraft:netherite_scrap", 2), _e("minecraft:iron_sword", 6, funcs=ENCH), _e("minecraft:anvil", 2)],
    "garden": [_e("minecraft:wheat_seeds", 15, 2, 8), _e("minecraft:bone_meal", 20, 2, 8), _e("minecraft:golden_carrot", 10, 1, 3),
               _e("minecraft:glow_berries", 15, 2, 6), _e("minecraft:flowering_azalea", 6), _e("minecraft:sweet_berries", 12, 2, 6)],
    "machine": [_e("minecraft:redstone", 25, 4, 12), _e("minecraft:repeater", 10, 1, 3), _e("minecraft:observer", 8, 1, 2),
                _e("minecraft:piston", 8, 1, 2), _e("minecraft:copper_ingot", 15, 2, 6), _e("minecraft:iron_ingot", 10, 1, 4)],
    "music": [_e("minecraft:note_block", 15, 1, 3), _e("minecraft:jukebox", 3), _e("minecraft:amethyst_shard", 15, 2, 6),
              _e("minecraft:music_disc_13", 4), _e("minecraft:music_disc_cat", 4), _e("minecraft:music_disc_mall", 3),
              _e("minecraft:music_disc_stal", 3), _e("minecraft:goat_horn", 2)],
    "dream": [_e("minecraft:phantom_membrane", 20, 1, 3), _e("minecraft:white_wool", 15, 2, 6), _e("minecraft:ender_pearl", 10, 1, 2),
              _e("minecraft:cookie", 15, 2, 6), _e("minecraft:pink_petals", 12, 2, 6), _e("minecraft:white_bed", 4)],
    "treasure": [_e("minecraft:gold_ingot", 20, 2, 6), _e("minecraft:emerald", 15, 1, 4), _e("minecraft:diamond", 5, 1, 2),
                 _e("minecraft:golden_apple", 6), _e("minecraft:gold_block", 2), _e("minecraft:raw_gold", 12, 1, 4)],
    "alchemy": [_e("minecraft:nether_wart", 15, 2, 6), _e("minecraft:blaze_powder", 10, 1, 3), _e("minecraft:glowstone_dust", 15, 2, 6),
                _e("minecraft:potion", 8, funcs=[{"function": "minecraft:set_potion", "id": "minecraft:healing"}]),
                _e("minecraft:potion", 6, funcs=[{"function": "minecraft:set_potion", "id": "minecraft:night_vision"}]),
                _e("minecraft:fermented_spider_eye", 8, 1, 2), _e("minecraft:glass_bottle", 12, 2, 5)],
    "deep": [_e("minecraft:echo_shard", 6, 1, 2), _e("minecraft:sculk", 15, 2, 6), _e("minecraft:experience_bottle", 12, 1, 4),
             _e("minecraft:candle", 12, 1, 4), _e("minecraft:amethyst_shard", 10, 2, 5), _e("minecraft:disc_fragment_5", 3)],
    "village": [_e("minecraft:bread", 20, 2, 5), _e("minecraft:emerald", 12, 1, 3), _e("minecraft:iron_ingot", 10, 1, 3),
                _e("minecraft:hay_block", 8), _e("minecraft:carrot", 12, 2, 5), _e("minecraft:lantern", 6, 1, 2)],
    "house": [_e("minecraft:book", 12, 1, 3), _e("minecraft:candle", 12, 1, 4), _e("minecraft:bread", 15, 1, 4),
              _e("minecraft:flower_pot", 8), _e("minecraft:painting", 6), _e("minecraft:clock", 4)],
    "wild": [_e("minecraft:ender_pearl", 12, 1, 2), _e("minecraft:obsidian", 12, 1, 4), _e("minecraft:crying_obsidian", 10, 1, 3),
             _e("minecraft:amethyst_shard", 12, 2, 5), _e("minecraft:golden_apple", 3)],
}


def chest_loot():
    gear = [_e(f"{MOD}:dark_sword", 6), _e(f"{MOD}:dark_axe", 4), _e(f"{MOD}:dark_helmet", 4), _e(f"{MOD}:dark_chestplate", 3),
            _e(f"{MOD}:dark_leggings", 3), _e(f"{MOD}:dark_boots", 4)]
    for t in THEMES:
        pools = [
            {"rolls": {"type": "minecraft:uniform", "min": 3.0, "max": 6.0}, "bonus_rolls": 0.0, "entries": THEME_LOOT[t["id"]]},
            {"rolls": 1.0, "bonus_rolls": 0.0, "entries": [_e(f"{MOD}:dark_shard", 1, 2, 5)]},
            {"rolls": 1.0, "bonus_rolls": 0.0, "entries": gear + [{"type": "minecraft:empty", "weight": 14}]},
        ]
        write_json(f"data/{MOD}/loot_tables/chests/{t['id']}.json", {"type": "minecraft:chest", "pools": pools})
    write_json(f"data/{MOD}/loot_tables/chests/fountain_ruin.json", {"type": "minecraft:chest", "pools": [
        {"rolls": 1.0, "bonus_rolls": 0.0, "entries": [_e(f"{MOD}:knife", 1)],
         "conditions": [{"condition": "minecraft:random_chance", "chance": 0.6}]},
        {"rolls": {"type": "minecraft:uniform", "min": 2.0, "max": 4.0}, "bonus_rolls": 0.0, "entries": [
            _e(f"{MOD}:dark_shard", 10, 1, 2), _e("minecraft:crying_obsidian", 10, 1, 2), _e("minecraft:ender_pearl", 6),
            _e(f"{MOD}:pencil", 5), _e("minecraft:candle", 8, 1, 3), _e("minecraft:paper", 8, 1, 4), _e("minecraft:amethyst_shard", 8, 1, 3)]},
    ]})


# -------------------------------------------------------------------- recipes

def recipes():
    def shaped(name, pattern, key, result, count=1, category="misc"):
        write_json(f"data/{MOD}/recipes/{name}.json", {
            "type": "minecraft:crafting_shaped", "category": category, "pattern": pattern,
            "key": {k: v for k, v in key.items()}, "result": {"item": result, "count": count}})

    def shapeless(name, ingredients, result, count=1, category="misc"):
        write_json(f"data/{MOD}/recipes/{name}.json", {
            "type": "minecraft:crafting_shapeless", "category": category, "ingredients": ingredients,
            "result": {"item": result, "count": count}})

    I = lambda i: {"item": i}
    T = lambda t: {"tag": t}
    shaped("knife", ["I", "S"], {"I": I("minecraft:iron_ingot"), "S": I("minecraft:stick")}, f"{MOD}:knife", category="equipment")
    shaped("dark_fountain", ["CBC", "BEB", "CBC"], {"C": I("minecraft:crying_obsidian"), "B": I("minecraft:blackstone"),
                                                    "E": I("minecraft:ender_eye")}, f"{MOD}:dark_fountain")
    shaped("dark_mantle", ["S S", "SPS", "SSS"], {"S": I(f"{MOD}:dark_shard"), "P": I("minecraft:phantom_membrane")},
           f"{MOD}:dark_mantle", category="equipment")
    shapeless("pencil", [I("minecraft:stick"), T("minecraft:coals")], f"{MOD}:pencil", category="equipment")
    shaped("ruler", ["SSS"], {"S": T("minecraft:wooden_slabs")}, f"{MOD}:ruler", category="equipment")
    shaped("cap", ["WWW", "W W"], {"W": T("minecraft:wool")}, f"{MOD}:cap", category="equipment")
    shaped("sweater", ["W W", "WWW", "WWW"], {"W": T("minecraft:wool")}, f"{MOD}:sweater", category="equipment")
    shaped("jeans", ["WWW", "W W", "W W"], {"W": I("minecraft:blue_wool")}, f"{MOD}:jeans", category="equipment")
    shaped("sneakers", ["W W", "L L"], {"W": I("minecraft:white_wool"), "L": I("minecraft:leather")}, f"{MOD}:sneakers", category="equipment")


def tags():
    write_json("data/minecraft/tags/blocks/mineable/pickaxe.json", {"replace": False, "values": [f"{MOD}:dark_fountain"]})
    write_json("data/minecraft/tags/blocks/needs_diamond_tool.json", {"replace": False, "values": [f"{MOD}:dark_fountain"]})


def worldgen():
    write_json(f"data/{MOD}/worldgen/configured_feature/fountain_ruin.json", {"type": f"{MOD}:fountain_ruin", "config": {}})
    write_json(f"data/{MOD}/worldgen/placed_feature/fountain_ruin.json", {
        "feature": f"{MOD}:fountain_ruin",
        "placement": [
            {"type": "minecraft:rarity_filter", "chance": 320},
            {"type": "minecraft:in_square"},
            {"type": "minecraft:heightmap", "heightmap": "WORLD_SURFACE_WG"},
            {"type": "minecraft:biome"},
        ]})


# ---------------------------------------------------------------- item models

HANDHELD = {"knife", "knight_blade", "dark_sword", "pencil", "ruler", "dark_axe"}


def item_models():
    for name in ITEM_SPRITES:
        parent = "minecraft:item/handheld" if name in HANDHELD else "minecraft:item/generated"
        write_json(f"assets/{MOD}/models/item/{name}.json", {"parent": parent, "textures": {"layer0": f"{MOD}:item/{name}"}})
    for eid in ["dark_knight", "titan"] + [m["id"] for m in MOBS]:
        write_json(f"assets/{MOD}/models/item/{eid}_spawn_egg.json", {"parent": "minecraft:item/template_spawn_egg"})


# ----------------------------------------------------------------------- lang

def lang():
    ru = {
        "itemGroup.darkfountains": "Тёмные фонтаны",
        "block.darkfountains.dark_fountain": "Тёмный фонтан",
        "item.darkfountains.knife": "Нож",
        "item.darkfountains.knight_blade": "Клинок сумрачного рыцаря",
        "item.darkfountains.dark_mantle": "Тёмная мантия",
        "item.darkfountains.light_spark": "Искра света",
        "item.darkfountains.dark_shard": "Тёмный осколок",
        "item.darkfountains.pencil": "Карандаш",
        "item.darkfountains.ruler": "Линейка",
        "item.darkfountains.cap": "Кепка",
        "item.darkfountains.sweater": "Свитер",
        "item.darkfountains.jeans": "Джинсы",
        "item.darkfountains.sneakers": "Кеды",
        "item.darkfountains.dark_sword": "Тёмный меч",
        "item.darkfountains.dark_axe": "Тёмная секира",
        "item.darkfountains.dark_helmet": "Тёмный шлем",
        "item.darkfountains.dark_chestplate": "Тёмный нагрудник",
        "item.darkfountains.dark_leggings": "Тёмные поножи",
        "item.darkfountains.dark_boots": "Тёмные сапоги",
        "item.darkfountains.bolt_dark": "Сгусток тьмы",
        "item.darkfountains.bolt_ink": "Чернильная капля",
        "item.darkfountains.bolt_ember": "Уголёк",
        "item.darkfountains.bolt_note": "Злая нота",
        "item.darkfountains.bolt_star": "Сонная звезда",
        "item.darkfountains.bolt_spore": "Споры",
        "item.darkfountains.bolt_gear": "Шестерёнка",
        "item.darkfountains.bolt_bubble": "Пузырь зелья",
        "entity.darkfountains.dark_knight": "Сумрачный рыцарь",
        "entity.darkfountains.titan": "Титан",
        "entity.darkfountains.dark_bolt": "Тёмный снаряд",
        "item.darkfountains.dark_knight_spawn_egg": "Яйцо призыва: Сумрачный рыцарь",
        "item.darkfountains.titan_spawn_egg": "Яйцо призыва: Титан",
        "entity.darkfountains.guardian": "Страж: %s",
        "tooltip.darkfountains.knife": "ПКМ по тёмному фонтану — открыть. Shift+ПКМ — закрыть.",
        "tooltip.darkfountains.knight_blade": "Тоже открывает и закрывает тёмные фонтаны.",
        "tooltip.darkfountains.dark_mantle": "Удары тьмы проходят вдвое слабее.",
        "tooltip.darkfountains.dark_mantle2": "Защищает от «Тьмы». Не меняется в тёмных мирах.",
        "tooltip.darkfountains.light_spark": "Соберите %s и нажмите ПКМ рядом с титаном,",
        "tooltip.darkfountains.light_spark2": "чтобы изгнать его покров тьмы.",
        "tooltip.darkfountains.dark_shard": "Осколок тёмного мира. Из него шьют мантию.",
        "tooltip.darkfountains.real_form": "В реальном мире: %s",
        "tooltip.darkfountains.dark_form": "В тёмном мире: %s",
        "tooltip.darkfountains.dark_gear": "Снаряжение тёмного мира",
        "message.darkfountains.fountain_opened": "Тёмный фонтан открыт...",
        "message.darkfountains.fountain_closed": "Тёмный фонтан закрыт.",
        "message.darkfountains.cannot_close_here": "Этот фонтан отсюда не закрыть.",
        "message.darkfountains.dimension_missing": "Тёмный мир не найден. Создайте новый мир (измерения добавляются датапаком мода).",
        "message.darkfountains.entered_sub": "%s",
        "message.darkfountains.returned": "Вы вернулись в реальный мир.",
        "message.darkfountains.knight_opened": "Сумрачный рыцарь открыл тёмный фонтан!",
        "message.darkfountains.knight_appears": "Что-то древнее бродит поблизости...",
        "message.darkfountains.knight_glimpse": "На миг вы замечаете силуэт рыцаря...",
        "message.darkfountains.knight_vanished": "Тень растворилась, прежде чем вы приблизились.",
        "message.darkfountains.knight_revealed": "Сумрачный рыцарь выходит из тени!",
        "message.darkfountains.knight_fled": "Раненый рыцарь ускользает во тьму...",
        "message.darkfountains.knight_defeated": "Сумрачный рыцарь повержен!",
        "message.darkfountains.random_fountain": "Вы чувствуете холод... где-то открылся тёмный фонтан.",
        "message.darkfountains.prophecy_warning": "Земля дрожит. Кто-то оставил тёмные фонтаны открытыми...",
        "message.darkfountains.prophecy_titans": "Пророчество сбывается! Титаны поднимаются из тьмы!",
        "message.darkfountains.prophecy_over": "Дрожь земли стихает. Пророчество отложено.",
        "message.darkfountains.titan_rises": "Титан поднимается из-под земли!",
        "message.darkfountains.titan_veil": "Удар вязнет в покрове тьмы. Нужен свет!",
        "message.darkfountains.banish": "Свет изгоняет покров титана!",
        "message.darkfountains.banish_need": "Нужно %s искр света.",
        "message.darkfountains.banish_no_titan": "Рядом нет титана.",
        "message.darkfountains.veil_returns": "Покров тьмы снова окутывает титана.",
        "message.darkfountains.dark_stats": "Сила тьмы: +%s ❤ здоровья, +%s урона",
        "message.darkfountains.items_dark": "Ваше снаряжение приняло облик тёмного мира.",
        "message.darkfountains.items_real": "Вещи вернули свой обычный облик.",
        "bossbar.darkfountains.knight": "Сумрачный рыцарь",
        "bossbar.darkfountains.titan_veiled": "Титан — под покровом тьмы",
        "bossbar.darkfountains.titan_exposed": "Титан — покров изгнан!",
        "command.darkfountains.status": "Открытых фонтанов: %s, стадия пророчества: %s из 2",
        "command.darkfountains.locate_none": "Открытых фонтанов в этом мире нет.",
        "command.darkfountains.locate_entry": "Фонтан: %s %s %s (в %s блоках)",
        "command.darkfountains.detect": "Здесь фонтан открыл бы: %s (%s)",
        "command.darkfountains.detect_scores": "Найдено: %s",
        "command.darkfountains.leave_not_dark": "Вы не в тёмном мире.",
        "command.darkfountains.visit_unknown": "Нет такой темы: %s",
    }
    en = {
        "itemGroup.darkfountains": "Dark Fountains",
        "block.darkfountains.dark_fountain": "Dark Fountain",
        "item.darkfountains.knife": "Knife",
        "item.darkfountains.knight_blade": "Dusk Knight's Blade",
        "item.darkfountains.dark_mantle": "Dark Mantle",
        "item.darkfountains.light_spark": "Spark of Light",
        "item.darkfountains.dark_shard": "Dark Shard",
        "item.darkfountains.pencil": "Pencil",
        "item.darkfountains.ruler": "Ruler",
        "item.darkfountains.cap": "Cap",
        "item.darkfountains.sweater": "Sweater",
        "item.darkfountains.jeans": "Jeans",
        "item.darkfountains.sneakers": "Sneakers",
        "item.darkfountains.dark_sword": "Dark Sword",
        "item.darkfountains.dark_axe": "Dark Axe",
        "item.darkfountains.dark_helmet": "Dark Helmet",
        "item.darkfountains.dark_chestplate": "Dark Chestplate",
        "item.darkfountains.dark_leggings": "Dark Leggings",
        "item.darkfountains.dark_boots": "Dark Boots",
        "item.darkfountains.bolt_dark": "Dark Bolt",
        "item.darkfountains.bolt_ink": "Ink Drop",
        "item.darkfountains.bolt_ember": "Ember",
        "item.darkfountains.bolt_note": "Sour Note",
        "item.darkfountains.bolt_star": "Sleepy Star",
        "item.darkfountains.bolt_spore": "Spores",
        "item.darkfountains.bolt_gear": "Cog",
        "item.darkfountains.bolt_bubble": "Potion Bubble",
        "entity.darkfountains.dark_knight": "Dusk Knight",
        "entity.darkfountains.titan": "Titan",
        "entity.darkfountains.dark_bolt": "Dark Bolt",
        "item.darkfountains.dark_knight_spawn_egg": "Dusk Knight Spawn Egg",
        "item.darkfountains.titan_spawn_egg": "Titan Spawn Egg",
        "entity.darkfountains.guardian": "Guardian: %s",
        "tooltip.darkfountains.knife": "Use on a dark fountain to open it. Sneak + use to close it.",
        "tooltip.darkfountains.knight_blade": "Also opens and closes dark fountains.",
        "tooltip.darkfountains.dark_mantle": "Attacks of darkness deal half damage.",
        "tooltip.darkfountains.dark_mantle2": "Protects from Darkness. Does not change in dark worlds.",
        "tooltip.darkfountains.light_spark": "Gather %s and use them next to a titan",
        "tooltip.darkfountains.light_spark2": "to banish its veil of darkness.",
        "tooltip.darkfountains.dark_shard": "A shard of a dark world. Mantles are sewn from it.",
        "tooltip.darkfountains.real_form": "In the real world: %s",
        "tooltip.darkfountains.dark_form": "In a dark world: %s",
        "tooltip.darkfountains.dark_gear": "Dark world gear",
        "message.darkfountains.fountain_opened": "The dark fountain is open...",
        "message.darkfountains.fountain_closed": "The dark fountain is sealed.",
        "message.darkfountains.cannot_close_here": "This fountain cannot be sealed from here.",
        "message.darkfountains.dimension_missing": "The dark world was not found. Create a new world (dimensions come from the mod's datapack).",
        "message.darkfountains.entered_sub": "%s",
        "message.darkfountains.returned": "You are back in the real world.",
        "message.darkfountains.knight_opened": "The Dusk Knight opened a dark fountain!",
        "message.darkfountains.knight_appears": "Something ancient is wandering nearby...",
        "message.darkfountains.knight_glimpse": "For a moment you glimpse a knight's silhouette...",
        "message.darkfountains.knight_vanished": "The shadow dissolved before you got close.",
        "message.darkfountains.knight_revealed": "The Dusk Knight steps out of the shadows!",
        "message.darkfountains.knight_fled": "The wounded knight slips away into the dark...",
        "message.darkfountains.knight_defeated": "The Dusk Knight is defeated!",
        "message.darkfountains.random_fountain": "You feel a chill... a dark fountain has opened somewhere.",
        "message.darkfountains.prophecy_warning": "The ground trembles. Someone left dark fountains open...",
        "message.darkfountains.prophecy_titans": "The prophecy comes true! Titans rise from the dark!",
        "message.darkfountains.prophecy_over": "The trembling fades. The prophecy is postponed.",
        "message.darkfountains.titan_rises": "A titan rises from the ground!",
        "message.darkfountains.titan_veil": "Your blow sinks into the veil of darkness. You need light!",
        "message.darkfountains.banish": "Light banishes the titan's veil!",
        "message.darkfountains.banish_need": "You need %s sparks of light.",
        "message.darkfountains.banish_no_titan": "There is no titan nearby.",
        "message.darkfountains.veil_returns": "The veil of darkness wraps the titan again.",
        "message.darkfountains.dark_stats": "Power of darkness: +%s ❤ health, +%s damage",
        "message.darkfountains.items_dark": "Your gear took the shape of the dark world.",
        "message.darkfountains.items_real": "Your things returned to their usual shape.",
        "bossbar.darkfountains.knight": "Dusk Knight",
        "bossbar.darkfountains.titan_veiled": "Titan - veiled in darkness",
        "bossbar.darkfountains.titan_exposed": "Titan - veil banished!",
        "command.darkfountains.status": "Open fountains: %s, prophecy stage: %s of 2",
        "command.darkfountains.locate_none": "No open fountains in this world.",
        "command.darkfountains.locate_entry": "Fountain: %s %s %s (%s blocks away)",
        "command.darkfountains.detect": "A fountain here would open: %s (%s)",
        "command.darkfountains.detect_scores": "Found: %s",
        "command.darkfountains.leave_not_dark": "You are not in a dark world.",
        "command.darkfountains.visit_unknown": "No such theme: %s",
    }
    for m in MOBS:
        ru[f"entity.darkfountains.{m['id']}"] = m["ru"]
        en[f"entity.darkfountains.{m['id']}"] = m["en"]
        ru[f"item.darkfountains.{m['id']}_spawn_egg"] = f"Яйцо призыва: {m['ru']}"
        en[f"item.darkfountains.{m['id']}_spawn_egg"] = f"{m['en']} Spawn Egg"
    for t in THEMES:
        ru[f"theme.darkfountains.{t['id']}"] = t["ru"]
        en[f"theme.darkfountains.{t['id']}"] = t["en"]
    for pid, (r, e) in PLACES.items():
        ru[f"place.darkfountains.{pid}"] = r
        en[f"place.darkfountains.{pid}"] = e
    write_json(f"assets/{MOD}/lang/ru_ru.json", ru)
    write_json(f"assets/{MOD}/lang/en_us.json", en)
    return ru, en


def write_all():
    dimensions()
    entity_loot()
    chest_loot()
    recipes()
    tags()
    worldgen()
    item_models()
    return lang()
