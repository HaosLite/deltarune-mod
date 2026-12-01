package ru.danil.darkfountains.item;

import java.util.function.Supplier;

import net.minecraft.item.ArmorItem;
import net.minecraft.item.ArmorMaterial;
import net.minecraft.recipe.Ingredient;
import net.minecraft.sound.SoundEvent;
import net.minecraft.sound.SoundEvents;
import ru.danil.darkfountains.registry.ModItems;

/**
 * Материалы брони. Имя материала — это и имя текстуры слоя брони (assets/minecraft/textures/models/armor/...).
 */
public enum ModArmorMaterials implements ArmorMaterial {
	DARK_MANTLE("dark_mantle", 30, new int[] {2, 5, 6, 2}, 20, SoundEvents.ITEM_ARMOR_EQUIP_LEATHER, 1.0f, 0.0f,
			() -> Ingredient.ofItems(ModItems.DARK_SHARD)),
	DARK_PLATE("dark_plate", 40, new int[] {3, 6, 8, 3}, 10, SoundEvents.ITEM_ARMOR_EQUIP_NETHERITE, 2.0f, 0.0f,
			() -> Ingredient.EMPTY);

	private static final int[] BASE_DURABILITY = {13, 15, 16, 11};

	private final String name;
	private final int durabilityMultiplier;
	private final int[] protection; // ботинки, поножи, нагрудник, шлем
	private final int enchantability;
	private final SoundEvent equipSound;
	private final float toughness;
	private final float knockbackResistance;
	private final Supplier<Ingredient> repair;

	ModArmorMaterials(String name, int durabilityMultiplier, int[] protection, int enchantability, SoundEvent equipSound,
					  float toughness, float knockbackResistance, Supplier<Ingredient> repair) {
		this.name = name;
		this.durabilityMultiplier = durabilityMultiplier;
		this.protection = protection;
		this.enchantability = enchantability;
		this.equipSound = equipSound;
		this.toughness = toughness;
		this.knockbackResistance = knockbackResistance;
		this.repair = repair;
	}

	private static int index(ArmorItem.Type type) {
		return switch (type) {
			case BOOTS -> 0;
			case LEGGINGS -> 1;
			case CHESTPLATE -> 2;
			case HELMET -> 3;
		};
	}

	@Override
	public int getDurability(ArmorItem.Type type) {
		return BASE_DURABILITY[index(type)] * this.durabilityMultiplier;
	}

	@Override
	public int getProtection(ArmorItem.Type type) {
		return this.protection[index(type)];
	}

	@Override
	public int getEnchantability() {
		return this.enchantability;
	}

	@Override
	public SoundEvent getEquipSound() {
		return this.equipSound;
	}

	@Override
	public Ingredient getRepairIngredient() {
		return this.repair.get();
	}

	@Override
	public String getName() {
		return this.name;
	}

	@Override
	public float getToughness() {
		return this.toughness;
	}

	@Override
	public float getKnockbackResistance() {
		return this.knockbackResistance;
	}
}
