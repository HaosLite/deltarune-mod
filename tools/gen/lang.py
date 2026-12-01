"""Тексты мода на русском и английском."""
from common import ASSETS, write_json

M = "darkfountains"

MOBS = {
    "bookling": ("Книжник", "Bookling"),
    "ink_wisp": ("Чернильный дух", "Ink Wisp"),
    "cinder_smith": ("Угольный подмастерье", "Cinder Smith"),
    "ember_sprite": ("Искряк", "Ember Sprite"),
    "thornling": ("Терновник", "Thornling"),
    "sporecap": ("Споровик", "Sporecap"),
    "cogwalker": ("Шестерёнщик", "Cogwalker"),
    "sparkbug": ("Искрожук", "Sparkbug"),
    "drumling": ("Барабанщик", "Drumling"),
    "note_wraith": ("Нотный дух", "Note Wraith"),
    "dreamer": ("Дремотник", "Dreamer"),
    "mimic": ("Мимик", "Mimic"),
    "cauldron_crawler": ("Котельник", "Cauldron Crawler"),
    "sculk_crawler": ("Скалковый ползун", "Sculk Crawler"),
    "echo_shade": ("Эхо-тень", "Echo Shade"),
    "hollow_villager": ("Тень жителя", "Hollow Villager"),
    "shadow_hound": ("Тенепёс", "Shadow Hound"),
    "titanling": ("Порождение титана", "Titanling"),
    "dark_knight": ("Сумрачный рыцарь", "Dusk Knight"),
    "titan": ("Титан", "Titan"),
}

THEMES = {
    "library": ("тёмная библиотека", "dark library"),
    "forge": ("тёмная кузня", "dark forge"),
    "garden": ("тёмный сад", "dark garden"),
    "machine": ("тёмный механизм", "dark machine"),
    "music": ("тёмная сцена", "dark stage"),
    "dream": ("мир снов", "dream world"),
    "treasure": ("сокровищница", "treasury"),
    "alchemy": ("тёмная алхимия", "dark alchemy"),
    "deep": ("тёмная глубина", "dark depths"),
    "village": ("тёмная деревня", "dark village"),
    "house": ("тёмный дом", "dark house"),
    "wild": ("тёмные земли", "dark lands"),
}

PLACES = {
    "house": ("помещение", "indoors"),
    "village": ("деревня", "village"),
    "city": ("древний город", "ancient city"),
    "wild": ("открытая местность", "outdoors"),
}

ITEMS = {
    "knife": ("Нож", "Knife"),
    "dusk_blade": ("Клинок Сумрачного рыцаря", "Dusk Knight's Blade"),
    "dark_mantle": ("Тёмная мантия", "Dark Mantle"),
    "light_spark": ("Искра света", "Light Spark"),
    "dark_shard": ("Осколок тьмы", "Dark Shard"),
    "pencil": ("Карандаш", "Pencil"),
    "shadow_blade": ("Теневой клинок", "Shadow Blade"),
    "candy": ("Конфета", "Candy"),
    "dark_candy": ("Тёмная конфета", "Dark Candy"),
    "dark_staff": ("Тёмный посох", "Dark Staff"),
    "light_scroll": ("Свиток света", "Light Scroll"),
    "dark_sword": ("Тёмный меч", "Dark Sword"),
    "dark_axe": ("Тёмная секира", "Dark Axe"),
    "dark_helmet": ("Тёмный шлем", "Dark Helmet"),
    "dark_chestplate": ("Тёмный нагрудник", "Dark Chestplate"),
    "dark_leggings": ("Тёмные поножи", "Dark Leggings"),
    "dark_boots": ("Тёмные сапоги", "Dark Boots"),
    "dark_bolt": ("Тёмный снаряд", "Dark Bolt"),
    "ink_bolt": ("Чернильный сгусток", "Ink Blob"),
    "ember_bolt": ("Огненный сгусток", "Ember Bolt"),
    "note_bolt": ("Нота", "Note Bolt"),
    "star_bolt": ("Звёздный клинок", "Star Bolt"),
    "spore_bolt": ("Споры", "Spore Bolt"),
    "bubble_bolt": ("Пузырь зелья", "Potion Bubble"),
}

WRAPPED = {
    "dark_sword": ("Тёмный меч (%s)", "Dark Sword (%s)"),
    "dark_axe": ("Тёмная секира (%s)", "Dark Axe (%s)"),
    "dark_helmet": ("Тёмный шлем (%s)", "Dark Helmet (%s)"),
    "dark_chestplate": ("Тёмный нагрудник (%s)", "Dark Chestplate (%s)"),
    "dark_leggings": ("Тёмные поножи (%s)", "Dark Leggings (%s)"),
    "dark_boots": ("Тёмные сапоги (%s)", "Dark Boots (%s)"),
}

TOOLTIPS = {
    "knife": (["ПКМ по закрытому фонтану — открыть.", "Shift + ПКМ по открытому — закрыть."],
              ["Right-click a sealed fountain to open it.", "Sneak + right-click an open one to seal it."]),
    "dusk_blade": (["Клинок, снятый с Сумрачного рыцаря.", "Открывает и закрывает фонтаны, как нож."],
                   ["Taken from the Dusk Knight.", "Opens and seals fountains like a knife."]),
    "dark_mantle": (["Соткана из теней: урон от тёмных существ вдвое меньше.", "Защищает от эффекта «Тьма». Не меняется между мирами."],
                    ["Woven from shadow: half damage from dark creatures.", "Protects from Darkness. Keeps its form in every world."]),
    "light_spark": (["Свет, выбитый из титана.", "Наберите 5 и нажмите ПКМ рядом с титаном,", "чтобы сорвать с него покров тьмы."],
                    ["Light knocked out of a titan.", "Hold 5 and right-click near a titan", "to tear away its veil of darkness."]),
    "dark_shard": (["Застывшая тьма. Нужна для тёмной мантии."], ["Frozen darkness. Used for the Dark Mantle."]),
    "pencil": (["Самый обычный карандаш.", "В тёмном мире станет Теневым клинком."],
               ["Just an ordinary pencil.", "Becomes a Shadow Blade in a dark world."]),
    "shadow_blade": (["Оружие тёмного мира.", "В реальном мире станет карандашом."],
                     ["A dark world weapon.", "Turns back into a pencil in reality."]),
    "candy": (["Сладкая конфета.", "В тёмном мире станет Тёмной конфетой."],
              ["A sweet candy.", "Becomes a Dark Candy in a dark world."]),
    "dark_candy": (["Мгновенно лечит 4 сердца.", "В реальном мире станет обычной конфетой."],
                   ["Instantly heals 4 hearts.", "Turns back into a candy in reality."]),
    "dark_staff": (["ПКМ — выпустить тёмный снаряд.", "В реальном мире станет палкой."],
                   ["Right-click to fire a dark bolt.", "Turns back into a stick in reality."]),
    "light_scroll": (["ПКМ — исцелить себя и союзников рядом (3 сердца).", "В реальном мире станет бумагой."],
                     ["Right-click to heal yourself and nearby allies (3 hearts).", "Turns back into paper in reality."]),
    "wrapped": (["Тёмный облик предмета.", "В реальном мире вернётся прежним."],
                ["The dark form of an item.", "Returns to normal in reality."]),
    "turns_dark": (["В тёмном мире изменит облик."], ["Changes its form in a dark world."]),
    "stick": (["В тёмном мире станет Тёмным посохом."], ["Becomes a Dark Staff in a dark world."]),
    "paper": (["В тёмном мире станет Свитком света."], ["Becomes a Light Scroll in a dark world."]),
}

MESSAGES = {
    "fountain_opened": ("Тёмный фонтан открыт...", "The dark fountain is open..."),
    "fountain_closed": ("Тёмный фонтан запечатан.", "The dark fountain is sealed."),
    "cannot_close_here": ("Этот фонтан отсюда не закрыть.", "This fountain can't be sealed from here."),
    "dimension_missing": ("Тёмный мир не найден. Перезайдите в мир или создайте новый.", "The dark world is missing. Rejoin or create a new world."),
    "entered": ("Вы погрузились во тьму: %s", "You sink into the dark: %s"),
    "returned": ("Вы вернулись в реальный мир.", "You are back in the real world."),
    "transform_dark": ("Ваши вещи и тело меняют облик...", "Your gear and body change their form..."),
    "transform_real": ("Тьма отступает — вещи снова обычные.", "The darkness fades — your things are ordinary again."),
    "knight_opened": ("Сумрачный рыцарь открыл тёмный фонтан!", "The Dusk Knight opened a dark fountain!"),
    "knight_appears": ("Где-то рядом бродит что-то древнее...", "Something ancient is wandering nearby..."),
    "knight_glimpse": ("Вам показалось, что из темноты кто-то смотрит...", "You feel something watching from the dark..."),
    "knight_vanish": ("Тень ускользнула.", "The shadow slipped away."),
    "knight_reveal": ("Сумрачный рыцарь выходит из тени!", "The Dusk Knight steps out of the shadows!"),
    "knight_escape": ("Раненый рыцарь растворился во тьме...", "The wounded knight melted into the dark..."),
    "knight_defeated": ("%s победил Сумрачного рыцаря!", "%s defeated the Dusk Knight!"),
    "random_fountain": ("Вы чувствуете холод... где-то открылся тёмный фонтан.", "You feel a chill... a dark fountain opened somewhere."),
    "prophecy_warning": ("Земля дрожит. Кто-то оставил тёмные фонтаны открытыми...", "The ground trembles. Someone left dark fountains open..."),
    "prophecy_titans": ("Пророчество сбывается! Из тьмы поднимаются титаны!", "The prophecy comes true! Titans rise from the dark!"),
    "prophecy_over": ("Дрожь стихает. Пророчество отступило.", "The trembling fades. The prophecy recedes."),
    "titan_rises": ("Титан поднимается из-под земли!", "A titan rises from the ground!"),
    "titan_banished": ("Свет срывает с титана покров! Бейте сейчас!", "Light tears away the titan's veil! Strike now!"),
    "titan_veiled": ("Титан снова укрылся тьмой.", "The titan hides in darkness again."),
    "need_sparks": ("Нужно 5 искр света.", "You need 5 light sparks."),
    "no_titan": ("Рядом нет титана.", "There is no titan nearby."),
    "scroll_heal": ("Свет исцеляет вас.", "The light heals you."),
    "guardian": ("Страж: %s", "Guardian: %s"),
    "needs_knife": ("Фонтан запечатан. Откройте его ножом.", "The fountain is sealed. Open it with a knife."),
    "exit_hint": ("Чтобы вернуться, нажмите ПКМ по фонтану рядом с вами.", "Right-click the fountain next to you to return."),
}

COMMANDS = {
    "status": ("Открытых фонтанов: %s, стадия пророчества: %s из 2", "Open fountains: %s, prophecy stage: %s of 2"),
    "locate_none": ("Открытых фонтанов нет.", "There are no open fountains."),
    "locate_entry": ("Фонтан: %s %s %s (в %s блоках)", "Fountain: %s %s %s (%s blocks away)"),
    "detect": ("Здесь фонтан откроет: %s (место: %s)", "A fountain here would open: %s (place: %s)"),
    "not_dark": ("Вы не в тёмном мире.", "You are not in a dark world."),
    "unknown_theme": ("Неизвестная тема: %s", "Unknown theme: %s"),
    "spawned": ("Призван: %s", "Summoned: %s"),
    "placed": ("Открыт тёмный фонтан: %s %s %s", "Opened a dark fountain at %s %s %s"),
}


def build():
    ru, en = {}, {}
    ru[f"block.{M}.dark_fountain"], en[f"block.{M}.dark_fountain"] = "Тёмный фонтан", "Dark Fountain"
    ru[f"itemGroup.{M}.main"], en[f"itemGroup.{M}.main"] = "Тёмные фонтаны", "Dark Fountains"
    for k, (r, e) in ITEMS.items():
        ru[f"item.{M}.{k}"], en[f"item.{M}.{k}"] = r, e
    for k, (r, e) in WRAPPED.items():
        ru[f"item.{M}.{k}.of"], en[f"item.{M}.{k}.of"] = r, e
    for k, (r, e) in MOBS.items():
        ru[f"entity.{M}.{k}"], en[f"entity.{M}.{k}"] = r, e
        ru[f"item.{M}.{k}_spawn_egg"] = f"Яйцо призыва: {r}"
        en[f"item.{M}.{k}_spawn_egg"] = f"{e} Spawn Egg"
    ru[f"entity.{M}.dark_bolt"], en[f"entity.{M}.dark_bolt"] = "Тёмный снаряд", "Dark Bolt"
    for k, (r, e) in THEMES.items():
        ru[f"theme.{M}.{k}"], en[f"theme.{M}.{k}"] = r, e
    for k, (r, e) in PLACES.items():
        ru[f"place.{M}.{k}"], en[f"place.{M}.{k}"] = r, e
    for k, (rl, el) in TOOLTIPS.items():
        for i, (r, e) in enumerate(zip(rl, el)):
            ru[f"tooltip.{M}.{k}.{i}"], en[f"tooltip.{M}.{k}.{i}"] = r, e
    for k, (r, e) in MESSAGES.items():
        ru[f"message.{M}.{k}"], en[f"message.{M}.{k}"] = r, e
    for k, (r, e) in COMMANDS.items():
        ru[f"command.{M}.{k}"], en[f"command.{M}.{k}"] = r, e
    ru[f"bossbar.{M}.titan_veiled"], en[f"bossbar.{M}.titan_veiled"] = "Титан — под покровом тьмы", "Titan — veiled in darkness"
    ru[f"bossbar.{M}.titan_exposed"], en[f"bossbar.{M}.titan_exposed"] = "Титан — уязвим!", "Titan — exposed!"
    write_json(f"{ASSETS}/lang/ru_ru.json", ru)
    write_json(f"{ASSETS}/lang/en_us.json", en)
    return TOOLTIPS
