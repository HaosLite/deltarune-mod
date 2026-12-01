package ru.danil.darkfountains.item;

import net.minecraft.block.BlockState;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemUsageContext;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.text.Text;
import net.minecraft.util.ActionResult;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.World;
import ru.danil.darkfountains.block.DarkFountainBlock;
import ru.danil.darkfountains.registry.ModBlocks;
import ru.danil.darkfountains.world.DarkWorld;

/**
 * Общая логика «ключей» от фонтанов (нож и клинок рыцаря):
 * ПКМ по запечатанному — открыть, Shift + ПКМ по открытому — запечатать.
 * (Без Shift открытый фонтан обрабатывает сам блок — это вход в тёмный мир.)
 */
public final class FountainKeys {
	private FountainKeys() {
	}

	/** @return результат или {@code null}, если блок — не фонтан. */
	public static ActionResult use(ItemUsageContext context) {
		World world = context.getWorld();
		BlockPos pos = context.getBlockPos();
		BlockState state = world.getBlockState(pos);
		if (!state.isOf(ModBlocks.DARK_FOUNTAIN)) {
			return null;
		}
		if (world.isClient) {
			return ActionResult.SUCCESS;
		}
		PlayerEntity player = context.getPlayer();
		boolean open = state.get(DarkFountainBlock.OPEN);
		if (DarkWorld.isDarkWorld(world)) {
			if (player != null) {
				player.sendMessage(Text.translatable("message.darkfountains.cannot_close_here"), true);
			}
			return ActionResult.FAIL;
		}
		if (!open) {
			world.setBlockState(pos, state.with(DarkFountainBlock.OPEN, true));
			world.playSound(null, pos, SoundEvents.BLOCK_END_PORTAL_SPAWN, SoundCategory.BLOCKS, 0.6f, 0.6f);
			if (world instanceof ServerWorld sw) {
				sw.spawnParticles(ParticleTypes.SQUID_INK, pos.getX() + 0.5, pos.getY() + 1.0, pos.getZ() + 0.5, 40, 0.3, 0.6, 0.3, 0.08);
			}
			if (player != null) {
				player.sendMessage(Text.translatable("message.darkfountains.fountain_opened"), true);
				context.getStack().damage(1, player, p -> p.sendToolBreakStatus(context.getHand()));
			}
			return ActionResult.SUCCESS;
		}
		if (player != null && player.isSneaking()) {
			world.setBlockState(pos, state.with(DarkFountainBlock.OPEN, false));
			world.playSound(null, pos, SoundEvents.BLOCK_BEACON_DEACTIVATE, SoundCategory.BLOCKS, 0.8f, 0.5f);
			if (world instanceof ServerWorld sw) {
				sw.spawnParticles(ParticleTypes.END_ROD, pos.getX() + 0.5, pos.getY() + 0.8, pos.getZ() + 0.5, 20, 0.3, 0.3, 0.3, 0.05);
			}
			player.sendMessage(Text.translatable("message.darkfountains.fountain_closed"), true);
			context.getStack().damage(1, player, p -> p.sendToolBreakStatus(context.getHand()));
			return ActionResult.SUCCESS;
		}
		return ActionResult.PASS;
	}
}
