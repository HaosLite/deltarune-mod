package ru.danil.darkfountains.client.render;

import net.fabricmc.api.EnvType;
import net.fabricmc.api.Environment;
import net.minecraft.client.render.OverlayTexture;
import net.minecraft.client.render.RenderLayer;
import net.minecraft.client.render.VertexConsumer;
import net.minecraft.client.render.VertexConsumerProvider;
import net.minecraft.client.render.entity.EntityRendererFactory;
import net.minecraft.client.render.entity.MobEntityRenderer;
import net.minecraft.client.render.entity.feature.FeatureRenderer;
import net.minecraft.client.render.entity.feature.FeatureRendererContext;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.util.Identifier;
import ru.danil.darkfountains.DarkFountainsMod;
import ru.danil.darkfountains.client.model.MobModels;
import ru.danil.darkfountains.client.model.PartsModel;
import ru.danil.darkfountains.entity.TitanEntity;

/**
 * Титан: огромный, со светящимися прожилками. Пока на нём покров тьмы, вокруг тела клубится
 * переливающаяся аура (как у заряженного крипера, только тёмная).
 */
@Environment(EnvType.CLIENT)
public class TitanRenderer extends MobEntityRenderer<TitanEntity, PartsModel<TitanEntity>> {
	private static final Identifier TEXTURE = DarkFountainsMod.id("textures/entity/titan.png");
	private static final Identifier GLOW = DarkFountainsMod.id("textures/entity/titan_glow.png");
	private static final Identifier AURA = DarkFountainsMod.id("textures/entity/titan_aura.png");
	public static final float SCALE = 3.75f;

	public TitanRenderer(EntityRendererFactory.Context context) {
		super(context, new PartsModel<>(context.getPart(ModModelLayers.get("titan")), MobModels.anims("titan")), 2.4f);
		this.addFeature(new GlowFeatureRenderer<>(this, GLOW));
		this.addFeature(new AuraFeature(this, new PartsModel<>(context.getPart(ModModelLayers.get("titan_aura")), MobModels.anims("titan"))));
	}

	@Override
	public Identifier getTexture(TitanEntity entity) {
		return TEXTURE;
	}

	@Override
	protected void scale(TitanEntity entity, MatrixStack matrices, float amount) {
		matrices.scale(SCALE, SCALE, SCALE);
	}

	private static final class AuraFeature extends FeatureRenderer<TitanEntity, PartsModel<TitanEntity>> {
		private final PartsModel<TitanEntity> aura;

		AuraFeature(FeatureRendererContext<TitanEntity, PartsModel<TitanEntity>> context, PartsModel<TitanEntity> aura) {
			super(context);
			this.aura = aura;
		}

		@Override
		public void render(MatrixStack matrices, VertexConsumerProvider vertexConsumers, int light, TitanEntity entity, float limbAngle,
						   float limbDistance, float tickDelta, float animationProgress, float headYaw, float headPitch) {
			if (!entity.isVeiled() || entity.isInvisible()) {
				return;
			}
			float t = entity.age + tickDelta;
			VertexConsumer consumer = vertexConsumers.getBuffer(RenderLayer.getEnergySwirl(AURA, (t * 0.008f) % 1.0f, (t * 0.004f) % 1.0f));
			this.aura.animateModel(entity, limbAngle, limbDistance, tickDelta);
			this.getContextModel().copyStateTo(this.aura);
			this.aura.setAngles(entity, limbAngle, limbDistance, animationProgress, headYaw, headPitch);
			this.aura.render(matrices, consumer, light, OverlayTexture.DEFAULT_UV, 0.6f, 0.45f, 0.8f, 1.0f);
		}
	}
}
