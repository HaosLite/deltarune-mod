package ru.danil.darkfountains.world;

import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.block.Blocks;
import net.minecraft.entity.mob.WardenEntity;
import net.minecraft.entity.passive.IronGolemEntity;
import net.minecraft.entity.passive.VillagerEntity;
import net.minecraft.registry.tag.BlockTags;
import net.minecraft.registry.tag.FluidTags;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Box;
import net.minecraft.util.math.Direction;
import net.minecraft.world.World;

/**
 * Решает, какой тёмный мир откроет фонтан. Смотрит на место (дом, деревня, древний город, природа)
 * и на то, что стоит вокруг: книжные полки → библиотека, печи и наковальни → кузня, кровати → мир снов,
 * сундуки и золото → сокровищница, варочные стойки → алхимия, редстоун → механизм, проигрыватели → сцена...
 */
public final class ThemeDetector {
	private ThemeDetector() {
	}

	/** Сколько очков нужно, чтобы содержимое места перебило тему по умолчанию. */
	private static final float THRESHOLD = 5.5f;
	private static final int RADIUS = 7;
	private static final int DOWN = 3;
	private static final int UP = 4;

	public record Result(DarkTheme theme, PlaceType place, float score) {
	}

	private static final class Counts {
		final float[] score = new float[DarkTheme.values().length];
		int manMade;
		int reinforced;
		int shriekers;
		int sculk;
		int deepslateBuilt;
		int bells;

		void add(DarkTheme theme, float value) {
			this.score[theme.ordinal()] += value;
		}
	}

	public static Result detect(World world, BlockPos center) {
		Counts c = new Counts();
		BlockPos.Mutable m = new BlockPos.Mutable();
		for (int dx = -RADIUS; dx <= RADIUS; dx++) {
			for (int dz = -RADIUS; dz <= RADIUS; dz++) {
				for (int dy = -DOWN; dy <= UP; dy++) {
					m.set(center.getX() + dx, center.getY() + dy, center.getZ() + dz);
					BlockState state = world.getBlockState(m);
					if (state.isAir()) {
						continue;
					}
					// ближние блоки весят чуть больше дальних
					float w = Math.max(Math.abs(dx), Math.abs(dz)) <= 3 ? 1.0f : 0.75f;
					classify(state, c, w);
					if (state.getFluidState().isIn(FluidTags.LAVA)) {
						c.add(DarkTheme.FORGE, 0.5f * w);
					}
				}
			}
		}

		// существа рядом
		Box near = new Box(center).expand(24.0, 8.0, 24.0);
		int villagers = world.getEntitiesByClass(VillagerEntity.class, near, e -> true).size();
		int golems = world.getEntitiesByClass(IronGolemEntity.class, near, e -> true).size();
		boolean warden = !world.getEntitiesByClass(WardenEntity.class, new Box(center).expand(40.0, 16.0, 40.0), e -> true).isEmpty();
		c.add(DarkTheme.VILLAGE, villagers * 1.5f + golems * 2.0f);

		// измерение
		if (world.getRegistryKey() == World.NETHER) {
			c.add(DarkTheme.FORGE, 4.0f);
		} else if (world.getRegistryKey() == World.END) {
			c.add(DarkTheme.DREAM, 4.0f);
		}

		// место
		PlaceType place;
		if (c.reinforced > 0 || c.shriekers > 0 || warden || (c.deepslateBuilt >= 25 && c.sculk >= 6)) {
			place = PlaceType.CITY;
			c.add(DarkTheme.DEEP, 12.0f);
		} else if (villagers >= 2 || c.bells > 0) {
			place = PlaceType.VILLAGE;
			c.add(DarkTheme.VILLAGE, 3.0f);
		} else if (isEnclosed(world, center) && c.manMade >= 12) {
			place = PlaceType.HOUSE;
		} else {
			place = PlaceType.WILD;
		}

		DarkTheme best = null;
		float bestScore = 0.0f;
		for (DarkTheme theme : DarkTheme.values()) {
			if (theme == DarkTheme.HOUSE || theme == DarkTheme.WILD) {
				continue;
			}
			float s = c.score[theme.ordinal()];
			if (s > bestScore) {
				bestScore = s;
				best = theme;
			}
		}
		if (best == null || bestScore < THRESHOLD) {
			best = switch (place) {
				case HOUSE -> DarkTheme.HOUSE;
				case VILLAGE -> DarkTheme.VILLAGE;
				case CITY -> DarkTheme.DEEP;
				case WILD -> DarkTheme.WILD;
			};
		}
		return new Result(best, place, bestScore);
	}

	/** Есть крыша и стены хотя бы с трёх сторон. */
	private static boolean isEnclosed(World world, BlockPos center) {
		boolean roof = false;
		for (int dy = 2; dy <= 12 && !roof; dy++) {
			BlockState s = world.getBlockState(center.up(dy));
			roof = !s.isAir();
		}
		if (!roof) {
			return false;
		}
		int walls = 0;
		for (Direction dir : Direction.Type.HORIZONTAL) {
			for (int i = 1; i <= 9; i++) {
				BlockPos p = center.offset(dir, i);
				BlockState low = world.getBlockState(p);
				BlockState high = world.getBlockState(p.up());
				if (low.blocksMovement() || high.blocksMovement() || high.isIn(BlockTags.IMPERMEABLE) || high.isOf(Blocks.GLASS_PANE)) {
					walls++;
					break;
				}
			}
		}
		return walls >= 3;
	}

	private static void classify(BlockState s, Counts c, float w) {
		Block b = s.getBlock();

		// --- признаки постройки (для определения «дома»)
		if (s.isIn(BlockTags.PLANKS) || s.isIn(BlockTags.STAIRS) || s.isIn(BlockTags.SLABS) || s.isIn(BlockTags.DOORS)
				|| s.isIn(BlockTags.TRAPDOORS) || s.isIn(BlockTags.IMPERMEABLE) || s.isIn(BlockTags.STONE_BRICKS)
				|| s.isIn(BlockTags.WOOL) || s.isIn(BlockTags.WOOL_CARPETS) || s.isIn(BlockTags.TERRACOTTA)
				|| s.isIn(BlockTags.FENCES) || s.isIn(BlockTags.WALLS) || s.isIn(BlockTags.BEDS)
				|| b == Blocks.GLASS_PANE || b == Blocks.BRICKS || b == Blocks.CRAFTING_TABLE || b == Blocks.TORCH
				|| b == Blocks.WALL_TORCH || b == Blocks.LANTERN) {
			c.manMade++;
		}

		// --- библиотека
		if (b == Blocks.BOOKSHELF) {
			c.add(DarkTheme.LIBRARY, 1.0f * w);
		} else if (b == Blocks.CHISELED_BOOKSHELF) {
			c.add(DarkTheme.LIBRARY, 1.5f * w);
		} else if (b == Blocks.LECTERN) {
			c.add(DarkTheme.LIBRARY, 2.5f * w);
		} else if (b == Blocks.ENCHANTING_TABLE) {
			c.add(DarkTheme.LIBRARY, 3.0f * w);
		}

		// --- кузня
		else if (b == Blocks.FURNACE) {
			c.add(DarkTheme.FORGE, 1.5f * w);
		} else if (b == Blocks.BLAST_FURNACE || b == Blocks.SMITHING_TABLE) {
			c.add(DarkTheme.FORGE, 2.5f * w);
		} else if (s.isIn(BlockTags.ANVIL)) {
			c.add(DarkTheme.FORGE, 2.5f * w);
		} else if (b == Blocks.GRINDSTONE) {
			c.add(DarkTheme.FORGE, 1.2f * w);
		} else if (b == Blocks.MAGMA_BLOCK) {
			c.add(DarkTheme.FORGE, 0.4f * w);
		}

		// --- сад
		else if (s.isIn(BlockTags.FLOWERS) || s.isIn(BlockTags.SAPLINGS)) {
			c.add(DarkTheme.GARDEN, 0.4f * w);
		} else if (s.isIn(BlockTags.CROPS)) {
			c.add(DarkTheme.GARDEN, 0.35f * w);
		} else if (s.isIn(BlockTags.FLOWER_POTS) && b != Blocks.FLOWER_POT) {
			c.add(DarkTheme.GARDEN, 0.6f * w);
		} else if (b == Blocks.COMPOSTER || s.isIn(BlockTags.BEEHIVES)) {
			c.add(DarkTheme.GARDEN, 1.5f * w);
		} else if (b == Blocks.FARMLAND || b == Blocks.MOSS_BLOCK || b == Blocks.MOSS_CARPET) {
			c.add(DarkTheme.GARDEN, 0.15f * w);
		}

		// --- механизм
		else if (b == Blocks.REDSTONE_WIRE || s.isIn(BlockTags.RAILS) || b == Blocks.LEVER) {
			c.add(DarkTheme.MACHINE, 0.3f * w);
		} else if (b == Blocks.REPEATER || b == Blocks.DISPENSER || b == Blocks.DROPPER) {
			c.add(DarkTheme.MACHINE, 0.8f * w);
		} else if (b == Blocks.COMPARATOR || b == Blocks.PISTON || b == Blocks.STICKY_PISTON || b == Blocks.OBSERVER
				|| b == Blocks.REDSTONE_BLOCK) {
			c.add(DarkTheme.MACHINE, 1.0f * w);
		} else if (b == Blocks.HOPPER || b == Blocks.DAYLIGHT_DETECTOR || b == Blocks.REDSTONE_LAMP || b == Blocks.TARGET) {
			c.add(DarkTheme.MACHINE, 0.6f * w);
		} else if (b == Blocks.REDSTONE_TORCH || b == Blocks.REDSTONE_WALL_TORCH) {
			c.add(DarkTheme.MACHINE, 0.4f * w);
		}

		// --- сцена
		else if (b == Blocks.NOTE_BLOCK) {
			c.add(DarkTheme.MUSIC, 1.5f * w);
		} else if (b == Blocks.JUKEBOX) {
			c.add(DarkTheme.MUSIC, 3.5f * w);
		} else if (b == Blocks.AMETHYST_CLUSTER) {
			c.add(DarkTheme.MUSIC, 0.4f * w);
		}

		// --- мир снов
		else if (s.isIn(BlockTags.BEDS)) {
			c.add(DarkTheme.DREAM, 1.5f * w);
		} else if (s.isIn(BlockTags.WOOL)) {
			c.add(DarkTheme.DREAM, 0.25f * w);
		} else if (s.isIn(BlockTags.WOOL_CARPETS)) {
			c.add(DarkTheme.DREAM, 0.15f * w);
		} else if (s.isIn(BlockTags.CANDLES) || b == Blocks.END_ROD) {
			c.add(DarkTheme.DREAM, 0.3f * w);
		}

		// --- сокровищница
		else if (b == Blocks.CHEST || b == Blocks.TRAPPED_CHEST) {
			c.add(DarkTheme.TREASURE, 1.0f * w);
		} else if (b == Blocks.BARREL) {
			c.add(DarkTheme.TREASURE, 0.6f * w);
		} else if (b == Blocks.ENDER_CHEST || s.isIn(BlockTags.SHULKER_BOXES) || b == Blocks.RAW_GOLD_BLOCK) {
			c.add(DarkTheme.TREASURE, 1.5f * w);
		} else if (b == Blocks.GOLD_BLOCK || b == Blocks.EMERALD_BLOCK) {
			c.add(DarkTheme.TREASURE, 3.0f * w);
		} else if (b == Blocks.DIAMOND_BLOCK) {
			c.add(DarkTheme.TREASURE, 4.0f * w);
		} else if (b == Blocks.NETHERITE_BLOCK) {
			c.add(DarkTheme.TREASURE, 5.0f * w);
		} else if (b == Blocks.IRON_BLOCK || b == Blocks.LAPIS_BLOCK || b == Blocks.GILDED_BLACKSTONE) {
			c.add(DarkTheme.TREASURE, 0.9f * w);
		}

		// --- алхимия
		else if (b == Blocks.BREWING_STAND) {
			c.add(DarkTheme.ALCHEMY, 3.0f * w);
		} else if (s.isIn(BlockTags.CAULDRONS)) {
			c.add(DarkTheme.ALCHEMY, 1.5f * w);
		} else if (b == Blocks.NETHER_WART) {
			c.add(DarkTheme.ALCHEMY, 0.5f * w);
		} else if (b == Blocks.BROWN_MUSHROOM || b == Blocks.RED_MUSHROOM || b == Blocks.GLOWSTONE) {
			c.add(DarkTheme.ALCHEMY, 0.25f * w);
		}

		// --- глубина / древний город
		else if (b == Blocks.REINFORCED_DEEPSLATE) {
			c.reinforced++;
			c.add(DarkTheme.DEEP, 3.0f * w);
		} else if (b == Blocks.SCULK_SHRIEKER) {
			c.shriekers++;
			c.sculk++;
			c.add(DarkTheme.DEEP, 2.0f * w);
		} else if (b == Blocks.SCULK_CATALYST) {
			c.sculk++;
			c.add(DarkTheme.DEEP, 2.0f * w);
		} else if (b == Blocks.SCULK_SENSOR || b == Blocks.CALIBRATED_SCULK_SENSOR) {
			c.sculk++;
			c.add(DarkTheme.DEEP, 1.0f * w);
		} else if (b == Blocks.SCULK) {
			c.sculk++;
			c.add(DarkTheme.DEEP, 0.4f * w);
		} else if (b == Blocks.SCULK_VEIN) {
			c.add(DarkTheme.DEEP, 0.15f * w);
		} else if (b == Blocks.DEEPSLATE_TILES || b == Blocks.CRACKED_DEEPSLATE_TILES || b == Blocks.DEEPSLATE_BRICKS
				|| b == Blocks.CRACKED_DEEPSLATE_BRICKS || b == Blocks.CHISELED_DEEPSLATE || b == Blocks.POLISHED_DEEPSLATE) {
			c.deepslateBuilt++;
			c.add(DarkTheme.DEEP, 0.05f * w);
		} else if (b == Blocks.SOUL_LANTERN || b == Blocks.SOUL_FIRE) {
			c.add(DarkTheme.DEEP, 0.3f * w);
		}

		// --- деревня
		else if (b == Blocks.BELL) {
			c.bells++;
			c.add(DarkTheme.VILLAGE, 3.0f * w);
		} else if (b == Blocks.CARTOGRAPHY_TABLE || b == Blocks.FLETCHING_TABLE || b == Blocks.LOOM) {
			c.add(DarkTheme.VILLAGE, 1.0f * w);
		} else if (b == Blocks.HAY_BLOCK || b == Blocks.STONECUTTER) {
			c.add(DarkTheme.VILLAGE, 0.4f * w);
		}

		// --- обычный дом
		else if (b == Blocks.CRAFTING_TABLE || s.isIn(BlockTags.DOORS)) {
			c.add(DarkTheme.HOUSE, 0.5f * w);
		} else if (b == Blocks.SMOKER) {
			c.add(DarkTheme.HOUSE, 0.8f * w);
		} else if (s.isIn(BlockTags.CAMPFIRES)) {
			c.add(DarkTheme.HOUSE, 0.4f * w);
		}
	}
}
