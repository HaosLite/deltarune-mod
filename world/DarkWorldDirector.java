package ru.danil.darkfountains.world;

import net.minecraft.entity.SpawnReason;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.MathHelper;
import net.minecraft.util.math.random.Random;
import net.minecraft.world.Difficulty;
import net.minecraft.world.Heightmap;
import ru.danil.darkfountains.ModConfig;
import ru.danil.darkfountains.entity.DarkCreatureEntity;
import ru.danil.darkfountains.entity.DarkMobKind;
import ru.danil.darkfountains.event.ProphecyManager;
import ru.danil.darkfountains.registry.ModEntities;

/**
 * Населяет тёмные миры: рядом с каждым игроком держит несколько существ этой темы
 * и изредка подпускает Сумрачного рыцаря.
 */
public final class DarkWorldDirector {
	private DarkWorldDirector() {
	}

	public static void tick(ServerWorld world) {
		DarkTheme theme = DarkWorld.themeOf(world);
		if (theme == null || world.getDifficulty() == Difficulty.PEACEFUL) {
			return;
		}
		long time = world.getTime();
		if (time % 80 == 0) {
			for (ServerPlayerEntity player : world.getPlayers()) {
				if (player.isSpectator()) {
					continue;
				}
				int nearby = world.getEntitiesByClass(DarkCreatureEntity.class, player.getBoundingBox().expand(48.0), e -> true).size();
				if (nearby >= ModConfig.DARK_WORLD_MOBS_PER_PLAYER) {
					continue;
				}
				int count = 1 + world.random.nextInt(2);
				for (int i = 0; i < count; i++) {
					spawnNear(world, theme, player);
				}
			}
		}
		if (time % 2400 == 1200) {
			for (ServerPlayerEntity player : world.getPlayers()) {
				if (!player.isSpectator() && world.random.nextFloat() < 0.12f) {
					ProphecyManager.spawnKnightNear(world, player, 30, 50);
				}
			}
		}
	}

	private static void spawnNear(ServerWorld world, DarkTheme theme, ServerPlayerEntity player) {
		Random r = world.random;
		DarkMobKind kind = theme.mobs[r.nextInt(theme.mobs.length)];
		for (int attempt = 0; attempt < 8; attempt++) {
			double angle = r.nextDouble() * Math.PI * 2.0;
			double dist = 12.0 + r.nextDouble() * 16.0;
			int x = MathHelper.floor(player.getX() + Math.cos(angle) * dist);
			int z = MathHelper.floor(player.getZ() + Math.sin(angle) * dist);
			if (!world.isChunkLoaded(x >> 4, z >> 4)) {
				continue;
			}
			int y = theme.flat ? DarkWorldBuilder.FLAT_SURFACE : world.getTopY(Heightmap.Type.MOTION_BLOCKING_NO_LEAVES, x, z);
			if (kind.floats()) {
				y += 1 + r.nextInt(3);
			}
			if (Math.abs(y - player.getY()) > 20) {
				continue;
			}
			DarkCreatureEntity mob = ModEntities.creature(kind).create(world);
			if (mob == null) {
				return;
			}
			mob.refreshPositionAndAngles(x + 0.5, y, z + 0.5, r.nextFloat() * 360.0f, 0.0f);
			if (!world.isSpaceEmpty(mob)) {
				mob.discard();
				continue;
			}
			BlockPos pos = new BlockPos(x, y, z);
			mob.initialize(world, world.getLocalDifficulty(pos), SpawnReason.EVENT, null, null);
			world.spawnEntityAndPassengers(mob);
			world.spawnParticles(ParticleTypes.SQUID_INK, x + 0.5, y + 0.6, z + 0.5, 14, 0.3, 0.5, 0.3, 0.02);
			return;
		}
	}
}
