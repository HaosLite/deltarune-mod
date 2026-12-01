package ru.danil.darkfountains.item;

import java.util.function.Supplier;

import net.minecraft.item.ToolMaterial;
import net.minecraft.recipe.Ingredient;
import ru.danil.darkfountains.registry.ModItems;

public enum ModToolMaterials implements ToolMaterial {
	/** Клинок Сумрачного рыцаря. */
	DUSK(4, 1800, 9.0f, 5.0f, 18, () -> Ingredient.ofItems(ModItems.DARK_SHARD)),
	/** Теневой клинок тёмного мира. */
	SHADOW(3, 700, 7.0f, 4.0f, 14, () -> Ingredient.ofItems(ModItems.DARK_SHARD)),
	/** Тёмный облик оружия игрока: сила берётся из исходного предмета. */
	DARK_FORM(3, 2000, 8.0f, 0.0f, 10, () -> Ingredient.EMPTY);

	private final int miningLevel;
	private final int durability;
	private final float miningSpeed;
	private final float attackDamage;
	private final int enchantability;
	private final Supplier<Ingredient> repair;

	ModToolMaterials(int miningLevel, int durability, float miningSpeed, float attackDamage, int enchantability, Supplier<Ingredient> repair) {
		this.miningLevel = miningLevel;
		this.durability = durability;
		this.miningSpeed = miningSpeed;
		this.attackDamage = attackDamage;
		this.enchantability = enchantability;
		this.repair = repair;
	}

	@Override
	public int getDurability() {
		return this.durability;
	}

	@Override
	public float getMiningSpeedMultiplier() {
		return this.miningSpeed;
	}

	@Override
	public float getAttackDamage() {
		return this.attackDamage;
	}

	@Override
	public int getMiningLevel() {
		return this.miningLevel;
	}

	@Override
	public int getEnchantability() {
		return this.enchantability;
	}

	@Override
	public Ingredient getRepairIngredient() {
		return this.repair.get();
	}
}
