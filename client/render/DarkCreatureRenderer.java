package ru.danil.darkfountains.client.render;

import net.fabricmc.api.EnvType;
import net.fabricmc.api.Environment;
import net.minecraft.client.render.entity.EntityRendererFactory;
import net.minecraft.client.render.entity.MobEntityRenderer;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.util.Identifier;
import ru.danil.darkfountains.DarkFountainsMod;
import ru.danil.darkfountains.client.model.MobModels;
import ru.danil.darkfountains.client.model.PartsModel;
import ru.danil.darkfountains.entity.DarkCreatureEntity;
import ru.danil.darkfountains.entity.DarkMobKind;

/** Обитатели тёмных миров: своя модель, текстура и светящийся слой у каждого. Стражи крупнее обычных. */
@Environment(EnvType.CLIENT)
public class DarkCreatureRenderer extends MobEntityRenderer<DarkCreatureEntity, PartsModel<DarkCreatureEntity>> {
	private final Identifier texture;

	public DarkCreatureRenderer(EntityRendererFactory.Context context, DarkMobKind kind) {
		super(context, new PartsModel<>(context.getPart(ModModelLayers.get(kind.id)), MobModels.anims(kind.id)),
				Math.max(0.3f, kind.width * 0.55f));
		this.texture = DarkFountainsMod.id("textures/entity/" + kind.id + ".png");
		this.addFeature(new GlowFeatureRenderer<>(this, DarkFountainsMod.id("textures/entity/" + kind.id + "_glow.png")));
	}

	@Override
	public Identifier getTexture(DarkCreatureEntity entity) {
		return this.texture;
	}

	@Override
	protected void scale(DarkCreatureEntity entity, MatrixStack matrices, float amount) {
		if (entity.isElite()) {
			matrices.scale(1.4f, 1.4f, 1.4f);
		}
	}
}
