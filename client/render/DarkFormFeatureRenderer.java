package ru.danil.darkfountains.client.render;

import net.fabricmc.api.EnvType;
import net.fabricmc.api.Environment;
import net.minecraft.client.model.ModelPart;
import net.minecraft.client.network.AbstractClientPlayerEntity;
import net.minecraft.client.render.OverlayTexture;
import net.minecraft.client.render.RenderLayer;
import net.minecraft.client.render.VertexConsumer;
import net.minecraft.client.render.VertexConsumerProvider;
import net.minecraft.client.render.entity.feature.FeatureRenderer;
import net.minecraft.client.render.entity.feature.FeatureRendererContext;
import net.minecraft.client.render.entity.model.EntityModelLoader;
import net.minecraft.client.render.entity.model.PlayerEntityModel;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.util.Identifier;
import net.minecraft.util.math.MathHelper;
import ru.danil.darkfountains.DarkFountainsMod;
import ru.danil.darkfountains.util.DarkDamage;
import ru.danil.darkfountains.world.DarkWorld;

/**
 * Тёмный облик игрока: в тёмном мире у героя появляются тёмный плащ, светящиеся глаза и лёгкая аура.
 * (Если надета тёмная мантия — виден её облик.)
 */
@Environment(EnvType.CLIENT)
public class DarkFormFeatureRenderer extends FeatureRenderer<AbstractClientPlayerEntity, PlayerEntityModel<AbstractClientPlayerEntity>> {
	private static final Identifier TEXTURE = DarkFountainsMod.id("textures/entity/dark_form.png");
	private static final Identifier GLOW = DarkFountainsMod.id("textures/entity/dark_form_glow.png");
	private static final Identifier AURA = DarkFountainsMod.id("textures/entity/dark_form_aura.png");

	private final ModelPart cape;
	private final ModelPart eyes;

	public DarkFormFeatureRenderer(FeatureRendererContext<AbstractClientPlayerEntity, PlayerEntityModel<AbstractClientPlayerEntity>> context,
								   EntityModelLoader loader) {
		super(context);
		ModelPart root = loader.getModelPart(ModModelLayers.get("dark_form"));
		this.cape = root.getChild("cape");
		this.eyes = root.getChild("eyes");
	}

	@Override
	public void render(MatrixStack matrices, VertexConsumerProvider vertexConsumers, int light, AbstractClientPlayerEntity player,
					   float limbAngle, float limbDistance, float tickDelta, float animationProgress, float headYaw, float headPitch) {
		if (player.isInvisible() || !DarkWorld.isDarkWorld(player.getWorld()) || DarkDamage.wearsMantle(player)) {
			return;
		}
		PlayerEntityModel<AbstractClientPlayerEntity> model = this.getContextModel();
		float time = player.age + tickDelta;

		// аура вокруг тела
		matrices.push();
		matrices.scale(1.045f, 1.02f, 1.045f);
		VertexConsumer swirl = vertexConsumers.getBuffer(RenderLayer.getEnergySwirl(AURA, (time * 0.01f) % 1.0f, (time * 0.005f) % 1.0f));
		model.render(matrices, swirl, light, OverlayTexture.DEFAULT_UV, 0.32f, 0.22f, 0.5f, 1.0f);
		matrices.pop();

		// плащ
		this.cape.resetTransform();
		this.cape.pivotY = model.body.pivotY + 0.3f;
		this.cape.pivotZ = model.body.pivotZ + 2.6f + (model.sneaking ? 1.2f : 0.0f);
		this.cape.pitch = model.body.pitch + MantleArmorRenderer.capeSwing(player, tickDelta) + MathHelper.sin(time * 0.09f) * 0.04f;
		this.cape.yaw = model.body.yaw;
		this.cape.render(matrices, vertexConsumers.getBuffer(RenderLayer.getEntityCutoutNoCull(TEXTURE)), light, OverlayTexture.DEFAULT_UV);

		// светящиеся глаза
		this.eyes.copyTransform(model.head);
		this.eyes.render(matrices, vertexConsumers.getBuffer(RenderLayer.getEyes(GLOW)), 0xF00000, OverlayTexture.DEFAULT_UV);
	}
}
