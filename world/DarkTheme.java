package ru.danil.darkfountains.world;

import net.minecraft.registry.RegistryKey;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.util.Identifier;
import net.minecraft.world.World;
import org.jetbrains.annotations.Nullable;
import ru.danil.darkfountains.DarkFountainsMod;
import ru.danil.darkfountains.entity.DarkMobKind;

import static ru.danil.darkfountains.entity.DarkMobKind.*;

/**
 * Тема тёмного мира. Каждой теме соответствует своё измерение darkfountains:dark_&lt;id&gt; со своим небом,
 * туманом, частицами, музыкой, своими существами и своим лутом в сундуках.
 * Тема выбирается по тому, что стоит вокруг фонтана (см. {@link ThemeDetector}).
 */
public enum DarkTheme {
	LIBRARY("library", true, BOOKLING, BOOKLING, INK_WISP, INK_WISP, MIMIC),
	FORGE("forge", true, CINDER_SMITH, CINDER_SMITH, EMBER_SPRITE, EMBER_SPRITE, COGWALKER),
	GARDEN("garden", true, THORNLING, THORNLING, SPORECAP, SPORECAP, DREAMER),
	MACHINE("machine", true, COGWALKER, COGWALKER, SPARKBUG, SPARKBUG, EMBER_SPRITE),
	MUSIC("music", true, DRUMLING, DRUMLING, NOTE_WRAITH, NOTE_WRAITH, SPARKBUG),
	DREAM("dream", true, DREAMER, DREAMER, INK_WISP, NOTE_WRAITH, SHADOW_HOUND),
	TREASURE("treasure", true, MIMIC, MIMIC, SHADOW_HOUND, EMBER_SPRITE, BOOKLING),
	ALCHEMY("alchemy", true, CAULDRON_CRAWLER, CAULDRON_CRAWLER, SPORECAP, INK_WISP, THORNLING),
	DEEP("deep", true, SCULK_CRAWLER, SCULK_CRAWLER, ECHO_SHADE, ECHO_SHADE, SHADOW_HOUND),
	VILLAGE("village", true, HOLLOW_VILLAGER, HOLLOW_VILLAGER, SHADOW_HOUND, DRUMLING, THORNLING),
	HOUSE("house", true, SHADOW_HOUND, SHADOW_HOUND, BOOKLING, MIMIC, INK_WISP),
	WILD("wild", false, SHADOW_HOUND, SHADOW_HOUND, THORNLING, DREAMER, ECHO_SHADE);

	public final String id;
	/** Плоский мир (поверхность на y = 64) или естественный рельеф. */
	public final boolean flat;
	/** Кто водится в этом мире (повторы = чаще встречается). */
	public final DarkMobKind[] mobs;

	DarkTheme(String id, boolean flat, DarkMobKind... mobs) {
		this.id = id;
		this.flat = flat;
		this.mobs = mobs;
	}

	public RegistryKey<World> worldKey() {
		return RegistryKey.of(RegistryKeys.WORLD, DarkFountainsMod.id("dark_" + this.id));
	}

	public Identifier chestLoot() {
		return DarkFountainsMod.id("chests/" + this.id);
	}

	public String translationKey() {
		return "theme.darkfountains." + this.id;
	}

	@Nullable
	public static DarkTheme byId(String id) {
		for (DarkTheme theme : DarkTheme.values()) {
			if (theme.id.equals(id)) {
				return theme;
			}
		}
		return null;
	}

	@Nullable
	public static DarkTheme byWorld(RegistryKey<World> key) {
		Identifier id = key.getValue();
		if (!id.getNamespace().equals(DarkFountainsMod.MOD_ID) || !id.getPath().startsWith("dark_")) {
			return null;
		}
		return byId(id.getPath().substring("dark_".length()));
	}
}
