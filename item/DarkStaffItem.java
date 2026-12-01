package ru.danil.darkfountains.item;

import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.util.Hand;
import net.minecraft.util.TypedActionResult;
import net.minecraft.world.World;
import ru.danil.darkfountains.entity.BoltKind;
import ru.danil.darkfountains.entity.DarkBoltEntity;

/** Тёмный посох: ПКМ выпускает тёмный снаряд. В реальности это обычная палка. */
public class DarkStaffItem extends TooltipItem {
	public DarkStaffItem(Settings settings) {
		super(settings, "dark_staff", 2, false);
	}

	@Override
	public TypedActionResult<ItemStack> use(World world, PlayerEntity user, Hand hand) {
		ItemStack stack = user.getStackInHand(hand);
		if (!world.isClient) {
			DarkBoltEntity bolt = new DarkBoltEntity(world, user, BoltKind.DARK, 5.0f);
			bolt.setVelocity(user, user.getPitch(), user.getYaw(), 0.0f, 1.6f, 0.5f);
			world.spawnEntity(bolt);
		}
		world.playSound(null, user.getX(), user.getY(), user.getZ(), SoundEvents.ENTITY_ILLUSIONER_CAST_SPELL, SoundCategory.PLAYERS, 0.7f, 1.3f);
		user.getItemCooldownManager().set(this, 16);
		return TypedActionResult.success(stack, world.isClient);
	}
}
