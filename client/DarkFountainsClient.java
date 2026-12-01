package ru.danil.darkfountains.client;

import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.api.EnvType;
import net.fabricmc.api.Environment;
import net.fabricmc.fabric.api.blockrenderlayer.v1.BlockRenderLayerMap;
import net.fabricmc.fabric.api.client.item.v1.ItemTooltipCallback;
import net.fabricmc.fabric.api.client.rendering.v1.ArmorRenderer;
import net.fabricmc.fabric.api.client.rendering.v1.EntityModelLayerRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.EntityRendererRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.LivingEntityFeatureRendererRegistrationCallback;
import net.minecraft.client.render.RenderLayer;
import net.minecraft.client.render.entity.FlyingItemEntityRenderer;
import net.minecraft.client.render.entity.PlayerEntityRenderer;
import net.minecraft.item.ArmorItem;
import net.minecraft.item.AxeItem;
import net.minecraft.item.Item;
import net.minecraft.item.Items;
import net.minecraft.item.SwordItem;
import net.minecraft.registry.Registries;
import ru.danil.darkfountains.DarkFountainsMod;
import ru.danil.darkfountains.client.model.MobModels;
import ru.danil.darkfountains.client.render.DarkCreatureRenderer;
import ru.danil.darkfountains.client.render.DarkFormFeatureRenderer;
import ru.danil.darkfountains.client.render.DarkKnightRenderer;
import ru.danil.darkfountains.client.render.MantleArmorRenderer;
import ru.danil.darkfountains.client.render.ModModelLayers;
import ru.danil.darkfountains.client.render.TitanRenderer;
import ru.danil.darkfountains.entity.DarkMobKind;
import ru.danil.darkfountains.item.Tooltips;
import ru.danil.darkfountains.registry.ModBlocks;
import ru.danil.darkfountains.registry.ModEntities;
import ru.danil.darkfountains.registry.ModItems;

@Environment(EnvType.CLIENT)
public class DarkFountainsClient implements ClientModInitializer {
	private static final String[] EXTRA_MODELS = {"titan", "titan_aura", "knight", "dark_mantle", "dark_form"};

	@Override
	public void onInitializeClient() {
		// модели
		for (DarkMobKind kind : DarkMobKind.values()) {
			String id = kind.id;
			EntityModelLayerRegistry.registerModelLayer(ModModelLayers.get(id), () -> MobModels.create(id));
		}
		for (String id : EXTRA_MODELS) {
			EntityModelLayerRegistry.registerModelLayer(ModModelLayers.get(id), () -> MobModels.create(id));
		}

		// существа
		for (DarkMobKind kind : DarkMobKind.values()) {
			EntityRendererRegistry.register(ModEntities.creature(kind), context -> new DarkCreatureRenderer(context, kind));
		}
		EntityRendererRegistry.register(ModEntities.DARK_KNIGHT, DarkKnightRenderer::new);
		EntityRendererRegistry.register(ModEntities.TITAN, TitanRenderer::new);
		EntityRendererRegistry.register(ModEntities.DARK_BOLT, context -> new FlyingItemEntityRenderer<>(context, 1.0f, true));

		// фонтан полупрозрачный (струя и жидкость)
		BlockRenderLayerMap.INSTANCE.putBlock(ModBlocks.DARK_FOUNTAIN, RenderLayer.getTranslucent());

		// мантия и тёмный облик игрока
		ArmorRenderer.register(new MantleArmorRenderer(), ModItems.DARK_MANTLE);
		LivingEntityFeatureRendererRegistrationCallback.EVENT.register((entityType, entityRenderer, helper, context) -> {
			if (entityRenderer instanceof PlayerEntityRenderer playerRenderer) {
				helper.register(new DarkFormFeatureRenderer(playerRenderer, context.getModelLoader()));
			}
		});

		// подсказки к обычным предметам, которые меняются в тёмном мире
		ItemTooltipCallback.EVENT.register((stack, context, lines) -> {
			Item item = stack.getItem();
			if (stack.isOf(Items.STICK)) {
				Tooltips.addDark(lines, "stick", 1);
			} else if (stack.isOf(Items.PAPER)) {
				Tooltips.addDark(lines, "paper", 1);
			} else if ((item instanceof SwordItem || item instanceof AxeItem || item instanceof ArmorItem)
					&& !Registries.ITEM.getId(item).getNamespace().equals(DarkFountainsMod.MOD_ID)) {
				Tooltips.addDark(lines, "turns_dark", 1);
			}
		});
	}
}
