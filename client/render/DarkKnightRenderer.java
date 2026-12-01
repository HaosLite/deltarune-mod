package ru.danil.darkfountains.client.render;

import net.fabricmc.api.EnvType;
import net.fabricmc.api.Environment;
import net.minecraft.client.render.VertexConsumerProvider;
import net.minecraft.client.render.entity.BipedEntityRenderer;
import net.minecraft.client.render.entity.EntityRendererFactory;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.util.Identifier;
import ru.danil.darkfountains.DarkFountainsMod;
import ru.danil.darkfountains.client.model.KnightModel;
import ru.danil.darkfountains.entity.DarkKnightEntity;

/** Сумрачный рыцарь. Пока он скрыт, его не видно совсем. */
@Environment(EnvType.CLIENT)
public class DarkKnightRenderer extends BipedEntityRenderer<DarkKnightEntity, KnightModel> {
	private static final Identifier TEXTURE = DarkFountainsMod.id("textures/entity/knight.png");
	private static final Identifier GLOW = DarkFountainsMod.id("textures/entity/knight_glow.png");

	public DarkKnightRenderer(EntityRendererFactory.Context context) {
		super(context, new KnightModel(context.getPart(ModModelLayers.get("knight"))), 0.5f);
		this.addFeature(new GlowFeatureRenderer<>(this, GLOW));
	}

	@Override
	public Identifier getTexture(DarkKnightEntity entity) {
		return TEXTURE;
	}

	@Override
	public void render(DarkKnightEntity entity, float yaw, float tickDelta, MatrixStack matrices, VertexConsumerProvider vertexConsumers, int light) {
		if (entity.isHidden()) {
			return;
		}
		super.render(entity, yaw, tickDelta, matrices, vertexConsumers, light);
	}

	@Override
	protected void scale(DarkKnightEntity entity, MatrixStack matrices, float amount) {
		matrices.scale(1.08f, 1.08f, 1.08f);
	}
}
