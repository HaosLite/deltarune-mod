package ru.danil.darkfountains.client.model;

import net.fabricmc.api.EnvType;
import net.fabricmc.api.Environment;
import net.minecraft.client.model.ModelPart;
import net.minecraft.client.render.entity.model.SinglePartEntityModel;
import net.minecraft.entity.LivingEntity;
import net.minecraft.util.math.MathHelper;

/**
 * Модель из сгенерированных частей ({@link MobModels}) с процедурной анимацией по ролям ({@link PartAnim}).
 */
@Environment(EnvType.CLIENT)
public class PartsModel<T extends LivingEntity> extends SinglePartEntityModel<T> {
	private static final float DEG = (float) (Math.PI / 180.0);

	private final ModelPart root;
	private final ModelPart[] parts;
	private final PartAnim[] anims;

	public PartsModel(ModelPart root, PartAnim[] anims) {
		this.root = root;
		this.anims = anims;
		this.parts = new ModelPart[anims.length];
		for (int i = 0; i < anims.length; i++) {
			this.parts[i] = resolve(root, anims[i].path);
		}
	}

	private static ModelPart resolve(ModelPart root, String path) {
		ModelPart part = root;
		for (String name : path.split("/")) {
			part = part.getChild(name);
		}
		return part;
	}

	@Override
	public ModelPart getPart() {
		return this.root;
	}

	@Override
	public void setAngles(T entity, float limbAngle, float limbDistance, float animationProgress, float headYaw, float headPitch) {
		this.root.traverse().forEach(ModelPart::resetTransform);
		float swing = this.handSwingProgress;
		float attack = MathHelper.sin(MathHelper.sqrt(swing) * (float) Math.PI);
		float walk = Math.min(limbDistance, 1.0f);
		for (int i = 0; i < this.parts.length; i++) {
			ModelPart p = this.parts[i];
			PartAnim a = this.anims[i];
			float t = animationProgress;
			switch (a.role) {
				case PartAnim.HEAD -> {
					p.yaw += headYaw * DEG * a.amp;
					p.pitch += headPitch * DEG * a.amp;
				}
				case PartAnim.LEG -> p.pitch += MathHelper.cos(limbAngle * 0.6662f + a.phase) * 1.2f * walk * a.amp;
				case PartAnim.ARM -> {
					p.pitch += MathHelper.cos(limbAngle * 0.6662f + a.phase) * 0.9f * walk * a.amp;
					p.roll += MathHelper.sin(t * 0.067f + a.phase) * 0.05f * a.amp;
					p.pitch += MathHelper.sin(t * 0.09f + a.phase) * 0.04f;
				}
				case PartAnim.ARM_ATTACK -> {
					p.pitch += MathHelper.cos(limbAngle * 0.6662f + a.phase) * 0.8f * walk * a.amp;
					p.pitch -= attack * 1.9f * Math.abs(a.amp);
					p.roll += MathHelper.sin(t * 0.067f + a.phase) * 0.05f;
				}
				case PartAnim.WING -> p.roll += MathHelper.sin(t * 0.9f + a.phase) * 0.55f * a.amp;
				case PartAnim.TAIL -> {
					p.yaw += MathHelper.sin(t * 0.15f + a.phase) * 0.3f * a.amp;
					p.pitch += MathHelper.sin(t * 0.11f + a.phase) * 0.08f * a.amp;
				}
				case PartAnim.BOB -> p.pivotY += MathHelper.sin(t * 0.1f + a.phase) * a.amp;
				case PartAnim.SPIN -> p.yaw += t * 0.08f * a.amp;
				case PartAnim.SPIN_Z -> p.roll += t * 0.08f * a.amp;
				case PartAnim.JAW -> p.pitch -= (0.12f + 0.12f * MathHelper.sin(t * 0.2f + a.phase) + attack * 0.8f) * a.amp;
				case PartAnim.SWAY -> p.roll += MathHelper.sin(t * 0.08f + a.phase) * 0.1f * a.amp;
				case PartAnim.LEG_SIDE -> {
					p.yaw += MathHelper.cos(limbAngle * 1.3f + a.phase) * 0.45f * walk * a.amp;
					p.yaw += MathHelper.sin(t * 0.05f + a.phase) * 0.03f;
				}
				case PartAnim.ANTENNA -> p.roll += MathHelper.sin(t * 0.2f + a.phase) * 0.15f * a.amp;
				case PartAnim.DRUM -> p.pitch += (MathHelper.sin(t * 0.55f + a.phase) * 0.4f + 0.25f + attack * 0.4f) * a.amp;
				case PartAnim.WOBBLE -> {
					p.roll += MathHelper.sin(t * 0.12f + a.phase) * 0.06f * a.amp;
					p.pitch += MathHelper.cos(limbAngle * 0.6662f) * 0.06f * walk;
				}
				case PartAnim.CAPE -> p.pitch += (0.06f + walk * 0.7f + MathHelper.sin(t * 0.1f + a.phase) * 0.05f) * a.amp;
				default -> {
				}
			}
		}
	}
}
