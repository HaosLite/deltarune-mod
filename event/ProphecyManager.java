package ru.danil.darkfountains.event;

import java.util.List;

import net.minecraft.block.BlockState;
import net.minecraft.entity.SpawnReason;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.registry.RegistryKey;
import net.minecraft.registry.tag.BlockTags;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.MathHelper;
import net.minecraft.util.math.random.Random;
import net.minecraft.world.Heightmap;
import net.minecraft.world.World;
import org.jetbrains.annotations.Nullable;
import ru.danil.darkfountains.ModConfig;
import ru.danil.darkfountains.block.DarkFountainBlock;
import ru.danil.darkfountains.entity.DarkKnightEntity;
import ru.danil.darkfountains.entity.TitanEntity;
import ru.danil.darkfountains.registry.ModBlocks;
import ru.danil.darkfountains.registry.ModEntities;
import ru.danil.darkfountains.state.FountainState;
import ru.danil.darkfountains.state.FountainState.FountainKey;
import ru.danil.darkfountains.world.DarkWorld;

/**
 * Пророчество: чем больше открытых фонтанов, тем хуже. С {@link ModConfig#WARNING_THRESHOLD} фонтанов дрожит земля,
 * с {@link ModConfig#TITAN_THRESHOLD} — гремит гроза и из-под земли поднимаются титаны.
 * Здесь же случайные события: фонтаны, открывающиеся сами по себе, и появление Сумрачного рыцаря.
 */
public final class ProphecyManager {
	private ProphecyManager() {
	}

	private static int titanTimer = ModConfig.TITAN_SPAWN_INTERVAL / 2;

	public static void onServerStarted(MinecraftServer server) {
		titanTimer = ModConfig.TITAN_SPAWN_INTERVAL / 2;
		validate(server, FountainState.get(server));
	}

	public static void tick(ServerWorld overworld) {
		MinecraftServer server = overworld.getServer();
		FountainState state = FountainState.get(server);
		long time = overworld.getTime();

		if (time % 200 == 0) {
			validate(server, state);
		}
		if (time % 20 == 0) {
			updateStage(overworld, state);
		}
		int stage = state.getStage();
		if (stage >= 1 && time % 400 == 0) {
			rumble(overworld, stage);
		}
		if (stage >= 2) {
			if (time % 6000 == 0 && !overworld.isThundering()) {
				overworld.setWeather(0, 6000, true, true);
			}
			if (--titanTimer <= 0) {
				titanTimer = ModConfig.TITAN_SPAWN_INTERVAL;
				trySpawnTitan(overworld, state);
			}
		}
		if (time % 1200 == 600) {
			randomEvents(overworld, state);
		}
	}

	// ------------------------------------------------------------------ стадии

	private static void updateStage(ServerWorld overworld, FountainState state) {
		int count = state.count();
		int stage = count >= ModConfig.TITAN_THRESHOLD ? 2 : count >= ModConfig.WARNING_THRESHOLD ? 1 : 0;
		int old = state.getStage();
		if (stage == old) {
			return;
		}
		state.setStage(stage);
		MinecraftServer server = overworld.getServer();
		if (stage > old) {
			if (stage == 2) {
				broadcast(server, Text.translatable("message.darkfountains.prophecy_titans").formatted(Formatting.DARK_RED, Formatting.BOLD));
				overworld.setWeather(0, 12000, true, true);
				titanTimer = ModConfig.TITAN_SPAWN_INTERVAL / 4;
			} else {
				broadcast(server, Text.translatable("message.darkfountains.prophecy_warning").formatted(Formatting.DARK_PURPLE));
			}
			rumble(overworld, stage);
		} else if (stage == 0) {
			broadcast(server, Text.translatable("message.darkfountains.prophecy_over").formatted(Formatting.GRAY));
		}
	}

	/** Убирает из списка фонтаны, которых больше нет (например, их сломали, пока чанк был выгружен иначе). */
	private static void validate(MinecraftServer server, FountainState state) {
		for (FountainKey key : state.openFountains()) {
			RegistryKey<World> worldKey = key.worldKey();
			ServerWorld world = worldKey == null ? null : server.getWorld(worldKey);
			if (world == null || DarkWorld.isDarkWorld(world)) {
				state.removeOpen(key);
				continue;
			}
			BlockPos pos = key.blockPos();
			if (world.isChunkLoaded(pos)) {
				BlockState s = world.getBlockState(pos);
				if (!s.isOf(ModBlocks.DARK_FOUNTAIN) || !s.get(DarkFountainBlock.OPEN)) {
					state.removeOpen(key);
				}
			}
		}
	}

	private static void rumble(ServerWorld overworld, int stage) {
		for (ServerPlayerEntity player : overworld.getPlayers()) {
			player.playSound(SoundEvents.ENTITY_WARDEN_HEARTBEAT, SoundCategory.AMBIENT, 0.8f + stage * 0.4f, 0.5f);
			if (stage >= 2) {
				player.playSound(SoundEvents.ENTITY_WARDEN_NEARBY_CLOSER, SoundCategory.AMBIENT, 0.5f, 0.4f);
			}
			overworld.spawnParticles(player, ParticleTypes.ASH, false, player.getX(), player.getY() + 2.0, player.getZ(),
					30 * stage, 4.0, 2.0, 4.0, 0.01);
		}
	}

	// ------------------------------------------------------------------ титаны

	private static void trySpawnTitan(ServerWorld overworld, FountainState state) {
		int titans = overworld.getEntitiesByType(ModEntities.TITAN, TitanEntity::isAlive).size();
		if (titans >= ModConfig.MAX_TITANS) {
			return;
		}
		List<ServerPlayerEntity> players = overworld.getPlayers(p -> !p.isSpectator() && !p.isCreative());
		if (players.isEmpty()) {
			return;
		}
		Random r = overworld.random;
		ServerPlayerEntity target = players.get(r.nextInt(players.size()));
		// титан выходит из ближайшего открытого фонтана, а если рядом их нет — прямо из-под земли
		BlockPos origin = null;
		for (BlockPos pos : state.openIn(overworld)) {
			if (pos.isWithinDistance(target.getPos(), 96.0) && overworld.isChunkLoaded(pos)) {
				origin = pos;
				break;
			}
		}
		for (int attempt = 0; attempt < 6; attempt++) {
			BlockPos spawn = origin != null
					? findSurfaceNear(overworld, origin, 4, 12, r)
					: findSurfaceNear(overworld, target.getBlockPos(), 24, 40, r);
			if (spawn == null) {
				continue;
			}
			TitanEntity titan = ModEntities.TITAN.create(overworld);
			if (titan == null) {
				return;
			}
			titan.refreshPositionAndAngles(spawn.getX() + 0.5, spawn.getY(), spawn.getZ() + 0.5, r.nextFloat() * 360.0f, 0.0f);
			if (!overworld.isSpaceEmpty(titan)) {
				titan.discard();
				continue;
			}
			titan.initialize(overworld, overworld.getLocalDifficulty(spawn), SpawnReason.EVENT, null, null);
			overworld.spawnEntityAndPassengers(titan);
			overworld.spawnParticles(ParticleTypes.LARGE_SMOKE, spawn.getX() + 0.5, spawn.getY() + 1.0, spawn.getZ() + 0.5, 120, 1.5, 1.0, 1.5, 0.05);
			overworld.spawnParticles(ParticleTypes.SQUID_INK, spawn.getX() + 0.5, spawn.getY() + 2.0, spawn.getZ() + 0.5, 80, 1.5, 2.0, 1.5, 0.1);
			overworld.playSound(null, spawn, SoundEvents.ENTITY_WARDEN_EMERGE, SoundCategory.HOSTILE, 4.0f, 0.5f);
			overworld.playSound(null, spawn, SoundEvents.ENTITY_ENDER_DRAGON_GROWL, SoundCategory.HOSTILE, 3.0f, 0.4f);
			for (ServerPlayerEntity p : overworld.getPlayers(p -> p.getBlockPos().isWithinDistance(spawn, 160.0))) {
				p.sendMessage(Text.translatable("message.darkfountains.titan_rises").formatted(Formatting.DARK_RED), false);
			}
			return;
		}
	}

	// ------------------------------------------------------------------ случайные события

	private static void randomEvents(ServerWorld overworld, FountainState state) {
		List<ServerPlayerEntity> players = overworld.getPlayers(p -> !p.isSpectator());
		if (players.isEmpty()) {
			return;
		}
		Random r = overworld.random;
		ServerPlayerEntity player = players.get(r.nextInt(players.size()));
		float mult = 1.0f + state.getStage() * 0.5f;

		if (state.count() < ModConfig.MAX_AUTO_FOUNTAINS && r.nextFloat() < ModConfig.RANDOM_FOUNTAIN_CHANCE * mult) {
			BlockPos pos = findSurfaceNear(overworld, player.getBlockPos(), ModConfig.RANDOM_EVENT_MIN_DISTANCE, ModConfig.RANDOM_EVENT_MAX_DISTANCE, r);
			if (pos != null) {
				overworld.setBlockState(pos, ModBlocks.DARK_FOUNTAIN.getDefaultState().with(DarkFountainBlock.OPEN, true));
				overworld.playSound(null, pos, SoundEvents.BLOCK_END_PORTAL_SPAWN, SoundCategory.BLOCKS, 1.0f, 0.5f);
				overworld.spawnParticles(ParticleTypes.SQUID_INK, pos.getX() + 0.5, pos.getY() + 1.0, pos.getZ() + 0.5, 40, 0.4, 0.8, 0.4, 0.05);
				for (ServerPlayerEntity p : overworld.getPlayers(p -> p.getBlockPos().isWithinDistance(pos, 96.0))) {
					p.sendMessage(Text.translatable("message.darkfountains.random_fountain").formatted(Formatting.DARK_PURPLE, Formatting.ITALIC), false);
				}
			}
		}

		if (overworld.isNight() && r.nextFloat() < ModConfig.RANDOM_KNIGHT_CHANCE * (1.0f + state.getStage())) {
			spawnKnightNear(overworld, player, ModConfig.RANDOM_EVENT_MIN_DISTANCE, ModConfig.RANDOM_EVENT_MAX_DISTANCE);
		}
	}

	/** Выпускает неуловимого рыцаря где-то вокруг игрока (если рядом его ещё нет). */
	public static boolean spawnKnightNear(ServerWorld world, ServerPlayerEntity player, int min, int max) {
		boolean already = !world.getEntitiesByClass(DarkKnightEntity.class, player.getBoundingBox().expand(128.0), e -> true).isEmpty();
		if (already) {
			return false;
		}
		BlockPos pos = findSurfaceNear(world, player.getBlockPos(), min, max, world.random);
		if (pos == null) {
			return false;
		}
		DarkKnightEntity knight = ModEntities.DARK_KNIGHT.create(world);
		if (knight == null) {
			return false;
		}
		knight.refreshPositionAndAngles(pos.getX() + 0.5, pos.getY(), pos.getZ() + 0.5, world.random.nextFloat() * 360.0f, 0.0f);
		knight.initialize(world, world.getLocalDifficulty(pos), SpawnReason.EVENT, null, null);
		world.spawnEntityAndPassengers(knight);
		player.sendMessage(Text.translatable("message.darkfountains.knight_appears").formatted(Formatting.DARK_GRAY, Formatting.ITALIC), false);
		return true;
	}

	/** Свободное место на поверхности на расстоянии от min до max блоков (только в загруженных чанках). */
	@Nullable
	public static BlockPos findSurfaceNear(ServerWorld world, BlockPos center, int min, int max, Random random) {
		for (int i = 0; i < 24; i++) {
			double a = random.nextDouble() * Math.PI * 2.0;
			double d = min + random.nextDouble() * Math.max(1, max - min);
			int x = center.getX() + MathHelper.floor(Math.cos(a) * d);
			int z = center.getZ() + MathHelper.floor(Math.sin(a) * d);
			if (!world.isChunkLoaded(x >> 4, z >> 4)) {
				continue;
			}
			int y = world.getTopY(Heightmap.Type.MOTION_BLOCKING_NO_LEAVES, x, z);
			if (y <= world.getBottomY() + 1 || y >= world.getTopY() - 2) {
				continue;
			}
			BlockPos pos = new BlockPos(x, y, z);
			BlockPos below = pos.down();
			BlockState ground = world.getBlockState(below);
			if (!ground.isSolidBlock(world, below) || ground.isIn(BlockTags.LEAVES) || !world.getFluidState(pos).isEmpty()
					|| !world.getBlockState(pos).isReplaceable()) {
				continue;
			}
			return pos;
		}
		return null;
	}

	private static void broadcast(MinecraftServer server, Text text) {
		server.getPlayerManager().broadcast(text, false);
	}
}
