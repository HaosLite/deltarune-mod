"""JSON-данные: измерения, биомы, лут, рецепты, теги, особенности мира, модели предметов."""
from common import ASSETS, DATA, MOD, write_json

D = f"{DATA}/{MOD}"

# ------------------------------------------------------------------ темы тёмных миров
# id, слои плоского мира (снизу вверх) или None для естественного рельефа, цвета, частицы, звуки
THEMES = {
    "library":  dict(layers=[("bedrock", 1), ("deepslate", 59), ("deepslate_tiles", 4)], sky="#120e26", fog="#2b2350",
                     water="#2a2a6a", particle=("enchant", 0.02), ambient="ambient.soul_sand_valley.loop", music="music.nether.soul_sand_valley"),
    "forge":    dict(layers=[("bedrock", 1), ("blackstone", 59), ("polished_blackstone", 4)], sky="#1a0a08", fog="#3a1a12",
                     water="#5a2a1a", particle=("lava", 0.004), ambient="ambient.basalt_deltas.loop", music="music.nether.basalt_deltas"),
    "garden":   dict(layers=[("bedrock", 1), ("dirt", 60), ("moss_block", 3)], sky="#08160f", fog="#13302a", water="#1a4a3a",
                     grass="#2e5e3a", foliage="#2a4a3a", particle=("spore_blossom_air", 0.02), ambient="ambient.warped_forest.loop",
                     music="music.nether.warped_forest"),
    "machine":  dict(layers=[("bedrock", 1), ("deepslate", 59), ("polished_deepslate", 4)], sky="#061218", fog="#10242e",
                     water="#1a3a4a", particle=("electric_spark", 0.008), ambient="ambient.crimson_forest.loop", music="music.nether.crimson_forest"),
    "music":    dict(layers=[("bedrock", 1), ("deepslate", 59), ("black_concrete", 4)], sky="#14081c", fog="#2e1438",
                     water="#3a1a4a", particle=("note", 0.006), ambient="ambient.nether_wastes.loop", music="music.nether.nether_wastes"),
    "dream":    dict(layers=[("bedrock", 1), ("calcite", 59), ("white_wool", 4)], sky="#1e1530", fog="#3a2a4e", water="#5a4a9a",
                     particle=("cherry_leaves", 0.012), ambient="ambient.underwater.loop", music="music.end"),
    "treasure": dict(layers=[("bedrock", 1), ("blackstone", 59), ("polished_blackstone_bricks", 4)], sky="#1c1606", fog="#3a2e10",
                     water="#4a3a1a", particle=("wax_on", 0.01), ambient="ambient.nether_wastes.loop", music="music.nether.nether_wastes"),
    "alchemy":  dict(layers=[("bedrock", 1), ("packed_mud", 59), ("mud_bricks", 4)], sky="#0e160a", fog="#1e2e14", water="#2a5a1a",
                     particle=("witch", 0.01), ambient="ambient.crimson_forest.loop", music="music.nether.crimson_forest"),
    "deep":     dict(layers=[("bedrock", 1), ("deepslate", 59), ("sculk", 4)], sky="#041014", fog="#0a2228", water="#0a3a4a",
                     particle=("sculk_soul", 0.004), ambient="ambient.soul_sand_valley.loop", music="music.overworld.deep_dark"),
    "village":  dict(layers=[("bedrock", 1), ("dirt", 62), ("grass_block", 1)], sky="#100c18", fog="#241c30", water="#2a2050",
                     grass="#3b2f4a", foliage="#2c2440", particle=("white_ash", 0.02), ambient="ambient.warped_forest.loop",
                     music="music.overworld.old_growth_taiga"),
    "house":    dict(layers=[("bedrock", 1), ("deepslate", 59), ("dark_oak_planks", 4)], sky="#0e0b12", fog="#201a26", water="#2a2440",
                     particle=("ash", 0.02), ambient="ambient.soul_sand_valley.loop", music="music.overworld.grove"),
    "wild":     dict(layers=None, sky="#120a1e", fog="#26183a", water="#2a1e5a", grass="#3a2550", foliage="#2c1e40",
                     particle=("warped_spore", 0.015), ambient="ambient.warped_forest.loop", music="music.overworld.jagged_peaks"),
}


def num(h):
    return int(h.lstrip("#"), 16)


def gen_worlds():
    write_json(f"{D}/dimension_type/dark_flat.json", {
        "ambient_light": 0.12, "bed_works": False, "coordinate_scale": 1.0, "effects": "minecraft:overworld",
        "fixed_time": 18000, "has_ceiling": False, "has_raids": False, "has_skylight": True, "height": 256,
        "infiniburn": "#minecraft:infiniburn_overworld", "logical_height": 256, "min_y": 0,
        "monster_spawn_block_light_limit": 0, "monster_spawn_light_level": 0, "natural": False, "piglin_safe": False,
        "respawn_anchor_works": False, "ultrawarm": False,
    })
    write_json(f"{D}/dimension_type/dark_tall.json", {
        "ambient_light": 0.08, "bed_works": False, "coordinate_scale": 1.0, "effects": "minecraft:overworld",
        "fixed_time": 18000, "has_ceiling": False, "has_raids": False, "has_skylight": True, "height": 384,
        "infiniburn": "#minecraft:infiniburn_overworld", "logical_height": 384, "min_y": -64,
        "monster_spawn_block_light_limit": 0, "monster_spawn_light_level": 0, "natural": True, "piglin_safe": False,
        "respawn_anchor_works": False, "ultrawarm": False,
    })
    for tid, t in THEMES.items():
        effects = {
            "sky_color": num(t["sky"]), "fog_color": num(t["fog"]), "water_color": num(t["water"]),
            "water_fog_color": num(t["sky"]),
            "particle": {"options": {"type": f"minecraft:{t['particle'][0]}"}, "probability": t["particle"][1]},
            "ambient_sound": f"minecraft:{t['ambient']}",
            "mood_sound": {"block_search_extent": 8, "offset": 2.0, "sound": "minecraft:ambient.cave", "tick_delay": 6000},
            "music": {"max_delay": 24000, "min_delay": 12000, "replace_current_music": False, "sound": f"minecraft:{t['music']}"},
        }
        if "grass" in t:
            effects["grass_color"] = num(t["grass"])
            effects["foliage_color"] = num(t["foliage"])
        write_json(f"{D}/worldgen/biome/dark_{tid}.json", {
            "carvers": {}, "downfall": 0.0, "effects": effects, "features": [], "has_precipitation": False,
            "spawn_costs": {},
            "spawners": {g: [] for g in ("ambient", "axolotls", "creature", "misc", "monster", "underground_water_creature",
                                         "water_ambient", "water_creature")},
            "temperature": 0.5,
        })
        biome = f"{MOD}:dark_{tid}"
        if t["layers"] is None:
            dim = {"type": f"{MOD}:dark_tall", "generator": {
                "type": "minecraft:noise", "settings": "minecraft:overworld",
                "biome_source": {"type": "minecraft:fixed", "biome": biome}}}
        else:
            assert sum(h for _, h in t["layers"]) == 64, tid
            dim = {"type": f"{MOD}:dark_flat", "generator": {"type": "minecraft:flat", "settings": {
                "biome": biome, "features": False, "lakes": False,
                "layers": [{"block": f"minecraft:{b}", "height": h} for b, h in t["layers"]],
                "structure_overrides": []}}}
        write_json(f"{D}/dimension/dark_{tid}.json", dim)


# ------------------------------------------------------------------ лут

def item(name, lo=1, hi=1, weight=None, extra=None, chance=None):
    e = {"type": "minecraft:item", "name": name if ":" in name else f"minecraft:{name}"}
    if weight is not None:
        e["weight"] = weight
    funcs = []
    if (lo, hi) != (1, 1):
        funcs.append({"function": "minecraft:set_count", "count": {"type": "minecraft:uniform", "min": float(lo), "max": float(hi)}})
    if extra:
        funcs.extend(extra)
    if funcs:
        e["functions"] = funcs
    if chance is not None:
        e["conditions"] = [{"condition": "minecraft:random_chance", "chance": chance}]
    return e


def pool(entries, rolls=1, rmin=None, rmax=None, conditions=None):
    p = {"rolls": rolls if rmin is None else {"type": "minecraft:uniform", "min": float(rmin), "max": float(rmax)},
         "bonus_rolls": 0.0, "entries": entries}
    if conditions:
        p["conditions"] = conditions
    return p


MOB_LOOT = {
    "bookling": [("paper", 0, 2)],
    "ink_wisp": [("ink_sac", 0, 1)],
    "cinder_smith": [("coal", 0, 2), ("iron_nugget", 0, 3)],
    "ember_sprite": [("blaze_powder", 0, 1)],
    "thornling": [("vine", 0, 2), ("sweet_berries", 0, 2)],
    "sporecap": [("red_mushroom", 0, 1), ("brown_mushroom", 0, 1)],
    "cogwalker": [("iron_nugget", 1, 4), ("redstone", 0, 2)],
    "sparkbug": [("redstone", 0, 2)],
    "drumling": [("leather", 0, 1), ("stick", 0, 2)],
    "note_wraith": [("amethyst_shard", 0, 1)],
    "dreamer": [("phantom_membrane", 0, 1)],
    "mimic": [("gold_nugget", 2, 6)],
    "cauldron_crawler": [("glowstone_dust", 0, 2), ("glass_bottle", 0, 1)],
    "sculk_crawler": [("sculk", 0, 1)],
    "echo_shade": [],
    "hollow_villager": [("bread", 0, 1)],
    "shadow_hound": [("bone", 0, 2)],
    "titanling": [],
}


def gen_loot():
    write_json(f"{D}/loot_tables/blocks/dark_fountain.json", {"type": "minecraft:block", "pools": [
        pool([item(f"{MOD}:dark_fountain")], conditions=[{"condition": "minecraft:survives_explosion"}])]})
    shard = f"{MOD}:dark_shard"
    for mob, drops in MOB_LOOT.items():
        pools = [pool([item(d, lo, hi)]) for d, lo, hi in drops]
        if mob == "titanling":
            pools.append(pool([item(f"{MOD}:light_spark", 1, 2)]))
            pools.append(pool([item(shard)], conditions=[{"condition": "minecraft:random_chance", "chance": 0.2}]))
        else:
            pools.append(pool([item(shard)], conditions=[{"condition": "minecraft:killed_by_player"},
                                                        {"condition": "minecraft:random_chance", "chance": 0.35}]))
        if mob == "mimic":
            pools.append(pool([item("emerald")], conditions=[{"condition": "minecraft:random_chance", "chance": 0.15}]))
        if mob == "echo_shade":
            pools.append(pool([item("echo_shard")], conditions=[{"condition": "minecraft:random_chance", "chance": 0.15}]))
        if mob == "hollow_villager":
            pools.append(pool([item("emerald")], conditions=[{"condition": "minecraft:random_chance", "chance": 0.1}]))
        write_json(f"{D}/loot_tables/entities/{mob}.json", {"type": "minecraft:entity", "pools": pools})
    write_json(f"{D}/loot_tables/entities/dark_knight.json", {"type": "minecraft:entity", "pools": [
        pool([item(f"{MOD}:dusk_blade")]),
        pool([item(shard, 3, 6)]),
        pool([item(f"{MOD}:light_spark", 1, 2)]),
    ]})
    write_json(f"{D}/loot_tables/entities/titan.json", {"type": "minecraft:entity", "pools": [
        pool([item(shard, 6, 12)]),
        pool([item(f"{MOD}:light_spark", 2, 4)]),
        pool([item("nether_star")], conditions=[{"condition": "minecraft:random_chance", "chance": 0.25}]),
    ]})

    dark_goods = pool([
        item(f"{MOD}:dark_candy", 1, 3, weight=20),
        item(f"{MOD}:light_scroll", 1, 2, weight=15),
        item(f"{MOD}:dark_staff", weight=10),
        item(f"{MOD}:shadow_blade", weight=6),
    ], rmin=1, rmax=2)
    shards = pool([item(shard, 2, 5)])
    ench = [{"function": "minecraft:enchant_randomly"}]
    theme_loot = {
        "library": [item("book", 1, 3, 10), item("book", weight=4, extra=ench), item("experience_bottle", 1, 3, 6),
                    item("paper", 2, 6, 8), item("ink_sac", 1, 2, 5)],
        "forge": [item("iron_ingot", 1, 4, 10), item("gold_ingot", 1, 3, 6), item("coal", 2, 6, 10), item("netherite_scrap", weight=1),
                  item("iron_block", weight=1)],
        "garden": [item("wheat_seeds", 2, 6, 8), item("bone_meal", 2, 6, 10), item("golden_carrot", 1, 3, 5), item("glow_berries", 2, 5, 6),
                   item("flowering_azalea", 1, 2, 4), item("pumpkin_seeds", 1, 3, 4)],
        "machine": [item("redstone", 3, 8, 10), item("repeater", 1, 2, 5), item("observer", weight=3), item("piston", 1, 2, 4),
                    item("iron_ingot", 1, 3, 6), item("copper_ingot", 2, 6, 6)],
        "music": [item("jukebox", weight=2), item("note_block", 1, 3, 6), item("amethyst_shard", 2, 5, 8), item("music_disc_cat", weight=1),
                  item("music_disc_blocks", weight=1), item("music_disc_chirp", weight=1), item("music_disc_far", weight=1),
                  item("music_disc_mall", weight=1)],
        "dream": [item("phantom_membrane", 1, 3, 8), item("white_wool", 2, 6, 8), item("ender_pearl", 1, 2, 5), item("feather", 2, 5, 6),
                  item("glowstone_dust", 2, 5, 5)],
        "treasure": [item("gold_ingot", 2, 6, 10), item("emerald", 1, 4, 8), item("diamond", 1, 2, 3), item("golden_apple", weight=3),
                     item("gold_block", weight=1), item("enchanted_golden_apple", weight=1)],
        "alchemy": [item("nether_wart", 2, 5, 8), item("blaze_powder", 1, 3, 6), item("glowstone_dust", 2, 5, 8), item("redstone", 2, 5, 5),
                    item("potion", weight=4, extra=[{"function": "minecraft:set_potion", "id": "minecraft:healing"}]),
                    item("potion", weight=3, extra=[{"function": "minecraft:set_potion", "id": "minecraft:regeneration"}]),
                    item("fermented_spider_eye", 1, 2, 4)],
        "deep": [item("echo_shard", 1, 2, 5), item("sculk", 2, 6, 8), item("experience_bottle", 2, 4, 6), item("candle", 1, 3, 5),
                 item("disc_fragment_5", weight=2)],
        "village": [item("bread", 2, 5, 10), item("emerald", 1, 3, 6), item("iron_ingot", 1, 3, 5), item("carrot", 2, 5, 6),
                    item("saddle", weight=2), item("name_tag", weight=1)],
        "house": [item("book", 1, 2, 6), item("candle", 1, 3, 6), item("bread", 1, 3, 6), item("cookie", 2, 6, 6), item("clock", weight=2),
                  item("painting", weight=3)],
        "wild": [item("ender_pearl", 1, 2, 6), item("obsidian", 1, 3, 6), item("crying_obsidian", 1, 3, 6), item("arrow", 4, 12, 8),
                 item("gold_nugget", 3, 9, 6), item("golden_apple", weight=2)],
    }
    for tid, entries in theme_loot.items():
        write_json(f"{D}/loot_tables/chests/{tid}.json", {"type": "minecraft:chest", "pools": [
            shards, dark_goods, pool(entries, rmin=2, rmax=4)]})
    write_json(f"{D}/loot_tables/chests/fountain_ruin.json", {"type": "minecraft:chest", "pools": [
        pool([item(f"{MOD}:knife")], conditions=[{"condition": "minecraft:random_chance", "chance": 0.6}]),
        pool([item(shard, 1, 3, 10), item(f"{MOD}:candy", 1, 3, 10), item(f"{MOD}:pencil", weight=6), item("paper", 2, 5, 8),
              item("book", weight=5)], rmin=2, rmax=4),
    ]})


# ------------------------------------------------------------------ рецепты, теги, мир

def gen_recipes_tags_world():
    r = f"{D}/recipes"
    write_json(f"{r}/knife.json", {"type": "minecraft:crafting_shaped", "category": "equipment", "pattern": ["I", "S"],
                                   "key": {"I": {"item": "minecraft:iron_ingot"}, "S": {"item": "minecraft:stick"}},
                                   "result": {"item": f"{MOD}:knife", "count": 1}})
    write_json(f"{r}/dark_fountain.json", {"type": "minecraft:crafting_shaped", "category": "misc",
                                           "pattern": ["CBC", "BEB", "CBC"],
                                           "key": {"C": {"item": "minecraft:crying_obsidian"}, "B": {"item": "minecraft:blackstone"},
                                                   "E": {"item": "minecraft:ender_eye"}},
                                           "result": {"item": f"{MOD}:dark_fountain", "count": 1}})
    write_json(f"{r}/dark_mantle.json", {"type": "minecraft:crafting_shaped", "category": "equipment",
                                         "pattern": ["S S", "SPS", "SSS"],
                                         "key": {"S": {"item": f"{MOD}:dark_shard"}, "P": {"item": "minecraft:phantom_membrane"}},
                                         "result": {"item": f"{MOD}:dark_mantle", "count": 1}})
    write_json(f"{r}/candy.json", {"type": "minecraft:crafting_shapeless", "category": "misc",
                                   "ingredients": [{"item": "minecraft:sugar"}, {"item": "minecraft:sweet_berries"}],
                                   "result": {"item": f"{MOD}:candy", "count": 2}})
    write_json(f"{r}/pencil.json", {"type": "minecraft:crafting_shapeless", "category": "misc",
                                    "ingredients": [{"item": "minecraft:stick"}, [{"item": "minecraft:coal"}, {"item": "minecraft:charcoal"}]],
                                    "result": {"item": f"{MOD}:pencil", "count": 1}})
    write_json(f"{DATA}/minecraft/tags/blocks/mineable/pickaxe.json", {"replace": False, "values": [f"{MOD}:dark_fountain"]})
    write_json(f"{DATA}/minecraft/tags/blocks/needs_iron_tool.json", {"replace": False, "values": [f"{MOD}:dark_fountain"]})
    write_json(f"{D}/worldgen/configured_feature/fountain_ruin.json", {"type": f"{MOD}:fountain_ruin", "config": {}})
    write_json(f"{D}/worldgen/placed_feature/fountain_ruin.json", {"feature": f"{MOD}:fountain_ruin", "placement": [
        {"type": "minecraft:rarity_filter", "chance": 320},
        {"type": "minecraft:in_square"},
        {"type": "minecraft:heightmap", "heightmap": "WORLD_SURFACE_WG"},
        {"type": "minecraft:biome"},
    ]})


# ------------------------------------------------------------------ модели предметов

HANDHELD = ["knife", "dusk_blade", "pencil", "shadow_blade", "dark_staff", "dark_sword", "dark_axe"]
GENERATED = ["dark_mantle", "light_spark", "dark_shard", "candy", "dark_candy", "light_scroll", "dark_helmet", "dark_chestplate",
             "dark_leggings", "dark_boots", "dark_bolt", "ink_bolt", "ember_bolt", "note_bolt", "star_bolt", "spore_bolt", "bubble_bolt"]
EGGS = ["bookling", "ink_wisp", "cinder_smith", "ember_sprite", "thornling", "sporecap", "cogwalker", "sparkbug", "drumling",
        "note_wraith", "dreamer", "mimic", "cauldron_crawler", "sculk_crawler", "echo_shade", "hollow_villager", "shadow_hound",
        "titanling", "dark_knight", "titan"]


def gen_item_models():
    for n in HANDHELD:
        write_json(f"{ASSETS}/models/item/{n}.json", {"parent": "minecraft:item/handheld", "textures": {"layer0": f"{MOD}:item/{n}"}})
    for n in GENERATED:
        write_json(f"{ASSETS}/models/item/{n}.json", {"parent": "minecraft:item/generated", "textures": {"layer0": f"{MOD}:item/{n}"}})
    for n in EGGS:
        write_json(f"{ASSETS}/models/item/{n}_spawn_egg.json", {"parent": "minecraft:item/template_spawn_egg"})


def build():
    gen_worlds()
    gen_loot()
    gen_recipes_tags_world()
    gen_item_models()
