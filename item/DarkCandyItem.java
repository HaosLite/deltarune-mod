package ru.danil.darkfountains.item;

import net.minecraft.entity.LivingEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.world.World;

/** Тёмная конфета: мгновенно лечит. В реальности становится обычной конфетой. */
public class DarkCandyItem extends TooltipItem {
	public DarkCandyItem(Settings settings) {
		super(settings, "dark_candy", 2, false);
	}

	@Override
	public ItemStack finishUsing(ItemStack stack, World world, LivingEntity user) {
		ItemStack result = super.finishUsing(stack, world, user);
		if (world instanceof ServerWorld sw) {
			user.heal(8.0f);
			sw.spawnParticles(ParticleTypes.HEART, user.getX(), user.getBodyY(0.8), user.getZ(), 4, 0.3, 0.3, 0.3, 0.0);
		}
		return result;
	}
}
