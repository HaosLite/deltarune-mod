package ru.danil.darkfountains.client.model;

import net.fabricmc.api.EnvType;
import net.fabricmc.api.Environment;
import net.minecraft.client.model.Dilation;
import net.minecraft.client.model.ModelData;
import net.minecraft.client.model.ModelPartBuilder;
import net.minecraft.client.model.ModelPartData;
import net.minecraft.client.model.ModelTransform;
import net.minecraft.client.model.TexturedModelData;
import net.minecraft.client.render.entity.model.BipedEntityModel;

/**
 * Геометрия всех моделей мода и описание их анимаций.
 * ФАЙЛ СГЕНЕРИРОВАН tools/gen/gen_models.py — правьте описания в tools/gen/mobs.py и перезапустите генератор.
 */
@Environment(EnvType.CLIENT)
@SuppressWarnings("unused")
public final class MobModels {
	private MobModels() {
	}

	public static TexturedModelData bookling() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("body", ModelPartBuilder.create().uv(0, 0).cuboid(-4F, -10F, -2F, 8F, 10F, 4F), ModelTransform.of(0F, 20F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = p1.addChild("ribbon", ModelPartBuilder.create().uv(40, 0).cuboid(-0.5F, 0F, 0F, 1F, 4F, 0F), ModelTransform.of(1.5F, 0F, 1.9F, 0F, 0F, 0F));
		ModelPartData p3 = root.addChild("leg_r", ModelPartBuilder.create().uv(24, 0).cuboid(-1F, 0F, -1F, 2F, 4F, 2F), ModelTransform.of(-2F, 20F, 0F, 0F, 0F, 0F));
		ModelPartData p4 = root.addChild("leg_l", ModelPartBuilder.create().uv(32, 0).cuboid(-1F, 0F, -1F, 2F, 4F, 2F), ModelTransform.of(2F, 20F, 0F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 64, 32);
	}
	public static TexturedModelData inkWisp() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("float", ModelPartBuilder.create(), ModelTransform.of(0F, 12F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = p1.addChild("head", ModelPartBuilder.create().uv(0, 0).cuboid(-3F, -3F, -3F, 6F, 6F, 6F), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p3 = p2.addChild("tail1", ModelPartBuilder.create().uv(24, 0).cuboid(-2F, 0F, -2F, 4F, 4F, 4F), ModelTransform.of(0F, 3F, 0F, 0F, 0F, 0F));
		ModelPartData p4 = p3.addChild("tail2", ModelPartBuilder.create().uv(40, 0).cuboid(-1.5F, 0F, -1.5F, 3F, 4F, 3F), ModelTransform.of(0F, 4F, 0F, 0F, 0F, 0F));
		ModelPartData p5 = p4.addChild("tail3", ModelPartBuilder.create().uv(52, 0).cuboid(-1F, 0F, -1F, 2F, 3F, 2F), ModelTransform.of(0F, 4F, 0F, 0F, 0F, 0F));
		ModelPartData p6 = p5.addChild("tip", ModelPartBuilder.create().uv(60, 0).cuboid(-0.5F, 0F, -0.5F, 1F, 2F, 1F), ModelTransform.of(0F, 3F, 0F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 64, 32);
	}
	public static TexturedModelData cinderSmith() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("body", ModelPartBuilder.create().uv(0, 0).cuboid(-5F, -10F, -3F, 10F, 10F, 6F), ModelTransform.of(0F, 14F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = p1.addChild("head", ModelPartBuilder.create().uv(0, 16).cuboid(-3F, -5F, -3F, 6F, 5F, 6F), ModelTransform.of(0F, -10F, 0F, 0F, 0F, 0F));
		ModelPartData p3 = p1.addChild("arm_r", ModelPartBuilder.create().uv(32, 0).cuboid(-3F, -1F, -2F, 3F, 11F, 4F), ModelTransform.of(-5F, -9F, 0F, 0F, 0F, 0F));
		ModelPartData p4 = p3.addChild("hammer", ModelPartBuilder.create().uv(0, 27).cuboid(-0.5F, -0.5F, -6F, 1F, 1F, 6F).uv(14, 27).cuboid(-2F, -2F, -9F, 4F, 4F, 3F), ModelTransform.of(-1.5F, 9.5F, 0F, 0F, 0F, 0F));
		ModelPartData p5 = p1.addChild("arm_l", ModelPartBuilder.create().uv(46, 0).cuboid(0F, -1F, -2F, 3F, 11F, 4F), ModelTransform.of(5F, -9F, 0F, 0F, 0F, 0F));
		ModelPartData p6 = root.addChild("leg_r", ModelPartBuilder.create().uv(32, 15).cuboid(-1.5F, 0F, -1.5F, 3F, 10F, 3F), ModelTransform.of(-2.5F, 14F, 0F, 0F, 0F, 0F));
		ModelPartData p7 = root.addChild("leg_l", ModelPartBuilder.create().uv(44, 15).cuboid(-1.5F, 0F, -1.5F, 3F, 10F, 3F), ModelTransform.of(2.5F, 14F, 0F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 64, 64);
	}
	public static TexturedModelData emberSprite() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("float", ModelPartBuilder.create(), ModelTransform.of(0F, 12F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = p1.addChild("core", ModelPartBuilder.create().uv(0, 0).cuboid(-2.5F, -2.5F, -2.5F, 5F, 5F, 5F), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p3 = p1.addChild("ring", ModelPartBuilder.create().uv(20, 0).cuboid(4F, -3F, -0.5F, 1F, 6F, 1F).uv(24, 0).cuboid(-5F, -3F, -0.5F, 1F, 6F, 1F).uv(28, 0).cuboid(-0.5F, -3F, 4F, 1F, 6F, 1F).uv(32, 0).cuboid(-0.5F, -3F, -5F, 1F, 6F, 1F), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p4 = p1.addChild("flame", ModelPartBuilder.create().uv(36, 0).cuboid(-1.5F, 0F, -1.5F, 3F, 3F, 3F), ModelTransform.of(0F, 2.5F, 0F, 0F, 0F, 0F));
		ModelPartData p5 = p4.addChild("flame2", ModelPartBuilder.create().uv(48, 0).cuboid(-1F, 0F, -1F, 2F, 3F, 2F), ModelTransform.of(0F, 3F, 0F, 0F, 0F, 0F));
		ModelPartData p6 = p5.addChild("flame3", ModelPartBuilder.create().uv(56, 0).cuboid(-0.5F, 0F, -0.5F, 1F, 2F, 1F), ModelTransform.of(0F, 3F, 0F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 64, 32);
	}
	public static TexturedModelData thornling() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("body", ModelPartBuilder.create().uv(0, 0).cuboid(-2F, -12F, -2F, 4F, 12F, 4F), ModelTransform.of(0F, 18F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = p1.addChild("head", ModelPartBuilder.create().uv(16, 0).cuboid(-4F, -6F, -4F, 8F, 6F, 8F), ModelTransform.of(0F, -12F, 0F, 0F, 0F, 0F));
		ModelPartData p3 = p2.addChild("crown", ModelPartBuilder.create().uv(16, 14).cuboid(-6F, 0F, -6F, 12F, 0F, 12F), ModelTransform.of(0F, -6F, 0F, 0F, 0F, 0F));
		ModelPartData p4 = p1.addChild("arm_r", ModelPartBuilder.create().uv(48, 0).cuboid(-0.5F, 0F, -0.5F, 1F, 9F, 1F), ModelTransform.of(-2.5F, -11F, 0F, 0F, 0F, 0.35F));
		ModelPartData p5 = p1.addChild("arm_l", ModelPartBuilder.create().uv(52, 0).cuboid(-0.5F, 0F, -0.5F, 1F, 9F, 1F), ModelTransform.of(2.5F, -11F, 0F, 0F, 0F, -0.35F));
		ModelPartData p6 = root.addChild("leg_r", ModelPartBuilder.create().uv(56, 0).cuboid(-1F, 0F, -1F, 2F, 6F, 2F), ModelTransform.of(-1.2F, 18F, 0F, 0F, 0F, 0F));
		ModelPartData p7 = root.addChild("leg_l", ModelPartBuilder.create().uv(0, 16).cuboid(-1F, 0F, -1F, 2F, 6F, 2F), ModelTransform.of(1.2F, 18F, 0F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 64, 64);
	}
	public static TexturedModelData sporecap() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("stalk", ModelPartBuilder.create().uv(0, 16).cuboid(-3F, -8F, -3F, 6F, 8F, 6F), ModelTransform.of(0F, 20F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = p1.addChild("cap", ModelPartBuilder.create().uv(0, 0).cuboid(-6F, -4F, -6F, 12F, 4F, 12F), ModelTransform.of(0F, -8F, 0F, 0F, 0F, 0F));
		ModelPartData p3 = p2.addChild("cap_top", ModelPartBuilder.create().uv(24, 16).cuboid(-4F, -2F, -4F, 8F, 2F, 8F), ModelTransform.of(0F, -4F, 0F, 0F, 0F, 0F));
		ModelPartData p4 = root.addChild("leg_r", ModelPartBuilder.create().uv(48, 0).cuboid(-1F, 0F, -1F, 2F, 4F, 2F), ModelTransform.of(-1.5F, 20F, 0F, 0F, 0F, 0F));
		ModelPartData p5 = root.addChild("leg_l", ModelPartBuilder.create().uv(56, 0).cuboid(-1F, 0F, -1F, 2F, 4F, 2F), ModelTransform.of(1.5F, 20F, 0F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 64, 64);
	}
	public static TexturedModelData cogwalker() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("body", ModelPartBuilder.create().uv(0, 0).cuboid(-5F, -8F, -4F, 10F, 8F, 8F), ModelTransform.of(0F, 14F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = p1.addChild("head", ModelPartBuilder.create().uv(0, 16).cuboid(-3F, -4F, -3F, 6F, 4F, 6F), ModelTransform.of(0F, -8F, 0F, 0F, 0F, 0F));
		ModelPartData p3 = p1.addChild("gear", ModelPartBuilder.create().uv(24, 25).cuboid(-4F, -4F, 0F, 8F, 8F, 0F), ModelTransform.of(0F, -4F, 4.05F, 0F, 0F, 0F));
		ModelPartData p4 = p1.addChild("arm_r", ModelPartBuilder.create().uv(36, 13).cuboid(-3F, -1F, -1.5F, 3F, 9F, 3F), ModelTransform.of(-5F, -7F, 0F, 0F, 0F, 0F));
		ModelPartData p5 = p1.addChild("arm_l", ModelPartBuilder.create().uv(48, 13).cuboid(0F, -1F, -1.5F, 3F, 9F, 3F), ModelTransform.of(5F, -7F, 0F, 0F, 0F, 0F));
		ModelPartData p6 = root.addChild("leg_r", ModelPartBuilder.create().uv(36, 0).cuboid(-1.5F, 0F, -1.5F, 3F, 10F, 3F), ModelTransform.of(-2.5F, 14F, 0F, 0F, 0F, 0F));
		ModelPartData p7 = root.addChild("leg_l", ModelPartBuilder.create().uv(48, 0).cuboid(-1.5F, 0F, -1.5F, 3F, 10F, 3F), ModelTransform.of(2.5F, 14F, 0F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 64, 64);
	}
	public static TexturedModelData sparkbug() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("body", ModelPartBuilder.create().uv(0, 0).cuboid(-4F, -3F, -6F, 8F, 4F, 12F), ModelTransform.of(0F, 20F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = p1.addChild("head", ModelPartBuilder.create().uv(40, 0).cuboid(-2.5F, -2F, -4F, 5F, 4F, 4F), ModelTransform.of(0F, -1F, -6F, 0F, 0F, 0F));
		ModelPartData p3 = p2.addChild("ant_r", ModelPartBuilder.create().uv(58, 0).cuboid(-0.5F, -5F, -0.5F, 1F, 5F, 1F), ModelTransform.of(-1.5F, -2F, -3F, -0.5F, 0F, -0.3F));
		ModelPartData p4 = p2.addChild("ant_l", ModelPartBuilder.create().uv(58, 6).cuboid(-0.5F, -5F, -0.5F, 1F, 5F, 1F), ModelTransform.of(1.5F, -2F, -3F, -0.5F, 0F, 0.3F));
		ModelPartData p5 = p1.addChild("leg_l0", ModelPartBuilder.create().uv(40, 8).cuboid(0F, -0.5F, -0.5F, 5F, 1F, 1F), ModelTransform.of(4F, 0.5F, -4F, 0F, 0F, 0.62F));
		ModelPartData p6 = p1.addChild("leg_r0", ModelPartBuilder.create().uv(40, 10).cuboid(-5F, -0.5F, -0.5F, 5F, 1F, 1F), ModelTransform.of(-4F, 0.5F, -4F, 0F, 0F, -0.62F));
		ModelPartData p7 = p1.addChild("leg_l1", ModelPartBuilder.create().uv(40, 12).cuboid(0F, -0.5F, -0.5F, 5F, 1F, 1F), ModelTransform.of(4F, 0.5F, 0F, 0F, 0F, 0.62F));
		ModelPartData p8 = p1.addChild("leg_r1", ModelPartBuilder.create().uv(52, 12).cuboid(-5F, -0.5F, -0.5F, 5F, 1F, 1F), ModelTransform.of(-4F, 0.5F, 0F, 0F, 0F, -0.62F));
		ModelPartData p9 = p1.addChild("leg_l2", ModelPartBuilder.create().uv(40, 14).cuboid(0F, -0.5F, -0.5F, 5F, 1F, 1F), ModelTransform.of(4F, 0.5F, 4F, 0F, 0F, 0.62F));
		ModelPartData p10 = p1.addChild("leg_r2", ModelPartBuilder.create().uv(52, 14).cuboid(-5F, -0.5F, -0.5F, 5F, 1F, 1F), ModelTransform.of(-4F, 0.5F, 4F, 0F, 0F, -0.62F));
		return TexturedModelData.of(data, 64, 32);
	}
	public static TexturedModelData drumling() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("drum", ModelPartBuilder.create().uv(0, 0).cuboid(-4F, -7F, -4F, 8F, 7F, 8F), ModelTransform.of(0F, 17F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = p1.addChild("rim", ModelPartBuilder.create().uv(0, 15).cuboid(-4.5F, -1F, -4.5F, 9F, 1F, 9F), ModelTransform.of(0F, -7F, 0F, 0F, 0F, 0F));
		ModelPartData p3 = p1.addChild("stick_r", ModelPartBuilder.create().uv(48, 0).cuboid(-0.5F, -0.5F, -7F, 1F, 1F, 7F).uv(32, 9).cuboid(-1F, -1F, -8.5F, 2F, 2F, 2F), ModelTransform.of(-3.5F, -8F, -1F, 0F, 0F, 0F));
		ModelPartData p4 = p1.addChild("stick_l", ModelPartBuilder.create().uv(48, 8).cuboid(-0.5F, -0.5F, -7F, 1F, 1F, 7F).uv(40, 9).cuboid(-1F, -1F, -8.5F, 2F, 2F, 2F), ModelTransform.of(3.5F, -8F, -1F, 0F, 0F, 0F));
		ModelPartData p5 = root.addChild("leg_r", ModelPartBuilder.create().uv(32, 0).cuboid(-1F, 0F, -1F, 2F, 7F, 2F), ModelTransform.of(-2F, 17F, 0F, 0F, 0F, 0F));
		ModelPartData p6 = root.addChild("leg_l", ModelPartBuilder.create().uv(40, 0).cuboid(-1F, 0F, -1F, 2F, 7F, 2F), ModelTransform.of(2F, 17F, 0F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 64, 64);
	}
	public static TexturedModelData noteWraith() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("float", ModelPartBuilder.create(), ModelTransform.of(0F, 9F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = p1.addChild("head", ModelPartBuilder.create().uv(20, 0).cuboid(-3F, -2F, -2F, 6F, 4F, 4F), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p3 = p2.addChild("stem", ModelPartBuilder.create().uv(0, 0).cuboid(2F, -11F, -0.5F, 1F, 10F, 1F), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p4 = p3.addChild("flag", ModelPartBuilder.create().uv(50, 0).cuboid(0F, 0F, 0F, 4F, 5F, 0F), ModelTransform.of(3F, -11F, 0F, 0F, 0F, 0F));
		ModelPartData p5 = p1.addChild("tail", ModelPartBuilder.create().uv(4, 0).cuboid(-2.5F, 0F, -1.5F, 5F, 7F, 3F), ModelTransform.of(0F, 2F, 0F, 0F, 0F, 0F));
		ModelPartData p6 = p5.addChild("tail2", ModelPartBuilder.create().uv(40, 0).cuboid(-1.5F, 0F, -1F, 3F, 5F, 2F), ModelTransform.of(0F, 7F, 0F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 64, 32);
	}
	public static TexturedModelData dreamer() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("float", ModelPartBuilder.create(), ModelTransform.of(0F, 12F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = p1.addChild("body", ModelPartBuilder.create().uv(0, 0).cuboid(-2F, -2F, -4F, 4F, 4F, 8F), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p3 = p2.addChild("head", ModelPartBuilder.create().uv(0, 12).cuboid(-2.5F, -2.5F, -3F, 5F, 5F, 3F), ModelTransform.of(0F, 0F, -4F, 0F, 0F, 0F));
		ModelPartData p4 = p3.addChild("ant_r", ModelPartBuilder.create().uv(16, 12).cuboid(-0.5F, -4F, -0.5F, 1F, 4F, 1F), ModelTransform.of(-1.5F, -2.5F, -2F, -0.6F, 0F, -0.4F));
		ModelPartData p5 = p3.addChild("ant_l", ModelPartBuilder.create().uv(20, 12).cuboid(-0.5F, -4F, -0.5F, 1F, 4F, 1F), ModelTransform.of(1.5F, -2.5F, -2F, -0.6F, 0F, 0.4F));
		ModelPartData p6 = p2.addChild("wing_l", ModelPartBuilder.create().uv(24, 0).cuboid(0F, 0F, -5F, 10F, 0F, 10F), ModelTransform.of(2F, -2F, 0F, 0F, 0F, -0.35F));
		ModelPartData p7 = p2.addChild("wing_r", ModelPartBuilder.create().uv(24, 10).cuboid(-10F, 0F, -5F, 10F, 0F, 10F), ModelTransform.of(-2F, -2F, 0F, 0F, 0F, 0.35F));
		return TexturedModelData.of(data, 64, 64);
	}
	public static TexturedModelData mimic() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("base", ModelPartBuilder.create().uv(0, 0).cuboid(-7F, -9F, -7F, 14F, 9F, 14F), ModelTransform.of(0F, 21F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = p1.addChild("lid", ModelPartBuilder.create().uv(56, 0).cuboid(-7F, -5F, -14F, 14F, 5F, 14F), ModelTransform.of(0F, -9F, 7F, -0.35F, 0F, 0F));
		ModelPartData p3 = p2.addChild("teeth_top", ModelPartBuilder.create().uv(56, 19).cuboid(-6.5F, 0F, -13.5F, 13F, 2F, 13F), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p4 = p1.addChild("teeth_bottom", ModelPartBuilder.create().uv(0, 23).cuboid(-6.5F, -2F, -6.5F, 13F, 2F, 13F), ModelTransform.of(0F, -9F, 0F, 0F, 0F, 0F));
		ModelPartData p5 = p1.addChild("tongue", ModelPartBuilder.create().uv(52, 34).cuboid(-2F, -1F, -6F, 4F, 1F, 7F), ModelTransform.of(0F, -9F, 0F, 0.12F, 0F, 0F));
		ModelPartData p6 = root.addChild("leg_fl", ModelPartBuilder.create().uv(112, 0).cuboid(-1.5F, 0F, -1.5F, 3F, 3F, 3F), ModelTransform.of(5F, 21F, -5F, 0F, 0F, 0F));
		ModelPartData p7 = root.addChild("leg_br", ModelPartBuilder.create().uv(112, 6).cuboid(-1.5F, 0F, -1.5F, 3F, 3F, 3F), ModelTransform.of(-5F, 21F, 5F, 0F, 0F, 0F));
		ModelPartData p8 = root.addChild("leg_fr", ModelPartBuilder.create().uv(112, 12).cuboid(-1.5F, 0F, -1.5F, 3F, 3F, 3F), ModelTransform.of(-5F, 21F, -5F, 0F, 0F, 0F));
		ModelPartData p9 = root.addChild("leg_bl", ModelPartBuilder.create().uv(112, 18).cuboid(-1.5F, 0F, -1.5F, 3F, 3F, 3F), ModelTransform.of(5F, 21F, 5F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 128, 64);
	}
	public static TexturedModelData cauldronCrawler() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("pot", ModelPartBuilder.create().uv(0, 0).cuboid(-5.5F, -9F, -5.5F, 11F, 9F, 11F), ModelTransform.of(0F, 20F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = p1.addChild("rim", ModelPartBuilder.create().uv(0, 20).cuboid(-6F, -1F, -6F, 12F, 1F, 12F), ModelTransform.of(0F, -9F, 0F, 0F, 0F, 0F));
		ModelPartData p3 = p1.addChild("bubbles", ModelPartBuilder.create().uv(44, 12).cuboid(-1F, -2F, -1F, 2F, 2F, 2F).uv(60, 0).cuboid(2F, -1.5F, 1F, 1F, 1F, 1F).uv(60, 2).cuboid(-3F, -1F, 2F, 1F, 1F, 1F), ModelTransform.of(0F, -9.5F, 0F, 0F, 0F, 0F));
		ModelPartData p4 = root.addChild("leg_fl", ModelPartBuilder.create().uv(44, 0).cuboid(-1F, 0F, -1F, 2F, 4F, 2F), ModelTransform.of(4.5F, 20F, -4.5F, 0F, 0F, 0F));
		ModelPartData p5 = root.addChild("leg_br", ModelPartBuilder.create().uv(52, 0).cuboid(-1F, 0F, -1F, 2F, 4F, 2F), ModelTransform.of(-4.5F, 20F, 4.5F, 0F, 0F, 0F));
		ModelPartData p6 = root.addChild("leg_fr", ModelPartBuilder.create().uv(44, 6).cuboid(-1F, 0F, -1F, 2F, 4F, 2F), ModelTransform.of(-4.5F, 20F, -4.5F, 0F, 0F, 0F));
		ModelPartData p7 = root.addChild("leg_bl", ModelPartBuilder.create().uv(52, 6).cuboid(-1F, 0F, -1F, 2F, 4F, 2F), ModelTransform.of(4.5F, 20F, 4.5F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 64, 64);
	}
	public static TexturedModelData sculkCrawler() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("body", ModelPartBuilder.create().uv(0, 0).cuboid(-4F, -3F, -5F, 8F, 4F, 10F), ModelTransform.of(0F, 19F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = p1.addChild("head", ModelPartBuilder.create().uv(36, 0).cuboid(-3F, -2F, -4F, 6F, 4F, 4F), ModelTransform.of(0F, -1F, -5F, 0F, 0F, 0F));
		ModelPartData p3 = p1.addChild("leg_l0", ModelPartBuilder.create().uv(36, 8).cuboid(0F, -0.5F, -0.5F, 7F, 1F, 1F), ModelTransform.of(4F, 0.5F, -3.5F, 0F, 0F, 0.5F));
		ModelPartData p4 = p1.addChild("leg_r0", ModelPartBuilder.create().uv(36, 10).cuboid(-7F, -0.5F, -0.5F, 7F, 1F, 1F), ModelTransform.of(-4F, 0.5F, -3.5F, 0F, 0F, -0.5F));
		ModelPartData p5 = p1.addChild("leg_l1", ModelPartBuilder.create().uv(36, 12).cuboid(0F, -0.5F, -0.5F, 7F, 1F, 1F), ModelTransform.of(4F, 0.5F, 0F, 0F, 0F, 0.5F));
		ModelPartData p6 = p1.addChild("leg_r1", ModelPartBuilder.create().uv(0, 14).cuboid(-7F, -0.5F, -0.5F, 7F, 1F, 1F), ModelTransform.of(-4F, 0.5F, 0F, 0F, 0F, -0.5F));
		ModelPartData p7 = p1.addChild("leg_l2", ModelPartBuilder.create().uv(16, 14).cuboid(0F, -0.5F, -0.5F, 7F, 1F, 1F), ModelTransform.of(4F, 0.5F, 3.5F, 0F, 0F, 0.5F));
		ModelPartData p8 = p1.addChild("leg_r2", ModelPartBuilder.create().uv(32, 14).cuboid(-7F, -0.5F, -0.5F, 7F, 1F, 1F), ModelTransform.of(-4F, 0.5F, 3.5F, 0F, 0F, -0.5F));
		return TexturedModelData.of(data, 64, 32);
	}
	public static TexturedModelData echoShade() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("float", ModelPartBuilder.create(), ModelTransform.of(0F, 10F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = p1.addChild("body", ModelPartBuilder.create().uv(24, 0).cuboid(-3F, -8F, -2F, 6F, 8F, 4F), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p3 = p2.addChild("head", ModelPartBuilder.create().uv(0, 0).cuboid(-3F, -6F, -3F, 6F, 6F, 6F), ModelTransform.of(0F, -8F, 0F, 0F, 0F, 0F));
		ModelPartData p4 = p2.addChild("tail", ModelPartBuilder.create().uv(44, 0).cuboid(-2.5F, 0F, -1.5F, 5F, 6F, 3F), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p5 = p4.addChild("tail2", ModelPartBuilder.create().uv(0, 12).cuboid(-1.5F, 0F, -1F, 3F, 5F, 2F), ModelTransform.of(0F, 6F, 0F, 0F, 0F, 0F));
		ModelPartData p6 = p2.addChild("arm_r", ModelPartBuilder.create().uv(44, 9).cuboid(-2F, 0F, -1F, 2F, 7F, 2F), ModelTransform.of(-3F, -7F, 0F, 0F, 0F, 0F));
		ModelPartData p7 = p2.addChild("arm_l", ModelPartBuilder.create().uv(52, 9).cuboid(0F, 0F, -1F, 2F, 7F, 2F), ModelTransform.of(3F, -7F, 0F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 64, 32);
	}
	public static TexturedModelData hollowVillager() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("body", ModelPartBuilder.create().uv(32, 0).cuboid(-4F, -12F, -3F, 8F, 12F, 6F), ModelTransform.of(0F, 18F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = p1.addChild("head", ModelPartBuilder.create().uv(0, 0).cuboid(-4F, -10F, -4F, 8F, 10F, 8F), ModelTransform.of(0F, -12F, 0F, 0F, 0F, 0F));
		ModelPartData p3 = p2.addChild("nose", ModelPartBuilder.create().uv(56, 18).cuboid(-1F, -1F, -2F, 2F, 4F, 2F), ModelTransform.of(0F, -3F, -4F, 0F, 0F, 0F));
		ModelPartData p4 = p1.addChild("arm_r", ModelPartBuilder.create().uv(0, 18).cuboid(-3F, 0F, -1.5F, 3F, 10F, 3F), ModelTransform.of(-4F, -11F, 0F, 0F, 0F, 0F));
		ModelPartData p5 = p1.addChild("arm_l", ModelPartBuilder.create().uv(12, 18).cuboid(0F, 0F, -1.5F, 3F, 10F, 3F), ModelTransform.of(4F, -11F, 0F, 0F, 0F, 0F));
		ModelPartData p6 = root.addChild("leg_r", ModelPartBuilder.create().uv(24, 18).cuboid(-2F, 0F, -2F, 4F, 6F, 4F), ModelTransform.of(-2F, 18F, 0F, 0F, 0F, 0F));
		ModelPartData p7 = root.addChild("leg_l", ModelPartBuilder.create().uv(40, 18).cuboid(-2F, 0F, -2F, 4F, 6F, 4F), ModelTransform.of(2F, 18F, 0F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 64, 64);
	}
	public static TexturedModelData shadowHound() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("body", ModelPartBuilder.create().uv(0, 0).cuboid(-3F, -3F, -6F, 6F, 6F, 12F), ModelTransform.of(0F, 14F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = p1.addChild("head", ModelPartBuilder.create().uv(36, 0).cuboid(-3F, -3F, -5F, 6F, 6F, 5F), ModelTransform.of(0F, -2F, -6F, 0F, 0F, 0F));
		ModelPartData p3 = p2.addChild("snout", ModelPartBuilder.create().uv(24, 18).cuboid(-1.5F, -0.5F, -3F, 3F, 3F, 3F), ModelTransform.of(0F, 1F, -5F, 0F, 0F, 0F));
		ModelPartData p4 = p2.addChild("ear_r", ModelPartBuilder.create().uv(58, 0).cuboid(-1F, -3F, 0F, 2F, 3F, 1F), ModelTransform.of(-2F, -3F, -2F, 0F, 0F, 0F));
		ModelPartData p5 = p2.addChild("ear_l", ModelPartBuilder.create().uv(58, 4).cuboid(-1F, -3F, 0F, 2F, 3F, 1F), ModelTransform.of(2F, -3F, -2F, 0F, 0F, 0F));
		ModelPartData p6 = p1.addChild("tail", ModelPartBuilder.create().uv(36, 11).cuboid(-1F, -1F, 0F, 2F, 2F, 8F), ModelTransform.of(0F, -2F, 6F, 0.6F, 0F, 0F));
		ModelPartData p7 = root.addChild("leg_fl", ModelPartBuilder.create().uv(56, 11).cuboid(-1F, 0F, -1F, 2F, 7F, 2F), ModelTransform.of(2F, 17F, -4F, 0F, 0F, 0F));
		ModelPartData p8 = root.addChild("leg_br", ModelPartBuilder.create().uv(0, 18).cuboid(-1F, 0F, -1F, 2F, 7F, 2F), ModelTransform.of(-2F, 17F, 4F, 0F, 0F, 0F));
		ModelPartData p9 = root.addChild("leg_fr", ModelPartBuilder.create().uv(8, 18).cuboid(-1F, 0F, -1F, 2F, 7F, 2F), ModelTransform.of(-2F, 17F, -4F, 0F, 0F, 0F));
		ModelPartData p10 = root.addChild("leg_bl", ModelPartBuilder.create().uv(16, 18).cuboid(-1F, 0F, -1F, 2F, 7F, 2F), ModelTransform.of(2F, 17F, 4F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 64, 32);
	}
	public static TexturedModelData titanling() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("body", ModelPartBuilder.create().uv(0, 0).cuboid(-4F, -4F, -4F, 8F, 5F, 8F), ModelTransform.of(0F, 20F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = p1.addChild("spikes", ModelPartBuilder.create().uv(40, 0).cuboid(-3F, -3F, -1F, 2F, 3F, 2F).uv(48, 0).cuboid(1F, -3F, 0F, 2F, 3F, 2F).uv(32, 0).cuboid(-1F, -4F, 2F, 2F, 4F, 2F), ModelTransform.of(0F, -4F, 0F, 0F, 0F, 0F));
		ModelPartData p3 = root.addChild("leg_fl", ModelPartBuilder.create().uv(56, 0).cuboid(-1F, 0F, -1F, 2F, 3F, 2F), ModelTransform.of(3F, 21F, -3F, 0F, 0F, 0F));
		ModelPartData p4 = root.addChild("leg_br", ModelPartBuilder.create().uv(40, 5).cuboid(-1F, 0F, -1F, 2F, 3F, 2F), ModelTransform.of(-3F, 21F, 3F, 0F, 0F, 0F));
		ModelPartData p5 = root.addChild("leg_fr", ModelPartBuilder.create().uv(48, 5).cuboid(-1F, 0F, -1F, 2F, 3F, 2F), ModelTransform.of(-3F, 21F, -3F, 0F, 0F, 0F));
		ModelPartData p6 = root.addChild("leg_bl", ModelPartBuilder.create().uv(56, 5).cuboid(-1F, 0F, -1F, 2F, 3F, 2F), ModelTransform.of(3F, 21F, 3F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 64, 32);
	}
	public static TexturedModelData titan() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("torso", ModelPartBuilder.create().uv(48, 0).cuboid(-8F, -14F, -5F, 16F, 14F, 10F), ModelTransform.of(0F, 10F, 0F, 0.25F, 0F, 0F));
		ModelPartData p2 = p1.addChild("head", ModelPartBuilder.create().uv(48, 24).cuboid(-4F, -5F, -6F, 8F, 6F, 7F), ModelTransform.of(0F, -13F, -2F, 0F, 0F, 0F));
		ModelPartData p3 = p2.addChild("horn_r", ModelPartBuilder.create().uv(78, 24).cuboid(-1F, -5F, -1F, 2F, 5F, 2F), ModelTransform.of(-3F, -4F, -3F, -0.3F, 0F, -0.4F));
		ModelPartData p4 = p2.addChild("horn_l", ModelPartBuilder.create().uv(86, 24).cuboid(-1F, -5F, -1F, 2F, 5F, 2F), ModelTransform.of(3F, -4F, -3F, -0.3F, 0F, 0.4F));
		ModelPartData p5 = p1.addChild("shoulder_r", ModelPartBuilder.create().uv(0, 26).cuboid(-5F, -3F, -4F, 7F, 5F, 8F), ModelTransform.of(-8F, -13F, 0F, 0F, 0F, 0F));
		ModelPartData p6 = p1.addChild("shoulder_l", ModelPartBuilder.create().uv(30, 37).cuboid(-2F, -3F, -4F, 7F, 5F, 8F), ModelTransform.of(8F, -13F, 0F, 0F, 0F, 0F));
		ModelPartData p7 = root.addChild("arm_r", ModelPartBuilder.create().uv(0, 0).cuboid(-5F, -2F, -3F, 6F, 20F, 6F), ModelTransform.of(-11F, -2F, 0F, 0F, 0F, 0F));
		ModelPartData p8 = p7.addChild("fist_r", ModelPartBuilder.create().uv(60, 37).cuboid(-5.5F, 18F, -3.5F, 7F, 5F, 7F), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p9 = root.addChild("arm_l", ModelPartBuilder.create().uv(24, 0).cuboid(-1F, -2F, -3F, 6F, 20F, 6F), ModelTransform.of(11F, -2F, 0F, 0F, 0F, 0F));
		ModelPartData p10 = p9.addChild("fist_l", ModelPartBuilder.create().uv(0, 39).cuboid(-1.5F, 18F, -3.5F, 7F, 5F, 7F), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p11 = root.addChild("leg_r", ModelPartBuilder.create().uv(100, 0).cuboid(-3F, 0F, -3F, 6F, 14F, 6F), ModelTransform.of(-4F, 10F, 0F, 0F, 0F, 0F));
		ModelPartData p12 = root.addChild("leg_l", ModelPartBuilder.create().uv(100, 20).cuboid(-3F, 0F, -3F, 6F, 14F, 6F), ModelTransform.of(4F, 10F, 0F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 128, 128);
	}
	public static TexturedModelData titanAura() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("torso", ModelPartBuilder.create().uv(48, 0).cuboid(-8F, -14F, -5F, 16F, 14F, 10F, new Dilation(0.6F)), ModelTransform.of(0F, 10F, 0F, 0.25F, 0F, 0F));
		ModelPartData p2 = p1.addChild("head", ModelPartBuilder.create().uv(48, 24).cuboid(-4F, -5F, -6F, 8F, 6F, 7F, new Dilation(0.6F)), ModelTransform.of(0F, -13F, -2F, 0F, 0F, 0F));
		ModelPartData p3 = p2.addChild("horn_r", ModelPartBuilder.create().uv(78, 24).cuboid(-1F, -5F, -1F, 2F, 5F, 2F, new Dilation(0.6F)), ModelTransform.of(-3F, -4F, -3F, -0.3F, 0F, -0.4F));
		ModelPartData p4 = p2.addChild("horn_l", ModelPartBuilder.create().uv(86, 24).cuboid(-1F, -5F, -1F, 2F, 5F, 2F, new Dilation(0.6F)), ModelTransform.of(3F, -4F, -3F, -0.3F, 0F, 0.4F));
		ModelPartData p5 = p1.addChild("shoulder_r", ModelPartBuilder.create().uv(0, 26).cuboid(-5F, -3F, -4F, 7F, 5F, 8F, new Dilation(0.6F)), ModelTransform.of(-8F, -13F, 0F, 0F, 0F, 0F));
		ModelPartData p6 = p1.addChild("shoulder_l", ModelPartBuilder.create().uv(30, 37).cuboid(-2F, -3F, -4F, 7F, 5F, 8F, new Dilation(0.6F)), ModelTransform.of(8F, -13F, 0F, 0F, 0F, 0F));
		ModelPartData p7 = root.addChild("arm_r", ModelPartBuilder.create().uv(0, 0).cuboid(-5F, -2F, -3F, 6F, 20F, 6F, new Dilation(0.6F)), ModelTransform.of(-11F, -2F, 0F, 0F, 0F, 0F));
		ModelPartData p8 = p7.addChild("fist_r", ModelPartBuilder.create().uv(60, 37).cuboid(-5.5F, 18F, -3.5F, 7F, 5F, 7F, new Dilation(0.6F)), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p9 = root.addChild("arm_l", ModelPartBuilder.create().uv(24, 0).cuboid(-1F, -2F, -3F, 6F, 20F, 6F, new Dilation(0.6F)), ModelTransform.of(11F, -2F, 0F, 0F, 0F, 0F));
		ModelPartData p10 = p9.addChild("fist_l", ModelPartBuilder.create().uv(0, 39).cuboid(-1.5F, 18F, -3.5F, 7F, 5F, 7F, new Dilation(0.6F)), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p11 = root.addChild("leg_r", ModelPartBuilder.create().uv(100, 0).cuboid(-3F, 0F, -3F, 6F, 14F, 6F, new Dilation(0.6F)), ModelTransform.of(-4F, 10F, 0F, 0F, 0F, 0F));
		ModelPartData p12 = root.addChild("leg_l", ModelPartBuilder.create().uv(100, 20).cuboid(-3F, 0F, -3F, 6F, 14F, 6F, new Dilation(0.6F)), ModelTransform.of(4F, 10F, 0F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 128, 128);
	}
	public static TexturedModelData knight() {
		ModelData data = BipedEntityModel.getModelData(Dilation.NONE, 0.0F);
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.getChild("head");
		ModelPartData p2 = p1.addChild("crest", ModelPartBuilder.create().uv(20, 32).cuboid(-0.5F, -12F, -2F, 1F, 5F, 7F), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p3 = root.getChild("hat");
		ModelPartData p4 = root.getChild("body");
		ModelPartData p5 = p4.addChild("cape", ModelPartBuilder.create().uv(0, 32).cuboid(-4.5F, 0F, 0F, 9F, 20F, 1F), ModelTransform.of(0F, 0.5F, 2.2F, 0F, 0F, 0F));
		ModelPartData p6 = p4.addChild("skirt", ModelPartBuilder.create().uv(36, 32).cuboid(-4.5F, 10F, -2.5F, 9F, 5F, 5F), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p7 = root.getChild("right_arm");
		ModelPartData p8 = p7.addChild("pauldron_r", ModelPartBuilder.create().uv(36, 42).cuboid(-4F, -3.5F, -3F, 5F, 3F, 6F), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p9 = root.getChild("left_arm");
		ModelPartData p10 = p9.addChild("pauldron_l", ModelPartBuilder.create().uv(20, 51).cuboid(-1F, -3.5F, -3F, 5F, 3F, 6F), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p11 = root.getChild("right_leg");
		return TexturedModelData.of(data, 64, 64);
	}
	public static TexturedModelData darkMantle() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("hood", ModelPartBuilder.create().uv(22, 0).cuboid(-4F, -8F, -4F, 8F, 8F, 8F, new Dilation(0.65F)), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p2 = root.addChild("robe", ModelPartBuilder.create().uv(22, 16).cuboid(-4F, 0F, -2F, 8F, 12F, 4F, new Dilation(0.6F)), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		ModelPartData p3 = root.addChild("cape", ModelPartBuilder.create().uv(0, 0).cuboid(-5F, 0F, -0.5F, 10F, 19F, 1F), ModelTransform.of(0F, 0.3F, 2.9F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 64, 64);
	}
	public static TexturedModelData darkForm() {
		ModelData data = new ModelData();
		ModelPartData root = data.getRoot();
		ModelPartData p1 = root.addChild("cape", ModelPartBuilder.create().uv(0, 0).cuboid(-5F, 0F, -0.5F, 10F, 17F, 1F), ModelTransform.of(0F, 0.3F, 2.6F, 0F, 0F, 0F));
		ModelPartData p2 = root.addChild("eyes", ModelPartBuilder.create().uv(22, 0).cuboid(-4F, -8F, -4.15F, 8F, 8F, 0F), ModelTransform.of(0F, 0F, 0F, 0F, 0F, 0F));
		return TexturedModelData.of(data, 64, 32);
	}

	public static final PartAnim[] BOOKLING = {
			new PartAnim("body", PartAnim.WOBBLE, 0F, 0.7F),
			new PartAnim("body/ribbon", PartAnim.TAIL, 0F, 0.8F),
			new PartAnim("leg_r", PartAnim.LEG, 0F, 1F),
			new PartAnim("leg_l", PartAnim.LEG, 3.1416F, 1F)
	};
	public static final PartAnim[] INK_WISP = {
			new PartAnim("float", PartAnim.BOB, 0F, 1.3F),
			new PartAnim("float/head", PartAnim.HEAD, 0F, 1F),
			new PartAnim("float/head/tail1", PartAnim.TAIL, 0F, 1F),
			new PartAnim("float/head/tail1/tail2", PartAnim.TAIL, 1F, 1F),
			new PartAnim("float/head/tail1/tail2/tail3", PartAnim.TAIL, 2F, 1F),
			new PartAnim("float/head/tail1/tail2/tail3/tip", PartAnim.TAIL, 3F, 1F)
	};
	public static final PartAnim[] CINDER_SMITH = {
			new PartAnim("body/head", PartAnim.HEAD, 0F, 1F),
			new PartAnim("body/arm_r", PartAnim.ARM_ATTACK, 0F, 1F),
			new PartAnim("body/arm_l", PartAnim.ARM, 3.1416F, 1F),
			new PartAnim("leg_r", PartAnim.LEG, 0F, 1F),
			new PartAnim("leg_l", PartAnim.LEG, 3.1416F, 1F)
	};
	public static final PartAnim[] EMBER_SPRITE = {
			new PartAnim("float", PartAnim.BOB, 0F, 1.5F),
			new PartAnim("float/core", PartAnim.HEAD, 0F, 1F),
			new PartAnim("float/ring", PartAnim.SPIN, 0F, 1F),
			new PartAnim("float/flame", PartAnim.TAIL, 0F, 1F),
			new PartAnim("float/flame/flame2", PartAnim.TAIL, 1F, 1F),
			new PartAnim("float/flame/flame2/flame3", PartAnim.TAIL, 2F, 1F)
	};
	public static final PartAnim[] THORNLING = {
			new PartAnim("body", PartAnim.SWAY, 0F, 0.5F),
			new PartAnim("body/head", PartAnim.HEAD, 0F, 1F),
			new PartAnim("body/head/crown", PartAnim.SWAY, 0F, 0.6F),
			new PartAnim("body/arm_r", PartAnim.ARM, 0F, 1F),
			new PartAnim("body/arm_l", PartAnim.ARM, 3.1416F, 1F),
			new PartAnim("leg_r", PartAnim.LEG, 0F, 1F),
			new PartAnim("leg_l", PartAnim.LEG, 3.1416F, 1F)
	};
	public static final PartAnim[] SPORECAP = {
			new PartAnim("stalk", PartAnim.WOBBLE, 0F, 0.6F),
			new PartAnim("stalk/cap", PartAnim.HEAD, 0F, 0.4F),
			new PartAnim("leg_r", PartAnim.LEG, 0F, 1F),
			new PartAnim("leg_l", PartAnim.LEG, 3.1416F, 1F)
	};
	public static final PartAnim[] COGWALKER = {
			new PartAnim("body/head", PartAnim.HEAD, 0F, 1F),
			new PartAnim("body/gear", PartAnim.SPIN_Z, 0F, 1F),
			new PartAnim("body/arm_r", PartAnim.ARM_ATTACK, 0F, 1F),
			new PartAnim("body/arm_l", PartAnim.ARM, 3.1416F, 1F),
			new PartAnim("leg_r", PartAnim.LEG, 0F, 1F),
			new PartAnim("leg_l", PartAnim.LEG, 3.1416F, 1F)
	};
	public static final PartAnim[] SPARKBUG = {
			new PartAnim("body/head", PartAnim.HEAD, 0F, 1F),
			new PartAnim("body/head/ant_r", PartAnim.ANTENNA, 0F, 1F),
			new PartAnim("body/head/ant_l", PartAnim.ANTENNA, 3.1416F, 1F),
			new PartAnim("body/leg_l0", PartAnim.LEG_SIDE, 1.5708F, 1F),
			new PartAnim("body/leg_r0", PartAnim.LEG_SIDE, 0F, 1F),
			new PartAnim("body/leg_l1", PartAnim.LEG_SIDE, 4.7124F, 1F),
			new PartAnim("body/leg_r1", PartAnim.LEG_SIDE, 3.1416F, 1F),
			new PartAnim("body/leg_l2", PartAnim.LEG_SIDE, 7.854F, 1F),
			new PartAnim("body/leg_r2", PartAnim.LEG_SIDE, 6.2832F, 1F)
	};
	public static final PartAnim[] DRUMLING = {
			new PartAnim("drum", PartAnim.WOBBLE, 0F, 0.5F),
			new PartAnim("drum/stick_r", PartAnim.DRUM, 0F, 1F),
			new PartAnim("drum/stick_l", PartAnim.DRUM, 3.1416F, 1F),
			new PartAnim("leg_r", PartAnim.LEG, 0F, 1F),
			new PartAnim("leg_l", PartAnim.LEG, 3.1416F, 1F)
	};
	public static final PartAnim[] NOTE_WRAITH = {
			new PartAnim("float", PartAnim.BOB, 0F, 1.5F),
			new PartAnim("float/head", PartAnim.HEAD, 0F, 1F),
			new PartAnim("float/head/stem/flag", PartAnim.SWAY, 0F, 1.5F),
			new PartAnim("float/tail", PartAnim.TAIL, 0F, 1F),
			new PartAnim("float/tail/tail2", PartAnim.TAIL, 1.2F, 1F)
	};
	public static final PartAnim[] DREAMER = {
			new PartAnim("float", PartAnim.BOB, 0F, 1.2F),
			new PartAnim("float/body/head", PartAnim.HEAD, 0F, 1F),
			new PartAnim("float/body/head/ant_r", PartAnim.ANTENNA, 0F, 1F),
			new PartAnim("float/body/head/ant_l", PartAnim.ANTENNA, 3.1416F, 1F),
			new PartAnim("float/body/wing_l", PartAnim.WING, 0F, 1F),
			new PartAnim("float/body/wing_r", PartAnim.WING, 0F, -1F)
	};
	public static final PartAnim[] MIMIC = {
			new PartAnim("base/lid", PartAnim.JAW, 0F, 1F),
			new PartAnim("base/tongue", PartAnim.WOBBLE, 0F, 2F),
			new PartAnim("leg_fl", PartAnim.LEG, 0F, 1F),
			new PartAnim("leg_br", PartAnim.LEG, 0F, 1F),
			new PartAnim("leg_fr", PartAnim.LEG, 3.1416F, 1F),
			new PartAnim("leg_bl", PartAnim.LEG, 3.1416F, 1F)
	};
	public static final PartAnim[] CAULDRON_CRAWLER = {
			new PartAnim("pot", PartAnim.WOBBLE, 0F, 0.4F),
			new PartAnim("pot/bubbles", PartAnim.BOB, 0F, 0.8F),
			new PartAnim("leg_fl", PartAnim.LEG, 0F, 1F),
			new PartAnim("leg_br", PartAnim.LEG, 0F, 1F),
			new PartAnim("leg_fr", PartAnim.LEG, 3.1416F, 1F),
			new PartAnim("leg_bl", PartAnim.LEG, 3.1416F, 1F)
	};
	public static final PartAnim[] SCULK_CRAWLER = {
			new PartAnim("body/head", PartAnim.HEAD, 0F, 1F),
			new PartAnim("body/leg_l0", PartAnim.LEG_SIDE, 1.5708F, 1F),
			new PartAnim("body/leg_r0", PartAnim.LEG_SIDE, 0F, 1F),
			new PartAnim("body/leg_l1", PartAnim.LEG_SIDE, 4.7124F, 1F),
			new PartAnim("body/leg_r1", PartAnim.LEG_SIDE, 3.1416F, 1F),
			new PartAnim("body/leg_l2", PartAnim.LEG_SIDE, 7.854F, 1F),
			new PartAnim("body/leg_r2", PartAnim.LEG_SIDE, 6.2832F, 1F)
	};
	public static final PartAnim[] ECHO_SHADE = {
			new PartAnim("float", PartAnim.BOB, 0F, 1.5F),
			new PartAnim("float/body/head", PartAnim.HEAD, 0F, 1F),
			new PartAnim("float/body/tail", PartAnim.TAIL, 0F, 1F),
			new PartAnim("float/body/tail/tail2", PartAnim.TAIL, 1F, 1F),
			new PartAnim("float/body/arm_r", PartAnim.ARM, 0F, 1F),
			new PartAnim("float/body/arm_l", PartAnim.ARM, 3.1416F, 1F)
	};
	public static final PartAnim[] HOLLOW_VILLAGER = {
			new PartAnim("body/head", PartAnim.HEAD, 0F, 1F),
			new PartAnim("body/arm_r", PartAnim.ARM, 0F, 1F),
			new PartAnim("body/arm_l", PartAnim.ARM, 3.1416F, 1F),
			new PartAnim("leg_r", PartAnim.LEG, 0F, 1F),
			new PartAnim("leg_l", PartAnim.LEG, 3.1416F, 1F)
	};
	public static final PartAnim[] SHADOW_HOUND = {
			new PartAnim("body/head", PartAnim.HEAD, 0F, 1F),
			new PartAnim("body/head/ear_r", PartAnim.ANTENNA, 0F, 0.6F),
			new PartAnim("body/head/ear_l", PartAnim.ANTENNA, 3.1416F, 0.6F),
			new PartAnim("body/tail", PartAnim.TAIL, 0F, 1F),
			new PartAnim("leg_fl", PartAnim.LEG, 0F, 1F),
			new PartAnim("leg_br", PartAnim.LEG, 0F, 1F),
			new PartAnim("leg_fr", PartAnim.LEG, 3.1416F, 1F),
			new PartAnim("leg_bl", PartAnim.LEG, 3.1416F, 1F)
	};
	public static final PartAnim[] TITANLING = {
			new PartAnim("body", PartAnim.WOBBLE, 0F, 0.8F),
			new PartAnim("leg_fl", PartAnim.LEG, 0F, 1F),
			new PartAnim("leg_br", PartAnim.LEG, 0F, 1F),
			new PartAnim("leg_fr", PartAnim.LEG, 3.1416F, 1F),
			new PartAnim("leg_bl", PartAnim.LEG, 3.1416F, 1F)
	};
	public static final PartAnim[] TITAN = {
			new PartAnim("torso", PartAnim.WOBBLE, 0F, 0.3F),
			new PartAnim("torso/head", PartAnim.HEAD, 0F, 0.6F),
			new PartAnim("arm_r", PartAnim.ARM_ATTACK, 0F, 1F),
			new PartAnim("arm_l", PartAnim.ARM_ATTACK, 3.1416F, 1F),
			new PartAnim("leg_r", PartAnim.LEG, 0F, 0.6F),
			new PartAnim("leg_l", PartAnim.LEG, 3.1416F, 0.6F)
	};
	public static final PartAnim[] KNIGHT = {
			new PartAnim("body/cape", PartAnim.CAPE, 0F, 1F)
	};
	public static final PartAnim[] DARK_MANTLE = new PartAnim[0];
	public static final PartAnim[] DARK_FORM = new PartAnim[0];

	public static TexturedModelData create(String id) {
		switch (id) {
			case "bookling": return bookling();
			case "ink_wisp": return inkWisp();
			case "cinder_smith": return cinderSmith();
			case "ember_sprite": return emberSprite();
			case "thornling": return thornling();
			case "sporecap": return sporecap();
			case "cogwalker": return cogwalker();
			case "sparkbug": return sparkbug();
			case "drumling": return drumling();
			case "note_wraith": return noteWraith();
			case "dreamer": return dreamer();
			case "mimic": return mimic();
			case "cauldron_crawler": return cauldronCrawler();
			case "sculk_crawler": return sculkCrawler();
			case "echo_shade": return echoShade();
			case "hollow_villager": return hollowVillager();
			case "shadow_hound": return shadowHound();
			case "titanling": return titanling();
			case "titan": return titan();
			case "knight": return knight();
			case "dark_mantle": return darkMantle();
			case "dark_form": return darkForm();
			case "titan_aura": return titanAura();
			default: throw new IllegalArgumentException("Unknown model " + id);
		}
	}

	public static PartAnim[] anims(String id) {
		switch (id) {
			case "bookling": return BOOKLING;
			case "ink_wisp": return INK_WISP;
			case "cinder_smith": return CINDER_SMITH;
			case "ember_sprite": return EMBER_SPRITE;
			case "thornling": return THORNLING;
			case "sporecap": return SPORECAP;
			case "cogwalker": return COGWALKER;
			case "sparkbug": return SPARKBUG;
			case "drumling": return DRUMLING;
			case "note_wraith": return NOTE_WRAITH;
			case "dreamer": return DREAMER;
			case "mimic": return MIMIC;
			case "cauldron_crawler": return CAULDRON_CRAWLER;
			case "sculk_crawler": return SCULK_CRAWLER;
			case "echo_shade": return ECHO_SHADE;
			case "hollow_villager": return HOLLOW_VILLAGER;
			case "shadow_hound": return SHADOW_HOUND;
			case "titanling": return TITANLING;
			case "titan": return TITAN;
			case "knight": return KNIGHT;
			case "dark_mantle": return DARK_MANTLE;
			case "dark_form": return DARK_FORM;
			default: return new PartAnim[0];
		}
	}
}
