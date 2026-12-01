package ru.danil.darkfountains.world;

import com.mojang.serialization.Codec;
import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.block.Blocks;
import net.minecraft.block.ChestBlock;
import net.minecraft.block.entity.LootableContainerBlockEntity;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Direction;
import net.minecraft.util.math.random.Random;
import net.minecraft.world.Heightmap;
import net.minecraft.world.StructureWorldAccess;
import net.minecraft.world.gen.feature.DefaultFeatureConfig;
import net.minecraft.world.gen.feature.Feature;
import net.minecraft.world.gen.feature.util.FeatureContext;
import ru.danil.darkfountains.DarkFountainsMod;
import ru.danil.darkfountains.registry.ModBlocks;

/**
 * Руины с запечатанным тёмным фонтаном — изредка встречаются в обычном мире.
 * Фонтан закрыт: откройте его ножом, если не боитесь.
 */
public class FountainRuinFeature extends Feature<DefaultFeatureConfig> {
	private static final int FLAGS = Block.NOTIFY_LISTENERS;

	public FountainRuinFeature(Codec<DefaultFeatureConfig> codec) {
		super(codec);
	}

	@Override
	public boolean generate(FeatureContext<DefaultFeatureConfig> context) {
		StructureWorldAccess world = context.getWorld();
		Random random = context.getRandom();
		BlockPos origin = context.getOrigin();
		BlockPos ground = origin.down();
		if (!world.getBlockState(ground).isSolidBlock(world, ground) || !world.getFluidState(origin).isEmpty()
				|| !world.getFluidState(ground).isEmpty()) {
			return false;
		}
		// только на ровном месте
		int min = Integer.MAX_VALUE;
		int max = Integer.MIN_VALUE;
		for (int dx = -2; dx <= 2; dx += 2) {
			for (int dz = -2; dz <= 2; dz += 2) {
				int y = world.getTopY(Heightmap.Type.WORLD_SURFACE_WG, origin.getX() + dx, origin.getZ() + dz);
				min = Math.min(min, y);
				max = Math.max(max, y);
			}
		}
		if (max - min > 2) {
			return false;
		}

		BlockState[] floor = {
				Blocks.CRACKED_STONE_BRICKS.getDefaultState(), Blocks.MOSSY_STONE_BRICKS.getDefaultState(),
				Blocks.STONE_BRICKS.getDefaultState(), Blocks.CRACKED_POLISHED_BLACKSTONE_BRICKS.getDefaultState()};
		for (int dx = -2; dx <= 2; dx++) {
			for (int dz = -2; dz <= 2; dz++) {
				boolean ring = Math.abs(dx) == 2 || Math.abs(dz) == 2;
				BlockPos top = origin.add(dx, -1, dz);
				if (ring && random.nextFloat() < 0.2f) {
					continue; // выщербленный край
				}
				world.setBlockState(top, ring ? floor[random.nextInt(floor.length)] : Blocks.POLISHED_BLACKSTONE_BRICKS.getDefaultState(), FLAGS);
				for (int dy = 1; dy <= 4; dy++) {
					BlockPos below = top.down(dy);
					BlockState s = world.getBlockState(below);
					if (!s.isAir() && !s.isReplaceable() && s.getFluidState().isEmpty()) {
						break;
					}
					world.setBlockState(below, Blocks.COBBLESTONE.getDefaultState(), FLAGS);
				}
				for (int dy = 0; dy < 4; dy++) {
					BlockPos above = origin.add(dx, dy, dz);
					if (world.getBlockState(above).isReplaceable()) {
						world.setBlockState(above, Blocks.AIR.getDefaultState(), FLAGS);
					}
				}
			}
		}
		// обломки колонн по углам
		for (int sx = -2; sx <= 2; sx += 4) {
			for (int sz = -2; sz <= 2; sz += 4) {
				int height = 1 + random.nextInt(3);
				for (int dy = 0; dy < height; dy++) {
					world.setBlockState(origin.add(sx, dy, sz), (random.nextBoolean() ? Blocks.POLISHED_BLACKSTONE_BRICKS
							: Blocks.CRACKED_POLISHED_BLACKSTONE_BRICKS).getDefaultState(), FLAGS);
				}
				if (height == 3 && random.nextBoolean()) {
					world.setBlockState(origin.add(sx, height, sz), Blocks.SOUL_LANTERN.getDefaultState(), FLAGS);
				}
			}
		}
		world.setBlockState(origin, ModBlocks.DARK_FOUNTAIN.getDefaultState(), FLAGS);
		if (random.nextFloat() < 0.6f) {
			BlockPos chest = origin.add(1, 0, -1);
			world.setBlockState(chest, Blocks.CHEST.getDefaultState().with(ChestBlock.FACING, Direction.Type.HORIZONTAL.random(random)), FLAGS);
			LootableContainerBlockEntity.setLootTable(world, random, chest, DarkFountainsMod.id("chests/fountain_ruin"));
		}
		if (random.nextFloat() < 0.5f) {
			world.setBlockState(origin.add(-1, 0, 1), Blocks.COBWEB.getDefaultState(), FLAGS);
		}
		if (random.nextFloat() < 0.4f) {
			world.setBlockState(origin.add(-1, 0, -1), Blocks.WITHER_ROSE.getDefaultState(), FLAGS);
		}
		return true;
	}
}
