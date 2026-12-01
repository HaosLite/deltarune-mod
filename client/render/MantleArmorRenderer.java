package ru.danil.darkfountains.client.render;

import net.fabricmc.api.EnvType;
import net.fabricmc.api.Environment;
import net.fabricmc.fabric.api.client.rendering.v1.ArmorRenderer;
import net.minecraft.client.MinecraftClient;
import net.minecraft.client.model.ModelPart;
import net.minecraft.client.network.AbstractClientPlayerEntity;
import net.minecraft.client.render.OverlayTexture;
import net.minecraft.client.render.RenderLayer;
import net.minecraft.client.render.VertexConsumer;
import net.minecraft.client.render.VertexConsumerProvider;
import net.minecraft.client.render.entity.model.BipedEntityModel;
import net.minecraft.client.render.item.ItemRenderer;
import net.minecraft.client.util.math.MatrixStack;
import net.minecraft.entity.EquipmentSlot;
import net.minecraft.entity.LivingEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.util.Identifier;
import net.minecraft.util.math.MathHelper;
import ru.danil.darkfountains.DarkFountainsMod;

/**
 * Тёмная мантия: капюшон, балахон и длинный плащ. Плащ развевается при ходьбе и чуть колышется на месте,
 * по ткани медленно плывут звёзды — мантия «живая», если посмотреть со стороны.
 */
@Environment(EnvType.CLIENT)
public class MantleArmorRenderer implements ArmorRenderer {
	private static final Identifier TEXTURE = DarkFountainsMod.id("textures/entity/dark_mantle.png");
	private static final Identifier STARS = DarkFountainsMod.id("textures/entity/mantle_stars.png");

	private ModelPart hood;
	private ModelPart robe;
	private ModelPart cape;

	private void ensureModel() {
		if (this.hood == null) {
			ModelPart root = MinecraftClient.getInstance().getEntityModelLoader().getModelPart(ModModelLayers.get("dark_mantle"));
			this.hood = root.getChild("hood");
			this.robe = root.getChild("robe");
			this.cape = root.getChild("cape");
		}
	}

	@Override
	public void render(MatrixStack matrices, VertexConsumerProvider vertexConsumers, ItemStack stack, LivingEntity entity, EquipmentSlot slot,
					   int light, BipedEntityModel<LivingEntity> contextModel) {
		if (slot != EquipmentSlot.CHEST) {
			return;
		}
		this.ensureModel();
		float tickDelta = MinecraftClient.getInstance().getTickDelta();
		float time = entity.age + tickDelta;

		this.hood.copyTransform(contextModel.head);
		this.robe.copyTransform(contextModel.body);
		this.hood.visible = entity.getEquippedStack(EquipmentSlot.HEAD).isEmpty();

		// плащ: крепится к спине и отстаёт при движении
		float sway = capeSwing(entity, tickDelta);
		this.cape.resetTransform();
		this.cape.pivotY = contextModel.body.pivotY + 0.3f;
		this.cape.pivotZ = contextModel.body.pivotZ + 2.9f + (contextModel.sneaking ? 1.2f : 0.0f);
		this.cape.pitch = contextModel.body.pitch + sway + MathHelper.sin(time * 0.09f) * 0.045f;
		this.cape.roll = MathHelper.sin(time * 0.06f) * 0.03f;
		this.cape.yaw = contextModel.body.yaw;

		VertexConsumer base = ItemRenderer.getArmorGlintConsumer(vertexConsumers, RenderLayer.getArmorCutoutNoCull(TEXTURE), false, stack.hasGlint());
		this.hood.render(matrices, base, light, OverlayTexture.DEFAULT_UV);
		this.robe.render(matrices, base, light, OverlayTexture.DEFAULT_UV);
		this.cape.render(matrices, base, light, OverlayTexture.DEFAULT_UV);

		VertexConsumer stars = vertexConsumers.getBuffer(RenderLayer.getEnergySwirl(STARS, (time * 0.0035f) % 1.0f, (time * 0.0018f) % 1.0f));
		this.robe.render(matrices, stars, light, OverlayTexture.DEFAULT_UV, 0.55f, 0.45f, 0.75f, 1.0f);
		this.cape.render(matrices, stars, light, OverlayTexture.DEFAULT_UV, 0.55f, 0.45f, 0.75f, 1.0f);
	}

	/** Насколько плащ отклоняется назад. У игроков — как у настоящего плаща, у остальных — по скорости шага. */
	static float capeSwing(LivingEntity entity, float tickDelta) {
		if (entity instanceof AbstractClientPlayerEntity player) {
			double dx = MathHelper.lerp(tickDelta, player.prevCapeX, player.capeX) - MathHelper.lerp(tickDelta, player.prevX, player.getX());
			double dy = MathHelper.lerp(tickDelta, player.prevCapeY, player.capeY) - MathHelper.lerp(tickDelta, player.prevY, player.getY());
			double dz = MathHelper.lerp(tickDelta, player.prevCapeZ, player.capeZ) - MathHelper.lerp(tickDelta, player.prevZ, player.getZ());
			float bodyYaw = MathHelper.lerpAngleDegrees(tickDelta, player.prevBodyYaw, player.bodyYaw) * ((float) Math.PI / 180.0f);
			double sin = MathHelper.sin(bodyYaw);
			double cos = -MathHelper.cos(bodyYaw);
			float lift = MathHelper.clamp((float) dy * 10.0f, -6.0f, 32.0f);
			float back = MathHelper.clamp((float) (dx * sin + dz * cos) * 100.0f, 0.0f, 150.0f);
			if (player.isInSneakingPose()) {
				lift += 25.0f;
			}
			return (6.0f + back / 2.0f + lift) * ((float) Math.PI / 180.0f) * 0.9f;
		}
		return 0.08f + Math.min(entity.limbAnimator.getSpeed(tickDelta), 1.0f) * 0.7f;
	}
}
