package ru.danil.darkfountains.client.render;

import java.util.HashMap;
import java.util.Map;

import net.fabricmc.api.EnvType;
import net.fabricmc.api.Environment;
import net.minecraft.client.render.entity.model.EntityModelLayer;
import ru.danil.darkfountains.DarkFountainsMod;

@Environment(EnvType.CLIENT)
public final class ModModelLayers {
	private ModModelLayers() {
	}

	private static final Map<String, EntityModelLayer> LAYERS = new HashMap<>();

	/** Слой модели по id модели из MobModels (bookling, titan, titan_aura, knight, dark_mantle, dark_form...). */
	public static EntityModelLayer get(String id) {
		return LAYERS.computeIfAbsent(id, key -> new EntityModelLayer(DarkFountainsMod.id(key), "main"));
	}
}
