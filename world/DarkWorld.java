package ru.danil.darkfountains.world;

import java.util.ArrayDeque;
import java.util.Optional;
import java.util.Queue;

import net.minecraft.entity.effect.StatusEffectInstance;
import net.minecraft.entity.effect.StatusEffects;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.registry.RegistryKey;
import net.minecraft.server.MinecraftServer;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Vec3d;
import net.minecraft.world.Heightmap;
import net.minecraft.world.World;
import org.jetbrains.annotations.Nullable;
import ru.danil.darkfountains.state.FountainState;
import ru.danil.darkfountains.state.FountainState.FountainInfo;
import ru.danil.darkfountains.state.FountainState.ReturnPoint;

/**
 * Вход в тёмные миры и выход из них.
 */
public final class DarkWorld {
	private DarkWorld() {
	}

	/** Телепорты выполняются в конце тика сервера, а не посреди обработки клика. */
	private static final Queue<Runnable> PENDING = new ArrayDeque<>();

	public static boolean isDarkWorld(@Nullable World world) {
		return world != null && DarkTheme.byWorld(world.getRegistryKey()) != null;
	}

	@Nullable
	public static DarkTheme themeOf(World world) {
		return DarkTheme.byWorld(world.getRegistryKey());
	}

	public static void runLater(Runnable task) {
		PENDING.add(task);
	}

	/** Вызывается в конце каждого тика сервера. */
	public static void tickPending() {
		int n = PENDING.size();
		for (int i = 0; i < n; i++) {
			Runnable task = PENDING.poll();
			if (task != null) {
				task.run();
			}
		}
	}

	// ------------------------------------------------------------------ куда ведёт фонтан

	/** Куда ведёт фонтан (если ещё не известно — определяем сейчас). */
	public static FountainInfo infoFor(ServerWorld world, BlockPos pos) {
		FountainState state = FountainState.get(world.getServer());
		FountainInfo info = state.getInfo(world, pos);
		if (info == null) {
			info = refreshInfo(world, pos);
		}
		return info;
	}

	/**
	 * Заново смотрит, что стоит вокруг фонтана (вызывается при каждом открытии). Если тема и место не изменились,
	 * фонтан ведёт в тот же участок, иначе — в новый.
	 */
	public static FountainInfo refreshInfo(ServerWorld world, BlockPos pos) {
		FountainState state = FountainState.get(world.getServer());
		ThemeDetector.Result result = ThemeDetector.detect(world, pos);
		FountainInfo old = state.getInfo(world, pos);
		if (old != null && old.theme() == result.theme() && old.place() == result.place()) {
			return old;
		}
		FountainInfo info = new FountainInfo(result.theme(), result.place(), state.allocateRegion(result.theme()));
		state.setInfo(world, pos, info);
		return info;
	}

	// ------------------------------------------------------------------ вход и выход

	public static void enter(ServerPlayerEntity player, ServerWorld from, BlockPos fountain) {
		FountainInfo info = infoFor(from, fountain);
		travel(player, from, info.theme(), info.place(), info.region());
	}

	/** Команда /darkfountains visit: участок 0 выбранной темы. */
	public static void visit(ServerPlayerEntity player, DarkTheme theme) {
		PlaceType place = switch (theme) {
			case VILLAGE -> PlaceType.VILLAGE;
			case DEEP -> PlaceType.CITY;
			case WILD, GARDEN, DREAM -> PlaceType.WILD;
			default -> PlaceType.HOUSE;
		};
		travel(player, player.getServerWorld(), theme, place, 0);
	}

	private static void travel(ServerPlayerEntity player, ServerWorld from, DarkTheme theme, PlaceType place, int region) {
		MinecraftServer server = player.getServer();
		if (server == null) {
			return;
		}
		ServerWorld target = server.getWorld(theme.worldKey());
		if (target == null) {
			player.sendMessage(Text.translatable("message.darkfountains.dimension_missing").formatted(Formatting.RED), false);
			return;
		}
		FountainState state = FountainState.get(server);
		if (!isDarkWorld(from)) {
			state.setReturn(player.getUuid(), new ReturnPoint(from.getRegistryKey().getValue().toString(),
					player.getX(), player.getY(), player.getZ(), player.getYaw(), player.getPitch()));
		}
		BlockPos arrival = DarkWorldBuilder.ensureBuilt(target, theme, place, region);
		player.addStatusEffect(new StatusEffectInstance(StatusEffects.BLINDNESS, 30, 0, false, false));
		player.teleport(target, arrival.getX() + 0.5, arrival.getY(), arrival.getZ() + 0.5, 180.0f, 0.0f);
		player.fallDistance = 0.0f;
		target.playSound(null, arrival, SoundEvents.ENTITY_ILLUSIONER_MIRROR_MOVE, SoundCategory.PLAYERS, 1.0f, 0.5f);
		player.sendMessage(Text.translatable("message.darkfountains.entered", Text.translatable(theme.translationKey()))
				.formatted(Formatting.DARK_PURPLE), false);
		player.sendMessage(Text.translatable("message.darkfountains.exit_hint").formatted(Formatting.GRAY), false);
		DarkTransform.reconcile(player);
	}

	public static void leave(ServerPlayerEntity player) {
		MinecraftServer server = player.getServer();
		if (server == null) {
			return;
		}
		FountainState state = FountainState.get(server);
		ReturnPoint point = state.takeReturn(player.getUuid());
		RegistryKey<World> key = point != null ? point.worldKey() : null;
		ServerWorld world = key != null ? server.getWorld(key) : null;
		if (point != null && world != null && !isDarkWorld(world)) {
			player.teleport(world, point.x(), point.y(), point.z(), point.yaw(), point.pitch());
		} else {
			sendToSpawn(player, server);
		}
		player.fallDistance = 0.0f;
		player.getServerWorld().playSound(null, player.getBlockPos(), SoundEvents.ENTITY_ILLUSIONER_MIRROR_MOVE, SoundCategory.PLAYERS, 1.0f, 1.2f);
		player.sendMessage(Text.translatable("message.darkfountains.returned").formatted(Formatting.GRAY), false);
		DarkTransform.reconcile(player);
	}

	private static void sendToSpawn(ServerPlayerEntity player, MinecraftServer server) {
		ServerWorld spawnWorld = server.getWorld(player.getSpawnPointDimension());
		BlockPos spawn = player.getSpawnPointPosition();
		if (spawnWorld != null && spawn != null && !isDarkWorld(spawnWorld)) {
			Optional<Vec3d> pos = PlayerEntity.findRespawnPosition(spawnWorld, spawn, player.getSpawnAngle(), player.isSpawnForced(), true);
			if (pos.isPresent()) {
				Vec3d v = pos.get();
				player.teleport(spawnWorld, v.x, v.y, v.z, player.getSpawnAngle(), 0.0f);
				return;
			}
		}
		ServerWorld overworld = server.getOverworld();
		BlockPos sp = overworld.getSpawnPos();
		int y = overworld.getTopY(Heightmap.Type.MOTION_BLOCKING_NO_LEAVES, sp.getX(), sp.getZ());
		player.teleport(overworld, sp.getX() + 0.5, y, sp.getZ() + 0.5, 0.0f, 0.0f);
	}
}
