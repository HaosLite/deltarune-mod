package ru.danil.darkfountains.command;

import java.util.Arrays;

import com.mojang.brigadier.arguments.StringArgumentType;
import com.mojang.brigadier.context.CommandContext;
import com.mojang.brigadier.exceptions.CommandSyntaxException;
import net.fabricmc.fabric.api.command.v2.CommandRegistrationCallback;
import net.minecraft.command.CommandSource;
import net.minecraft.entity.SpawnReason;
import net.minecraft.server.command.CommandManager;
import net.minecraft.server.command.ServerCommandSource;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.text.Text;
import net.minecraft.util.Formatting;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.MathHelper;
import net.minecraft.util.math.Vec3d;
import net.minecraft.world.Heightmap;
import ru.danil.darkfountains.block.DarkFountainBlock;
import ru.danil.darkfountains.entity.DarkKnightEntity;
import ru.danil.darkfountains.entity.TitanEntity;
import ru.danil.darkfountains.registry.ModBlocks;
import ru.danil.darkfountains.registry.ModEntities;
import ru.danil.darkfountains.state.FountainState;
import ru.danil.darkfountains.world.DarkTheme;
import ru.danil.darkfountains.world.DarkWorld;
import ru.danil.darkfountains.world.ThemeDetector;

/**
 * /darkfountains status | locate | detect | leave — для всех;
 * /darkfountains spawnknight [revealed] | spawntitan | openfountain | visit &lt;тема&gt; — для операторов.
 */
public final class ModCommands {
	private ModCommands() {
	}

	public static void register() {
		CommandRegistrationCallback.EVENT.register((dispatcher, registryAccess, environment) -> dispatcher.register(
				CommandManager.literal("darkfountains")
						.then(CommandManager.literal("status").executes(ModCommands::status))
						.then(CommandManager.literal("locate").executes(ModCommands::locate))
						.then(CommandManager.literal("detect").executes(ModCommands::detect))
						.then(CommandManager.literal("leave").executes(ModCommands::leave))
						.then(CommandManager.literal("spawnknight").requires(s -> s.hasPermissionLevel(2))
								.executes(ctx -> spawnKnight(ctx, false))
								.then(CommandManager.literal("revealed").executes(ctx -> spawnKnight(ctx, true))))
						.then(CommandManager.literal("spawntitan").requires(s -> s.hasPermissionLevel(2)).executes(ModCommands::spawnTitan))
						.then(CommandManager.literal("openfountain").requires(s -> s.hasPermissionLevel(2)).executes(ModCommands::openFountain))
						.then(CommandManager.literal("visit").requires(s -> s.hasPermissionLevel(2))
								.then(CommandManager.argument("theme", StringArgumentType.word())
										.suggests((ctx, builder) -> CommandSource.suggestMatching(
												Arrays.stream(DarkTheme.values()).map(t -> t.id), builder))
										.executes(ModCommands::visit)))));
	}

	private static int status(CommandContext<ServerCommandSource> ctx) {
		FountainState state = FountainState.get(ctx.getSource().getServer());
		int count = state.count();
		int stage = state.getStage();
		ctx.getSource().sendFeedback(() -> Text.translatable("command.darkfountains.status", count, stage)
				.formatted(stage >= 2 ? Formatting.DARK_RED : stage == 1 ? Formatting.DARK_PURPLE : Formatting.GRAY), false);
		return count;
	}

	private static int locate(CommandContext<ServerCommandSource> ctx) {
		ServerCommandSource source = ctx.getSource();
		FountainState state = FountainState.get(source.getServer());
		Vec3d from = source.getPosition();
		BlockPos best = null;
		double bestDist = Double.MAX_VALUE;
		for (BlockPos pos : state.openIn(source.getWorld())) {
			double d = Vec3d.ofCenter(pos).squaredDistanceTo(from);
			if (d < bestDist) {
				bestDist = d;
				best = pos;
			}
		}
		if (best == null) {
			source.sendFeedback(() -> Text.translatable("command.darkfountains.locate_none").formatted(Formatting.GRAY), false);
			return 0;
		}
		BlockPos found = best;
		int dist = MathHelper.floor(Math.sqrt(bestDist));
		source.sendFeedback(() -> Text.translatable("command.darkfountains.locate_entry", found.getX(), found.getY(), found.getZ(), dist)
				.formatted(Formatting.DARK_PURPLE), false);
		return dist;
	}

	private static int detect(CommandContext<ServerCommandSource> ctx) {
		ServerCommandSource source = ctx.getSource();
		ThemeDetector.Result result = ThemeDetector.detect(source.getWorld(), BlockPos.ofFloored(source.getPosition()));
		source.sendFeedback(() -> Text.translatable("command.darkfountains.detect",
				Text.translatable(result.theme().translationKey()), Text.translatable(result.place().translationKey()))
				.formatted(Formatting.DARK_PURPLE), false);
		return 1;
	}

	private static int leave(CommandContext<ServerCommandSource> ctx) throws CommandSyntaxException {
		ServerPlayerEntity player = ctx.getSource().getPlayerOrThrow();
		if (!DarkWorld.isDarkWorld(player.getWorld())) {
			ctx.getSource().sendError(Text.translatable("command.darkfountains.not_dark"));
			return 0;
		}
		DarkWorld.runLater(() -> DarkWorld.leave(player));
		return 1;
	}

	private static Vec3d inFront(ServerPlayerEntity player, double distance) {
		Vec3d look = player.getRotationVector().multiply(1.0, 0.0, 1.0);
		if (look.lengthSquared() < 1.0E-4) {
			look = new Vec3d(0.0, 0.0, 1.0);
		}
		return player.getPos().add(look.normalize().multiply(distance));
	}

	private static int spawnKnight(CommandContext<ServerCommandSource> ctx, boolean revealed) throws CommandSyntaxException {
		ServerPlayerEntity player = ctx.getSource().getPlayerOrThrow();
		ServerWorld world = player.getServerWorld();
		Vec3d at = inFront(player, 6.0);
		DarkKnightEntity knight = ModEntities.DARK_KNIGHT.create(world);
		if (knight == null) {
			return 0;
		}
		knight.refreshPositionAndAngles(at.x, player.getY(), at.z, player.getYaw() + 180.0f, 0.0f);
		knight.initialize(world, world.getLocalDifficulty(BlockPos.ofFloored(at)), SpawnReason.COMMAND, null, null);
		world.spawnEntityAndPassengers(knight);
		if (revealed) {
			knight.forceReveal(player);
		}
		ctx.getSource().sendFeedback(() -> Text.translatable("command.darkfountains.spawned", knight.getDisplayName()), true);
		return 1;
	}

	private static int spawnTitan(CommandContext<ServerCommandSource> ctx) throws CommandSyntaxException {
		ServerPlayerEntity player = ctx.getSource().getPlayerOrThrow();
		ServerWorld world = player.getServerWorld();
		Vec3d at = inFront(player, 12.0);
		TitanEntity titan = ModEntities.TITAN.create(world);
		if (titan == null) {
			return 0;
		}
		titan.refreshPositionAndAngles(at.x, player.getY(), at.z, player.getYaw() + 180.0f, 0.0f);
		titan.initialize(world, world.getLocalDifficulty(BlockPos.ofFloored(at)), SpawnReason.COMMAND, null, null);
		titan.setSummonedByCommand(true);
		world.spawnEntityAndPassengers(titan);
		ctx.getSource().sendFeedback(() -> Text.translatable("command.darkfountains.spawned", titan.getDisplayName()), true);
		return 1;
	}

	private static int openFountain(CommandContext<ServerCommandSource> ctx) throws CommandSyntaxException {
		ServerPlayerEntity player = ctx.getSource().getPlayerOrThrow();
		ServerWorld world = player.getServerWorld();
		if (DarkWorld.isDarkWorld(world)) {
			ctx.getSource().sendError(Text.translatable("message.darkfountains.cannot_close_here"));
			return 0;
		}
		Vec3d at = inFront(player, 3.0);
		int x = MathHelper.floor(at.x);
		int z = MathHelper.floor(at.z);
		int y = world.getTopY(Heightmap.Type.MOTION_BLOCKING_NO_LEAVES, x, z);
		if (Math.abs(y - player.getY()) > 6) {
			y = player.getBlockY();
		}
		BlockPos pos = new BlockPos(x, y, z);
		world.setBlockState(pos, ModBlocks.DARK_FOUNTAIN.getDefaultState().with(DarkFountainBlock.OPEN, true));
		ctx.getSource().sendFeedback(() -> Text.translatable("command.darkfountains.placed", pos.getX(), pos.getY(), pos.getZ()), true);
		return 1;
	}

	private static int visit(CommandContext<ServerCommandSource> ctx) throws CommandSyntaxException {
		ServerPlayerEntity player = ctx.getSource().getPlayerOrThrow();
		String id = StringArgumentType.getString(ctx, "theme");
		DarkTheme theme = DarkTheme.byId(id);
		if (theme == null) {
			ctx.getSource().sendError(Text.translatable("command.darkfountains.unknown_theme", id));
			return 0;
		}
		DarkWorld.runLater(() -> DarkWorld.visit(player, theme));
		return 1;
	}
}
