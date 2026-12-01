package ru.danil.darkfountains.world;

import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.block.Blocks;
import net.minecraft.block.CandleBlock;
import net.minecraft.block.ChestBlock;
import net.minecraft.block.FacingBlock;
import net.minecraft.block.HorizontalFacingBlock;
import net.minecraft.block.LanternBlock;
import net.minecraft.block.LeavesBlock;
import net.minecraft.block.LeveledCauldronBlock;
import net.minecraft.block.RedstoneLampBlock;
import net.minecraft.block.entity.BlockEntity;
import net.minecraft.block.entity.LootableContainerBlockEntity;
import net.minecraft.entity.SpawnReason;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.MathHelper;
import net.minecraft.util.math.random.Random;
import net.minecraft.world.Heightmap;
import ru.danil.darkfountains.ModConfig;
import ru.danil.darkfountains.block.DarkFountainBlock;
import ru.danil.darkfountains.entity.DarkCreatureEntity;
import ru.danil.darkfountains.registry.ModBlocks;
import ru.danil.darkfountains.registry.ModEntities;
import ru.danil.darkfountains.state.FountainState;

/**
 * Строит участок тёмного мира, когда в него впервые кто-то входит.
 * Вид участка зависит от места (зал, деревня, руины, открытая местность), а блоки, украшения,
 * сундук и страж — от темы.
 */
public final class DarkWorldBuilder {
	private DarkWorldBuilder() {
	}

	/** Поверхность плоских тёмных миров (слои занимают y = 0..63). */
	public static final int FLAT_SURFACE = 64;
	private static final int FLAGS = Block.NOTIFY_LISTENERS;
	private static final int[][] LAND_SEARCH = {{0, 0}, {1, 0}, {0, 1}, {-1, 0}, {0, -1}, {1, 1}, {-1, 1}, {1, -1}, {-1, -1}};

	/** Набор блоков темы. */
	private record Palette(BlockState floor, BlockState floorAlt, BlockState wall, BlockState wallAlt, BlockState pillar,
						   BlockState roof, BlockState accent, BlockState light) {
	}

	private record Ctx(ServerWorld world, DarkTheme theme, Palette p, Random r, BlockPos c) {
	}

	// ================================================================== вход

	/**
	 * Строит участок, если он ещё не построен, и возвращает точку прибытия (под ногами игрока — пол).
	 */
	public static BlockPos ensureBuilt(ServerWorld world, DarkTheme theme, PlaceType place, int region) {
		FountainState state = FountainState.get(world.getServer());
		BlockPos center = findCenter(world, theme, region);
		if (!state.isBuilt(theme, region)) {
			Random random = Random.create(world.getSeed() ^ (theme.ordinal() * 341873128712L + region * 132897987541L));
			build(new Ctx(world, theme, palette(theme), random, center), place);
			state.markBuilt(theme, region);
		}
		int x = center.getX();
		int z = center.getZ() + 3;
		int y = theme.flat ? FLAT_SURFACE : world.getTopY(Heightmap.Type.MOTION_BLOCKING_NO_LEAVES, x, z);
		return new BlockPos(x, y, z);
	}

	/** Центр участка. В мире с рельефом ищем сушу рядом с номинальной точкой (одинаково при каждом вызове). */
	private static BlockPos findCenter(ServerWorld world, DarkTheme theme, int region) {
		int bx = region * ModConfig.REGION_SPACING;
		int bz = 0;
		if (theme.flat) {
			return new BlockPos(bx, FLAT_SURFACE, bz);
		}
		for (int[] off : LAND_SEARCH) {
			int x = bx + off[0] * 48;
			int z = bz + off[1] * 48;
			int y = world.getTopY(Heightmap.Type.MOTION_BLOCKING_NO_LEAVES, x, z);
			BlockPos below = new BlockPos(x, y - 1, z);
			if (world.getFluidState(below).isEmpty() && y > world.getBottomY() + 4) {
				return new BlockPos(x, y, z);
			}
		}
		return new BlockPos(bx, world.getTopY(Heightmap.Type.MOTION_BLOCKING_NO_LEAVES, bx, bz), bz);
	}

	private static void build(Ctx x, PlaceType place) {
		if (!x.theme.flat) {
			int radius = switch (place) {
				case HOUSE -> 9;
				case VILLAGE -> 17;
				case CITY -> 12;
				case WILD -> 4;
			};
			flatten(x, radius);
		}
		switch (place) {
			case HOUSE -> hall(x);
			case VILLAGE -> village(x);
			case CITY -> ruins(x);
			case WILD -> wilds(x);
		}
		// фонтан выхода на светящейся площадке
		for (int dx = -1; dx <= 1; dx++) {
			for (int dz = -1; dz <= 1; dz++) {
				set(x, x.c.add(dx, -1, dz), x.p.accent);
			}
		}
		x.world.setBlockState(x.c, ModBlocks.DARK_FOUNTAIN.getDefaultState().with(DarkFountainBlock.OPEN, true), Block.NOTIFY_ALL);
		// место прибытия всегда свободно
		BlockPos arrival = x.c.south(3);
		set(x, arrival, Blocks.AIR.getDefaultState());
		set(x, arrival.up(), Blocks.AIR.getDefaultState());
	}

	// ================================================================== раскладки

	/** Помещение → большой тёмный зал с проходами на все четыре стороны. */
	private static void hall(Ctx x) {
		final int r = 8;
		final int h = 6;
		for (int dx = -r; dx <= r; dx++) {
			for (int dz = -r; dz <= r; dz++) {
				boolean wall = Math.abs(dx) == r || Math.abs(dz) == r;
				set(x, x.c.add(dx, -1, dz), floorAt(x, dx, dz, Math.abs(dx) <= 1 || Math.abs(dz) <= 1));
				for (int dy = 0; dy < h; dy++) {
					BlockPos pos = x.c.add(dx, dy, dz);
					if (!wall) {
						set(x, pos, Blocks.AIR.getDefaultState());
						continue;
					}
					boolean door = dy <= 2 && ((Math.abs(dx) <= 1 && Math.abs(dz) == r) || (Math.abs(dz) <= 1 && Math.abs(dx) == r));
					if (door) {
						set(x, pos, Blocks.AIR.getDefaultState());
					} else if ((Math.abs(dx) == r && Math.abs(dz) % 4 == 0) || (Math.abs(dz) == r && Math.abs(dx) % 4 == 0)) {
						set(x, pos, x.p.pillar);
					} else {
						set(x, pos, dy == 0 || dy == h - 1 ? x.p.wallAlt : x.p.wall);
					}
				}
				set(x, x.c.add(dx, h, dz), x.p.roof);
			}
		}
		// свет под потолком
		for (int sx = -1; sx <= 1; sx += 2) {
			for (int sz = -1; sz <= 1; sz += 2) {
				ceilingLight(x, x.c.add(sx * 4, h, sz * 4));
			}
		}
		// украшения вдоль стен
		for (int i = -5; i <= 5; i += 2) {
			if (Math.abs(i) <= 2) {
				continue;
			}
			for (BlockPos pos : new BlockPos[]{x.c.add(i, 0, -(r - 1)), x.c.add(i, 0, r - 1), x.c.add(-(r - 1), 0, i), x.c.add(r - 1, 0, i)}) {
				if (x.r.nextFloat() < 0.55f) {
					prop(x, pos);
				}
			}
		}
		chest(x, x.c.add(0, 0, -6), Direction.SOUTH);
		guardian(x, x.c.add(0, 0, -4));
	}

	/** Деревня → площадь с фонтаном и четыре тёмные хижины вокруг. */
	private static void village(Ctx x) {
		for (int dx = -6; dx <= 6; dx++) {
			for (int dz = -6; dz <= 6; dz++) {
				int d2 = dx * dx + dz * dz;
				if (d2 <= 40) {
					set(x, x.c.add(dx, -1, dz), floorAt(x, dx, dz, d2 >= 25));
					clearAbove(x, x.c.add(dx, 0, dz), 6);
				}
			}
		}
		for (int sx = -1; sx <= 1; sx += 2) {
			for (int sz = -1; sz <= 1; sz += 2) {
				post(x, x.c.add(sx * 4, 0, sz * 4));
			}
		}
		Direction[] dirs = {Direction.NORTH, Direction.EAST, Direction.SOUTH, Direction.WEST};
		for (Direction dir : dirs) {
			// тропинка к хижине
			for (int i = 6; i <= 10; i++) {
				for (int w = -1; w <= 1; w++) {
					BlockPos p = x.c.offset(dir, i).offset(dir.rotateYClockwise(), w);
					set(x, p.down(), x.p.floorAlt);
					clearAbove(x, p, 4);
				}
			}
			hut(x, x.c.offset(dir, 14), dir.getOpposite(), dir == Direction.NORTH);
		}
	}

	private static void hut(Ctx x, BlockPos hc, Direction door, boolean main) {
		final int r = 3;
		final int h = 4;
		for (int dx = -r - 1; dx <= r + 1; dx++) {
			for (int dz = -r - 1; dz <= r + 1; dz++) {
				boolean inside = Math.abs(dx) <= r && Math.abs(dz) <= r;
				if (inside) {
					set(x, hc.add(dx, -1, dz), x.p.floor);
					boolean wall = Math.abs(dx) == r || Math.abs(dz) == r;
					boolean corner = Math.abs(dx) == r && Math.abs(dz) == r;
					for (int dy = 0; dy < h; dy++) {
						BlockPos pos = hc.add(dx, dy, dz);
						if (!wall) {
							set(x, pos, Blocks.AIR.getDefaultState());
						} else if (corner) {
							set(x, pos, x.p.pillar);
						} else {
							boolean window = dy == 1 && (dx == 0 || dz == 0);
							set(x, pos, window ? Blocks.TINTED_GLASS.getDefaultState() : dy == 0 ? x.p.wallAlt : x.p.wall);
						}
					}
				}
				// крыша с навесом
				set(x, hc.add(dx, h, dz), x.p.roof);
			}
		}
		// дверной проём к площади
		BlockPos doorPos = hc.offset(door, r);
		set(x, doorPos, Blocks.AIR.getDefaultState());
		set(x, doorPos.up(), Blocks.AIR.getDefaultState());
		post(x, hc.offset(door, r + 1).offset(door.rotateYClockwise(), 2));
		// внутри
		Direction back = door.getOpposite();
		BlockPos backWall = hc.offset(back, r - 1);
		prop(x, backWall.offset(back.rotateYClockwise(), 2));
		prop(x, backWall.offset(back.rotateYCounterclockwise(), 2));
		ceilingLight(x, hc.up(h));
		if (main) {
			chest(x, backWall, door);
			guardian(x, hc.offset(door, r + 2));
		}
	}

	/** Древний город → руины: разбитый пол, обломки колонн, двое ворот. */
	private static void ruins(Ctx x) {
		for (int dx = -10; dx <= 10; dx++) {
			for (int dz = -10; dz <= 10; dz++) {
				int d2 = dx * dx + dz * dz;
				if (d2 > 100) {
					continue;
				}
				clearAbove(x, x.c.add(dx, 0, dz), 9);
				if (d2 > 9 && x.r.nextFloat() < 0.15f) {
					continue; // дыры в полу
				}
				set(x, x.c.add(dx, -1, dz), x.r.nextFloat() < 0.3f ? x.p.floorAlt : x.p.floor);
			}
		}
		for (int k = 0; k < 8; k++) {
			double a = k * Math.PI / 4.0;
			BlockPos base = x.c.add(MathHelper.floor(Math.cos(a) * 8.0 + 0.5), 0, MathHelper.floor(Math.sin(a) * 8.0 + 0.5));
			int height = 2 + x.r.nextInt(6);
			for (int dy = 0; dy < height; dy++) {
				set(x, base.up(dy), x.p.pillar);
			}
			if (height >= 5) {
				set(x, base.up(height), x.p.accent);
				if (x.r.nextBoolean()) {
					set(x, base.up(height + 1), lightBlock(x));
				}
			}
		}
		for (int side = -1; side <= 1; side += 2) {
			BlockPos gate = x.c.add(0, 0, side * 11);
			for (int dy = 0; dy < 6; dy++) {
				set(x, gate.add(-2, dy, 0), x.p.pillar);
				set(x, gate.add(2, dy, 0), x.p.pillar);
			}
			for (int dx = -2; dx <= 2; dx++) {
				set(x, gate.add(dx, 6, 0), dx == 0 ? x.p.accent : x.p.wall);
				set(x, gate.add(dx, -1, 0), x.p.floor);
			}
		}
		for (int i = 0; i < 12; i++) {
			double a = x.r.nextDouble() * Math.PI * 2.0;
			double d = 4.0 + x.r.nextDouble() * 7.0;
			BlockPos rubble = x.c.add(MathHelper.floor(Math.cos(a) * d), 0, MathHelper.floor(Math.sin(a) * d));
			set(x, rubble, x.r.nextBoolean() ? x.p.wall : x.p.wallAlt);
		}
		for (int i = 0; i < 8; i++) {
			double a = x.r.nextDouble() * Math.PI * 2.0;
			double d = 3.0 + x.r.nextDouble() * 6.0;
			prop(x, x.c.add(MathHelper.floor(Math.cos(a) * d), 0, MathHelper.floor(Math.sin(a) * d)));
		}
		chest(x, x.c.add(3, 0, 3), Direction.NORTH);
		guardian(x, x.c.add(-3, 0, -3));
	}

	/** Открытая местность → круг менгиров вокруг фонтана и странные заросли. */
	private static void wilds(Ctx x) {
		for (int dx = -3; dx <= 3; dx++) {
			for (int dz = -3; dz <= 3; dz++) {
				int d2 = dx * dx + dz * dz;
				if (d2 <= 10) {
					set(x, x.c.add(dx, -1, dz), d2 >= 5 ? x.p.floorAlt : x.p.floor);
					clearAbove(x, x.c.add(dx, 0, dz), 5);
				}
			}
		}
		for (int k = 0; k < 10; k++) {
			double a = k * Math.PI / 5.0;
			int sx = x.c.getX() + MathHelper.floor(Math.cos(a) * 7.0 + 0.5);
			int sz = x.c.getZ() + MathHelper.floor(Math.sin(a) * 7.0 + 0.5);
			BlockPos base = surface(x, sx, sz);
			int height = 2 + x.r.nextInt(3);
			for (int dy = 0; dy < height; dy++) {
				set(x, base.up(dy), (k + dy) % 3 == 0 ? x.p.wallAlt : x.p.wall);
			}
			if (k % 3 == 0) {
				set(x, base.up(height), lightBlock(x));
			}
		}
		for (int i = 0; i < 9; i++) {
			double a = x.r.nextDouble() * Math.PI * 2.0;
			double d = 9.0 + x.r.nextDouble() * 9.0;
			prop(x, surface(x, x.c.getX() + MathHelper.floor(Math.cos(a) * d), x.c.getZ() + MathHelper.floor(Math.sin(a) * d)));
		}
		chest(x, x.c.add(0, 0, -2), Direction.SOUTH);
		double a = x.r.nextDouble() * Math.PI * 2.0;
		guardian(x, surface(x, x.c.getX() + MathHelper.floor(Math.cos(a) * 6.0), x.c.getZ() + MathHelper.floor(Math.sin(a) * 6.0)));
	}

	// ================================================================== украшения по темам

	private static void prop(Ctx x, BlockPos at) {
		Random r = x.r;
		int v = r.nextInt(4);
		switch (x.theme) {
			case LIBRARY -> {
				switch (v) {
					case 0 -> stack(x, at, Blocks.BOOKSHELF.getDefaultState(), Blocks.BOOKSHELF.getDefaultState(), candles(r));
					case 1 -> set(x, at, facing(Blocks.LECTERN.getDefaultState(), r));
					case 2 -> stack(x, at, Blocks.CHISELED_BOOKSHELF.getDefaultState(), Blocks.SOUL_LANTERN.getDefaultState());
					default -> stack(x, at, Blocks.BOOKSHELF.getDefaultState(), candles(r));
				}
			}
			case FORGE -> {
				switch (v) {
					case 0 -> set(x, at, facing((r.nextBoolean() ? Blocks.CHIPPED_ANVIL : Blocks.DAMAGED_ANVIL).getDefaultState(), r));
					case 1 -> stack(x, at, facing(Blocks.BLAST_FURNACE.getDefaultState(), r), Blocks.LANTERN.getDefaultState());
					case 2 -> set(x, at, Blocks.SMITHING_TABLE.getDefaultState());
					default -> {
						set(x, at.down(), Blocks.MAGMA_BLOCK.getDefaultState());
						set(x, at, facing(Blocks.FURNACE.getDefaultState(), r));
					}
				}
			}
			case GARDEN -> {
				switch (v) {
					case 0 -> set(x, at, Blocks.FLOWERING_AZALEA.getDefaultState());
					case 1 -> stack(x, at, leaves(Blocks.AZALEA_LEAVES), leaves(Blocks.FLOWERING_AZALEA_LEAVES));
					case 2 -> set(x, at, pick(r, Blocks.ALLIUM, Blocks.WITHER_ROSE, Blocks.LILY_OF_THE_VALLEY, Blocks.BLUE_ORCHID, Blocks.CORNFLOWER));
					default -> {
						set(x, at.down(), Blocks.MOSS_BLOCK.getDefaultState());
						set(x, at, Blocks.AZALEA.getDefaultState());
					}
				}
			}
			case MACHINE -> {
				switch (v) {
					case 0 -> stack(x, at, Blocks.REDSTONE_BLOCK.getDefaultState(), Blocks.REDSTONE_LAMP.getDefaultState().with(RedstoneLampBlock.LIT, true));
					case 1 -> stack(x, at, Blocks.OBSERVER.getDefaultState(), Blocks.OBSERVER.getDefaultState());
					case 2 -> stack(x, at, Blocks.WAXED_OXIDIZED_CUT_COPPER.getDefaultState(), Blocks.LIGHTNING_ROD.getDefaultState());
					default -> stack(x, at, Blocks.PISTON.getDefaultState().with(FacingBlock.FACING, Direction.UP), Blocks.TARGET.getDefaultState());
				}
			}
			case MUSIC -> {
				switch (v) {
					case 0 -> stack(x, at, Blocks.NOTE_BLOCK.getDefaultState(), Blocks.NOTE_BLOCK.getDefaultState(), Blocks.AMETHYST_CLUSTER.getDefaultState());
					case 1 -> set(x, at, Blocks.JUKEBOX.getDefaultState());
					case 2 -> stack(x, at, Blocks.AMETHYST_BLOCK.getDefaultState(), Blocks.AMETHYST_CLUSTER.getDefaultState());
					default -> stack(x, at, Blocks.BLACK_CONCRETE.getDefaultState(), Blocks.BLACK_CONCRETE.getDefaultState(), Blocks.NOTE_BLOCK.getDefaultState());
				}
			}
			case DREAM -> {
				switch (v) {
					case 0 -> stack(x, at, Blocks.WHITE_WOOL.getDefaultState(), Blocks.END_ROD.getDefaultState());
					case 1 -> set(x, at, Blocks.PEARLESCENT_FROGLIGHT.getDefaultState());
					case 2 -> stack(x, at, Blocks.PURPLE_WOOL.getDefaultState(), Blocks.WHITE_CARPET.getDefaultState());
					default -> stack(x, at, Blocks.LIGHT_BLUE_WOOL.getDefaultState(), candles(r));
				}
			}
			case TREASURE -> {
				switch (v) {
					case 0 -> stack(x, at, Blocks.BARREL.getDefaultState(), Blocks.BARREL.getDefaultState());
					case 1 -> set(x, at, Blocks.RAW_GOLD_BLOCK.getDefaultState());
					case 2 -> stack(x, at, Blocks.GILDED_BLACKSTONE.getDefaultState(), Blocks.LANTERN.getDefaultState());
					default -> chest(x, at, Direction.Type.HORIZONTAL.random(r));
				}
			}
			case ALCHEMY -> {
				switch (v) {
					case 0 -> set(x, at, Blocks.BREWING_STAND.getDefaultState());
					case 1 -> set(x, at, Blocks.WATER_CAULDRON.getDefaultState().with(LeveledCauldronBlock.LEVEL, 3));
					case 2 -> stack(x, at, Blocks.BOOKSHELF.getDefaultState(), Blocks.POTTED_WARPED_FUNGUS.getDefaultState());
					default -> stack(x, at, Blocks.MUD_BRICKS.getDefaultState(), Blocks.POTTED_CRIMSON_FUNGUS.getDefaultState());
				}
			}
			case DEEP -> {
				switch (v) {
					case 0 -> stack(x, at, Blocks.SCULK.getDefaultState(), Blocks.SCULK_SENSOR.getDefaultState());
					case 1 -> set(x, at, Blocks.SCULK_CATALYST.getDefaultState());
					case 2 -> stack(x, at, Blocks.DEEPSLATE_TILE_WALL.getDefaultState(), Blocks.SOUL_LANTERN.getDefaultState());
					default -> stack(x, at, Blocks.CHISELED_DEEPSLATE.getDefaultState(), candles(r));
				}
			}
			case VILLAGE -> {
				switch (v) {
					case 0 -> stack(x, at, Blocks.HAY_BLOCK.getDefaultState(), Blocks.HAY_BLOCK.getDefaultState());
					case 1 -> set(x, at, Blocks.COMPOSTER.getDefaultState());
					case 2 -> set(x, at, Blocks.BARREL.getDefaultState());
					default -> stack(x, at, Blocks.DARK_OAK_FENCE.getDefaultState(), Blocks.LANTERN.getDefaultState());
				}
			}
			case HOUSE -> {
				switch (v) {
					case 0 -> set(x, at, Blocks.CRAFTING_TABLE.getDefaultState());
					case 1 -> set(x, at, facing(Blocks.FURNACE.getDefaultState(), r));
					case 2 -> stack(x, at, Blocks.BOOKSHELF.getDefaultState(), candles(r));
					default -> stack(x, at, Blocks.SPRUCE_PLANKS.getDefaultState(), Blocks.POTTED_WITHER_ROSE.getDefaultState());
				}
			}
			case WILD -> {
				switch (v) {
					case 0 -> deadTree(x, at);
					case 1 -> {
						set(x, at, Blocks.AMETHYST_BLOCK.getDefaultState());
						set(x, at.up(), Blocks.AMETHYST_CLUSTER.getDefaultState());
					}
					case 2 -> stack(x, at, Blocks.OBSIDIAN.getDefaultState(), Blocks.CRYING_OBSIDIAN.getDefaultState());
					default -> set(x, at, r.nextBoolean() ? Blocks.WITHER_ROSE.getDefaultState() : Blocks.DEAD_BUSH.getDefaultState());
				}
			}
		}
	}

	private static void deadTree(Ctx x, BlockPos at) {
		int height = 3 + x.r.nextInt(3);
		for (int dy = 0; dy < height; dy++) {
			set(x, at.up(dy), Blocks.DARK_OAK_LOG.getDefaultState());
		}
		BlockPos top = at.up(height);
		BlockState leaves = leaves(Blocks.DARK_OAK_LEAVES);
		set(x, top, leaves);
		for (Direction dir : Direction.Type.HORIZONTAL) {
			if (x.r.nextFloat() < 0.7f) {
				set(x, top.down().offset(dir), leaves);
			}
		}
	}

	// ================================================================== сундук и страж

	private static void chest(Ctx x, BlockPos pos, Direction facing) {
		set(x, pos, Blocks.CHEST.getDefaultState().with(ChestBlock.FACING, facing));
		BlockEntity be = x.world.getBlockEntity(pos);
		if (be instanceof LootableContainerBlockEntity container) {
			container.setLootTable(x.theme.chestLoot(), x.r.nextLong());
		}
	}

	private static void guardian(Ctx x, BlockPos pos) {
		DarkCreatureEntity mob = ModEntities.creature(x.theme.mobs[0]).create(x.world);
		if (mob == null) {
			return;
		}
		set(x, pos, Blocks.AIR.getDefaultState());
		set(x, pos.up(), Blocks.AIR.getDefaultState());
		mob.refreshPositionAndAngles(pos.getX() + 0.5, pos.getY(), pos.getZ() + 0.5, x.r.nextFloat() * 360.0f, 0.0f);
		mob.initialize(x.world, x.world.getLocalDifficulty(pos), SpawnReason.STRUCTURE, null, null);
		mob.makeElite();
		x.world.spawnEntityAndPassengers(mob);
	}

	// ================================================================== мелочи

	private static void flatten(Ctx x, int radius) {
		for (int dx = -radius; dx <= radius; dx++) {
			for (int dz = -radius; dz <= radius; dz++) {
				BlockPos top = x.c.add(dx, -1, dz);
				set(x, top, x.p.floorAlt);
				for (int dy = 1; dy <= 10; dy++) {
					BlockPos below = top.down(dy);
					BlockState s = x.world.getBlockState(below);
					if (!s.isAir() && !s.isReplaceable() && s.getFluidState().isEmpty()) {
						break;
					}
					set(x, below, x.p.floorAlt);
				}
				clearAbove(x, x.c.add(dx, 0, dz), 14);
			}
		}
	}

	private static void clearAbove(Ctx x, BlockPos from, int height) {
		for (int dy = 0; dy < height; dy++) {
			BlockPos pos = from.up(dy);
			if (!x.world.getBlockState(pos).isAir()) {
				set(x, pos, Blocks.AIR.getDefaultState());
			}
		}
	}

	/** Первая свободная клетка над землёй в столбце (x, z). */
	private static BlockPos surface(Ctx x, int bx, int bz) {
		if (x.theme.flat) {
			return new BlockPos(bx, FLAT_SURFACE, bz);
		}
		return new BlockPos(bx, x.world.getTopY(Heightmap.Type.MOTION_BLOCKING_NO_LEAVES, bx, bz), bz);
	}

	private static BlockState floorAt(Ctx x, int dx, int dz, boolean alt) {
		if (x.theme == DarkTheme.MUSIC) {
			return Math.floorMod(dx, 2) == 0 ? x.p.floor : x.p.floorAlt; // клавиши пианино
		}
		return alt ? x.p.floorAlt : x.p.floor;
	}

	private static void post(Ctx x, BlockPos pos) {
		set(x, pos, x.p.pillar);
		set(x, pos.up(), x.p.pillar);
		set(x, pos.up(2), lightBlock(x));
	}

	private static void ceilingLight(Ctx x, BlockPos ceiling) {
		BlockState light = x.p.light;
		if (light.isOf(Blocks.LANTERN) || light.isOf(Blocks.SOUL_LANTERN)) {
			set(x, ceiling.down(), light.with(LanternBlock.HANGING, true));
		} else {
			set(x, ceiling, light);
		}
	}

	private static BlockState lightBlock(Ctx x) {
		return x.p.light;
	}

	private static void stack(Ctx x, BlockPos at, BlockState... states) {
		for (int i = 0; i < states.length; i++) {
			set(x, at.up(i), states[i]);
		}
	}

	private static BlockState candles(Random r) {
		return Blocks.CANDLE.getDefaultState().with(CandleBlock.CANDLES, 1 + r.nextInt(4)).with(CandleBlock.LIT, true);
	}

	private static BlockState leaves(Block block) {
		return block.getDefaultState().with(LeavesBlock.PERSISTENT, true);
	}

	private static BlockState facing(BlockState state, Random r) {
		return state.with(HorizontalFacingBlock.FACING, Direction.Type.HORIZONTAL.random(r));
	}

	private static BlockState pick(Random r, Block... blocks) {
		return blocks[r.nextInt(blocks.length)].getDefaultState();
	}

	private static void set(Ctx x, BlockPos pos, BlockState state) {
		x.world.setBlockState(pos, state, FLAGS);
	}

	// ================================================================== палитры

	private static Palette palette(DarkTheme theme) {
		return switch (theme) {
			case LIBRARY -> new Palette(s(Blocks.DARK_OAK_PLANKS), s(Blocks.SPRUCE_PLANKS), s(Blocks.BOOKSHELF), s(Blocks.DARK_OAK_PLANKS),
					s(Blocks.DARK_OAK_LOG), s(Blocks.DARK_OAK_PLANKS), s(Blocks.POLISHED_DEEPSLATE), s(Blocks.SOUL_LANTERN));
			case FORGE -> new Palette(s(Blocks.POLISHED_BLACKSTONE), s(Blocks.BLACKSTONE), s(Blocks.POLISHED_BLACKSTONE_BRICKS),
					s(Blocks.CRACKED_POLISHED_BLACKSTONE_BRICKS), s(Blocks.POLISHED_BASALT), s(Blocks.BLACKSTONE), s(Blocks.MAGMA_BLOCK),
					s(Blocks.LANTERN));
			case GARDEN -> new Palette(s(Blocks.MOSS_BLOCK), s(Blocks.ROOTED_DIRT), leaves(Blocks.AZALEA_LEAVES), s(Blocks.MOSSY_COBBLESTONE),
					s(Blocks.DARK_OAK_LOG), leaves(Blocks.FLOWERING_AZALEA_LEAVES), s(Blocks.MOSSY_STONE_BRICKS), s(Blocks.VERDANT_FROGLIGHT));
			case MACHINE -> new Palette(s(Blocks.POLISHED_DEEPSLATE), s(Blocks.DEEPSLATE_TILES), s(Blocks.WAXED_OXIDIZED_CUT_COPPER),
					s(Blocks.WAXED_WEATHERED_CUT_COPPER), s(Blocks.WAXED_OXIDIZED_COPPER), s(Blocks.DEEPSLATE_TILES), s(Blocks.REDSTONE_BLOCK),
					s(Blocks.SEA_LANTERN));
			case MUSIC -> new Palette(s(Blocks.BLACK_CONCRETE), s(Blocks.WHITE_CONCRETE), s(Blocks.BLACK_WOOL), s(Blocks.PURPLE_WOOL),
					s(Blocks.AMETHYST_BLOCK), s(Blocks.BLACK_CONCRETE), s(Blocks.NOTE_BLOCK), s(Blocks.PEARLESCENT_FROGLIGHT));
			case DREAM -> new Palette(s(Blocks.WHITE_WOOL), s(Blocks.LIGHT_BLUE_WOOL), s(Blocks.CALCITE), s(Blocks.PURPUR_BLOCK),
					s(Blocks.QUARTZ_PILLAR), s(Blocks.WHITE_WOOL), s(Blocks.AMETHYST_BLOCK), s(Blocks.PEARLESCENT_FROGLIGHT));
			case TREASURE -> new Palette(s(Blocks.POLISHED_BLACKSTONE_BRICKS), s(Blocks.BLACKSTONE), s(Blocks.POLISHED_BLACKSTONE_BRICKS),
					s(Blocks.GILDED_BLACKSTONE), s(Blocks.CHISELED_POLISHED_BLACKSTONE), s(Blocks.POLISHED_BLACKSTONE), s(Blocks.GILDED_BLACKSTONE),
					s(Blocks.LANTERN));
			case ALCHEMY -> new Palette(s(Blocks.MUD_BRICKS), s(Blocks.PACKED_MUD), s(Blocks.MUD_BRICKS), s(Blocks.MOSSY_STONE_BRICKS),
					s(Blocks.MANGROVE_LOG), s(Blocks.DARK_OAK_PLANKS), s(Blocks.OCHRE_FROGLIGHT), s(Blocks.OCHRE_FROGLIGHT));
			case DEEP -> new Palette(s(Blocks.DEEPSLATE_TILES), s(Blocks.SCULK), s(Blocks.DEEPSLATE_BRICKS), s(Blocks.CRACKED_DEEPSLATE_BRICKS),
					s(Blocks.POLISHED_DEEPSLATE), s(Blocks.DEEPSLATE_TILES), s(Blocks.REINFORCED_DEEPSLATE), s(Blocks.SOUL_LANTERN));
			case VILLAGE -> new Palette(s(Blocks.DIRT_PATH), s(Blocks.COARSE_DIRT), s(Blocks.DARK_OAK_PLANKS), s(Blocks.COBBLESTONE),
					s(Blocks.DARK_OAK_LOG), s(Blocks.DARK_OAK_PLANKS), s(Blocks.MOSSY_COBBLESTONE), s(Blocks.LANTERN));
			case HOUSE -> new Palette(s(Blocks.DARK_OAK_PLANKS), s(Blocks.SPRUCE_PLANKS), s(Blocks.DARK_OAK_PLANKS), s(Blocks.STRIPPED_DARK_OAK_LOG),
					s(Blocks.DARK_OAK_LOG), s(Blocks.DEEPSLATE_TILES), s(Blocks.CRYING_OBSIDIAN), s(Blocks.SOUL_LANTERN));
			case WILD -> new Palette(s(Blocks.POLISHED_BLACKSTONE), s(Blocks.BLACKSTONE), s(Blocks.OBSIDIAN), s(Blocks.CRYING_OBSIDIAN),
					s(Blocks.BASALT), s(Blocks.BLACKSTONE), s(Blocks.CRYING_OBSIDIAN), s(Blocks.SOUL_LANTERN));
		};
	}

	private static BlockState s(Block block) {
		return block.getDefaultState();
	}
}
