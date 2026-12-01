package ru.danil.darkfountains.item;

import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.text.Text;
import net.minecraft.util.Hand;
import net.minecraft.util.TypedActionResult;
import net.minecraft.world.World;

/** Свиток света: лечит владельца и союзников рядом. В реальности это бумага. */
public class LightScrollItem extends TooltipItem {
	public LightScrollItem(Settings settings) {
		super(settings, "light_scroll", 2, true);
	}

	@Override
	public TypedActionResult<ItemStack> use(World world, PlayerEntity user, Hand hand) {
		ItemStack stack = user.getStackInHand(hand);
		if (world instanceof ServerWorld sw) {
			for (PlayerEntity p : sw.getEntitiesByClass(PlayerEntity.class, user.getBoundingBox().expand(6.0), PlayerEntity::isAlive)) {
				p.heal(6.0f);
				p.sendMessage(Text.translatable("message.darkfountains.scroll_heal"), true);
				sw.spawnParticles(ParticleTypes.END_ROD, p.getX(), p.getBodyY(0.5), p.getZ(), 12, 0.4, 0.6, 0.4, 0.02);
			}
			if (!user.getAbilities().creativeMode) {
				stack.decrement(1);
			}
		}
		world.playSound(null, user.getX(), user.getY(), user.getZ(), SoundEvents.BLOCK_AMETHYST_BLOCK_RESONATE, SoundCategory.PLAYERS, 1.0f, 1.2f);
		user.getItemCooldownManager().set(this, 40);
		return TypedActionResult.success(stack, world.isClient);
	}
}
