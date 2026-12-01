package ru.danil.darkfountains.util;

import net.minecraft.entity.Entity;
import net.minecraft.entity.EquipmentSlot;
import net.minecraft.entity.LivingEntity;
import ru.danil.darkfountains.ModConfig;
import ru.danil.darkfountains.registry.ModItems;

/**
 * Урон от тёмных существ (рыцарь, титаны, обитатели тёмных миров, тёмные снаряды) проходит через этот
 * помощник: тёмная мантия снижает его вдвое.
 */
public final class DarkDamage {
	private DarkDamage() {
	}

	public static boolean wearsMantle(LivingEntity entity) {
		return entity.getEquippedStack(EquipmentSlot.CHEST).isOf(ModItems.DARK_MANTLE);
	}

	public static float reduce(Entity target, float amount) {
		if (target instanceof LivingEntity living && wearsMantle(living)) {
			return amount * (1.0f - ModConfig.MANTLE_REDUCTION);
		}
		return amount;
	}
}
