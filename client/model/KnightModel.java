package ru.danil.darkfountains.client.model;

import net.fabricmc.api.EnvType;
import net.fabricmc.api.Environment;
import net.minecraft.client.model.ModelPart;
import net.minecraft.client.render.entity.model.BipedEntityModel;
import net.minecraft.util.math.MathHelper;
import ru.danil.darkfountains.entity.DarkKnightEntity;

/** Сумрачный рыцарь: гуманоид с гребнем, наплечниками, юбкой лат и развевающимся плащом. */
@Environment(EnvType.CLIENT)
public class KnightModel extends BipedEntityModel<DarkKnightEntity> {
	private final ModelPart cape;

	public KnightModel(ModelPart root) {
		super(root);
		this.cape = this.body.getChild("cape");
	}

	@Override
	public void setAngles(DarkKnightEntity entity, float limbAngle, float limbDistance, float animationProgress, float headYaw, float headPitch) {
		this.rightArmPose = entity.getMainHandStack().isEmpty() ? ArmPose.EMPTY : ArmPose.ITEM;
		this.leftArmPose = ArmPose.EMPTY;
		super.setAngles(entity, limbAngle, limbDistance, animationProgress, headYaw, headPitch);
		this.cape.pitch = 0.08f + Math.min(limbDistance, 1.0f) * 0.75f + MathHelper.sin(animationProgress * 0.1f) * 0.05f;
		this.cape.roll = MathHelper.sin(animationProgress * 0.07f) * 0.03f;
		if (entity.isRevealed()) {
			// боевая стойка: клинок чуть вперёд
			this.rightArm.pitch -= 0.25f;
			this.rightArm.yaw -= 0.15f;
		}
	}
}
