package ru.danil.darkfountains.block;

import net.minecraft.block.Block;
import net.minecraft.block.BlockState;
import net.minecraft.block.ShapeContext;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.state.StateManager;
import net.minecraft.state.property.BooleanProperty;
import net.minecraft.text.Text;
import net.minecraft.util.ActionResult;
import net.minecraft.util.Hand;
import net.minecraft.util.hit.BlockHitResult;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.Vec3d;
import net.minecraft.util.math.random.Random;
import net.minecraft.util.shape.VoxelShape;
import net.minecraft.util.shape.VoxelShapes;
import net.minecraft.world.BlockView;
import net.minecraft.world.World;
import ru.danil.darkfountains.registry.ModItems;
import ru.danil.darkfountains.state.FountainState;
import ru.danil.darkfountains.world.DarkWorld;

/**
 * Тёмный фонтан. Запечатанный открывается ножом (или клинком рыцаря), открытый — ПКМ, чтобы войти во тьму.
 * Фонтан в тёмном мире ведёт обратно в реальность.
 */
public class DarkFountainBlock extends Block {
	public static final BooleanProperty OPEN = BooleanProperty.of("open");

	private static final VoxelShape BASE = VoxelShapes.union(
			Block.createCuboidShape(0, 0, 0, 16, 2, 16),
			Block.createCuboidShape(1, 2, 1, 15, 7, 15));
	private static final VoxelShape CLOSED_SHAPE = VoxelShapes.union(BASE, Block.createCuboidShape(6, 7, 6, 10, 9, 10));
	private static final VoxelShape OPEN_OUTLINE = VoxelShapes.union(BASE, Block.createCuboidShape(6.5, 7, 6.5, 9.5, 16, 9.5));

	public DarkFountainBlock(Settings settings) {
		super(settings);
		this.setDefaultState(this.stateManager.getDefaultState().with(OPEN, false));
	}

	@Override
	protected void appendProperties(StateManager.Builder<Block, BlockState> builder) {
		builder.add(OPEN);
	}

	@Override
	public VoxelShape getOutlineShape(BlockState state, BlockView world, BlockPos pos, ShapeContext context) {
		return state.get(OPEN) ? OPEN_OUTLINE : CLOSED_SHAPE;
	}

	@Override
	public VoxelShape getCollisionShape(BlockState state, BlockView world, BlockPos pos, ShapeContext context) {
		return state.get(OPEN) ? BASE : CLOSED_SHAPE;
	}

	/** Открытый фонтан в тёмном мире — единственная дорога домой, его нельзя сломать. */
	@Override
	public float calcBlockBreakingDelta(BlockState state, PlayerEntity player, BlockView world, BlockPos pos) {
		if (state.get(OPEN) && world instanceof World w && DarkWorld.isDarkWorld(w)) {
			return 0.0f;
		}
		return super.calcBlockBreakingDelta(state, player, world, pos);
	}

	private static boolean isKey(ItemStack stack) {
		return stack.isOf(ModItems.KNIFE) || stack.isOf(ModItems.DUSK_BLADE);
	}

	@Override
	public ActionResult onUse(BlockState state, World world, BlockPos pos, PlayerEntity player, Hand hand, BlockHitResult hit) {
		if (hand != Hand.MAIN_HAND) {
			return ActionResult.PASS;
		}
		if (!state.get(OPEN)) {
			// с ножом в руке клик обработает сам нож (откроет фонтан)
			if (isKey(player.getMainHandStack())) {
				return ActionResult.PASS;
			}
			if (!world.isClient) {
				player.sendMessage(Text.translatable("message.darkfountains.needs_knife"), true);
			}
			return ActionResult.success(world.isClient);
		}
		if (world.isClient) {
			return ActionResult.SUCCESS;
		}
		if (player instanceof ServerPlayerEntity sp && world instanceof ServerWorld sw) {
			BlockPos fountain = pos.toImmutable();
			if (DarkWorld.isDarkWorld(world)) {
				DarkWorld.runLater(() -> {
					if (sp.getServerWorld() == sw && !sp.isRemoved()) {
						DarkWorld.leave(sp);
					}
				});
			} else {
				DarkWorld.runLater(() -> {
					if (sp.getServerWorld() == sw && !sp.isRemoved() && sp.squaredDistanceTo(Vec3d.ofCenter(fountain)) < 64.0
							&& sw.getBlockState(fountain).isOf(this) && sw.getBlockState(fountain).get(OPEN)) {
						DarkWorld.enter(sp, sw, fountain);
					}
				});
			}
		}
		return ActionResult.CONSUME;
	}

	// ------------------------------------------------------------------ учёт открытых фонтанов

	@Override
	public void onBlockAdded(BlockState state, World world, BlockPos pos, BlockState oldState, boolean notify) {
		super.onBlockAdded(state, world, pos, oldState, notify);
		if (!(world instanceof ServerWorld sw) || DarkWorld.isDarkWorld(world)) {
			return;
		}
		FountainState fountains = FountainState.get(sw.getServer());
		if (state.get(OPEN)) {
			boolean wasOpen = oldState.isOf(this) && oldState.get(OPEN);
			if (!wasOpen) {
				fountains.addOpen(world, pos);
				DarkWorld.refreshInfo(sw, pos);
			}
		} else {
			fountains.removeOpen(world, pos);
		}
	}

	@Override
	public void onStateReplaced(BlockState state, World world, BlockPos pos, BlockState newState, boolean moved) {
		if (!newState.isOf(this) && world instanceof ServerWorld sw && !DarkWorld.isDarkWorld(world)) {
			FountainState fountains = FountainState.get(sw.getServer());
			fountains.removeOpen(world, pos);
			fountains.removeInfo(world, pos);
		}
		super.onStateReplaced(state, world, pos, newState, moved);
	}

	// ------------------------------------------------------------------ красота

	@Override
	public void randomDisplayTick(BlockState state, World world, BlockPos pos, Random random) {
		double x = pos.getX() + 0.5;
		double y = pos.getY();
		double z = pos.getZ() + 0.5;
		if (!state.get(OPEN)) {
			if (random.nextInt(4) == 0) {
				world.addParticle(ParticleTypes.SMOKE, x + (random.nextDouble() - 0.5) * 0.3, y + 0.6, z + (random.nextDouble() - 0.5) * 0.3,
						0.0, 0.02, 0.0);
			}
			return;
		}
		for (int i = 0; i < 3; i++) {
			world.addParticle(ParticleTypes.REVERSE_PORTAL, x + (random.nextDouble() - 0.5) * 0.6, y + 0.4, z + (random.nextDouble() - 0.5) * 0.6,
					0.0, 0.05 + random.nextDouble() * 0.05, 0.0);
		}
		world.addParticle(ParticleTypes.SQUID_INK, x, y + 1.6 + random.nextDouble() * 0.3, z,
				(random.nextDouble() - 0.5) * 0.08, 0.02, (random.nextDouble() - 0.5) * 0.08);
		if (random.nextInt(3) == 0) {
			world.addParticle(ParticleTypes.ENCHANT, x + (random.nextDouble() - 0.5) * 2.0, y + 1.0 + random.nextDouble(),
					z + (random.nextDouble() - 0.5) * 2.0, (random.nextDouble() - 0.5) * 0.5, -0.2, (random.nextDouble() - 0.5) * 0.5);
		}
		if (random.nextInt(60) == 0) {
			world.playSound(x, y + 0.5, z, SoundEvents.BLOCK_BEACON_AMBIENT, SoundCategory.BLOCKS, 0.6f, 0.5f + random.nextFloat() * 0.1f, false);
		}
	}
}
