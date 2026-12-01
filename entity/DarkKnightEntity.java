package ru.danil.darkfountains.entity;

import java.util.List;
import java.util.UUID;

import net.minecraft.block.BlockState;
import net.minecraft.entity.Entity;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.EquipmentSlot;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.ai.goal.LookAroundGoal;
import net.minecraft.entity.ai.goal.MeleeAttackGoal;
import net.minecraft.entity.ai.goal.RevengeGoal;
import net.minecraft.entity.ai.goal.SwimGoal;
import net.minecraft.entity.ai.goal.WanderAroundFarGoal;
import net.minecraft.entity.attribute.DefaultAttributeContainer;
import net.minecraft.entity.attribute.EntityAttributes;
import net.minecraft.entity.boss.BossBar;
import net.minecraft.entity.boss.ServerBossBar;
import net.minecraft.entity.damage.DamageSource;
import net.minecraft.entity.data.DataTracker;
import net.minecraft.entity.data.TrackedData;
import net.minecraft.entity.data.TrackedDataHandlerRegistry;
import net.minecraft.entity.effect.StatusEffectInstance;
import net.minecraft.entity.effect.StatusEffects;
import net.minecraft.entity.mob.HostileEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.ItemStack;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.registry.tag.DamageTypeTags;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvent;
import net.minecraft.sound.SoundEvents;
import net.minecraft.text.Text;
import net.minecraft.util.Hand;
import net.minecraft.util.math.BlockPos;
import net.minecraft.util.math.MathHelper;
import net.minecraft.util.math.Vec3d;
import net.minecraft.world.Heightmap;
import net.minecraft.world.World;
import ru.danil.darkfountains.ModConfig;
import ru.danil.darkfountains.block.DarkFountainBlock;
import ru.danil.darkfountains.registry.ModBlocks;
import ru.danil.darkfountains.registry.ModItems;
import ru.danil.darkfountains.state.FountainState;
import ru.danil.darkfountains.util.DarkDamage;
import ru.danil.darkfountains.world.DarkWorld;

/**
 * Сумрачный рыцарь. Большую часть времени скрыт: невидим, неуязвим и бродит, открывая тёмные фонтаны.
 *
 * Когда игрок подходит близко, рыцарь решает: в 70% случаев он ускользает (исчезает и переносится далеко),
 * в 30% — выходит из тени и вступает в бой. Иногда его можно лишь мельком увидеть издалека.
 * В бою: удары клинком, веер звёздных снарядов, рывки за спину. Раненый может один раз сбежать.
 */
public class DarkKnightEntity extends HostileEntity {
	public static final int HIDDEN = 0;
	public static final int GLIMPSE = 1;
	public static final int REVEALED = 2;

	private static final TrackedData<Integer> STATE = DataTracker.registerData(DarkKnightEntity.class, TrackedDataHandlerRegistry.INTEGER);

	private final ServerBossBar bossBar = new ServerBossBar(this.getDisplayName(), BossBar.Color.PURPLE, BossBar.Style.NOTCHED_10);
	private int encounterCooldown = 60;
	private int glimpseTimer;
	private int nextGlimpse = 600;
	private UUID glimpsePlayer;
	private int fountainCooldown;
	private int lostTargetTicks;
	private int volleyCooldown = 80;
	private int dashCooldown = 120;
	private boolean escapeUsed;

	public DarkKnightEntity(EntityType<? extends DarkKnightEntity> type, World world) {
		super(type, world);
		this.experiencePoints = 100;
		this.fountainCooldown = 900 + this.random.nextInt(1800);
		this.setEquipmentDropChance(EquipmentSlot.MAINHAND, 0.0f);
		this.applyState(HIDDEN);
	}

	public static DefaultAttributeContainer.Builder createKnightAttributes() {
		return HostileEntity.createHostileAttributes()
				.add(EntityAttributes.GENERIC_MAX_HEALTH, ModConfig.KNIGHT_MAX_HEALTH)
				.add(EntityAttributes.GENERIC_MOVEMENT_SPEED, 0.32)
				.add(EntityAttributes.GENERIC_ATTACK_DAMAGE, 9.0)
				.add(EntityAttributes.GENERIC_FOLLOW_RANGE, 40.0)
				.add(EntityAttributes.GENERIC_ARMOR, 8.0)
				.add(EntityAttributes.GENERIC_KNOCKBACK_RESISTANCE, 0.6);
	}

	@Override
	protected void initDataTracker() {
		super.initDataTracker();
		this.dataTracker.startTracking(STATE, HIDDEN);
	}

	@Override
	protected void initGoals() {
		this.goalSelector.add(0, new SwimGoal(this));
		this.goalSelector.add(2, new MeleeAttackGoal(this, 1.15, true));
		this.goalSelector.add(5, new WanderAroundFarGoal(this, 0.8, 0.001f));
		this.goalSelector.add(7, new LookAroundGoal(this));
		this.targetSelector.add(1, new RevengeGoal(this));
	}

	// ------------------------------------------------------------------ состояние

	public int getKnightState() {
		return this.dataTracker.get(STATE);
	}

	public boolean isHidden() {
		return this.getKnightState() == HIDDEN;
	}

	public boolean isRevealed() {
		return this.getKnightState() == REVEALED;
	}

	private void applyState(int state) {
		this.dataTracker.set(STATE, state);
		this.setInvisible(state == HIDDEN);
		this.setSilent(state != REVEALED);
		this.bossBar.setVisible(state == REVEALED);
		this.equipStack(EquipmentSlot.MAINHAND, state == REVEALED ? new ItemStack(ModItems.DUSK_BLADE) : ItemStack.EMPTY);
		if (state != REVEALED) {
			this.setTarget(null);
		}
	}

	// ------------------------------------------------------------------ неуловимость

	@Override
	public boolean isInvulnerableTo(DamageSource source) {
		if (!this.isRevealed() && !source.isIn(DamageTypeTags.BYPASSES_INVULNERABILITY)) {
			return true;
		}
		return super.isInvulnerableTo(source);
	}

	@Override
	public boolean isAttackable() {
		return this.isRevealed();
	}

	@Override
	public boolean canHit() {
		return !this.isHidden() && super.canHit();
	}

	@Override
	public boolean isPushable() {
		return this.isRevealed();
	}

	@Override
	protected void playStepSound(BlockPos pos, BlockState state) {
		if (this.isRevealed()) {
			super.playStepSound(pos, state);
		}
	}

	private static boolean validTarget(Entity e) {
		return e instanceof PlayerEntity p && p.isAlive() && !p.isSpectator() && !p.isCreative();
	}

	@Override
	protected void mobTick() {
		super.mobTick();
		if (!(this.getWorld() instanceof ServerWorld world)) {
			return;
		}
		if (this.encounterCooldown > 0) {
			this.encounterCooldown--;
		}
		switch (this.getKnightState()) {
			case GLIMPSE -> this.tickGlimpse(world);
			case REVEALED -> this.tickRevealed(world);
			default -> this.tickHidden(world);
		}
		this.bossBar.setPercent(this.getHealth() / this.getMaxHealth());
	}

	private void tickHidden(ServerWorld world) {
		PlayerEntity player = world.getClosestPlayer(this.getX(), this.getY(), this.getZ(), 48.0, DarkKnightEntity::validTarget);
		if (player != null) {
			double d = this.distanceTo(player);
			if (d < ModConfig.KNIGHT_NOTICE_DISTANCE && this.encounterCooldown <= 0) {
				this.encounter(world, player);
				return;
			}
			if (--this.nextGlimpse <= 0 && d > 16.0) {
				this.startGlimpse(player);
				return;
			}
		}
		if (this.fountainCooldown > 0) {
			this.fountainCooldown--;
		} else {
			if (player == null || this.distanceTo(player) > 24.0) {
				this.tryOpenFountain(world);
			}
			this.fountainCooldown = 2400 + this.random.nextInt(3600);
		}
	}

	private void encounter(ServerWorld world, PlayerEntity player) {
		if (this.random.nextFloat() < ModConfig.KNIGHT_ELUSIVE_CHANCE) {
			player.sendMessage(Text.translatable("message.darkfountains.knight_vanish"), true);
			this.vanish(world, player);
			this.encounterCooldown = 300 + this.random.nextInt(300);
		} else {
			this.reveal(world, player);
		}
	}

	private void startGlimpse(PlayerEntity player) {
		this.applyState(GLIMPSE);
		this.glimpseTimer = 50;
		this.glimpsePlayer = player.getUuid();
		this.getNavigation().stop();
		player.sendMessage(Text.translatable("message.darkfountains.knight_glimpse"), true);
		this.nextGlimpse = 900 + this.random.nextInt(1500);
	}

	private void tickGlimpse(ServerWorld world) {
		this.getNavigation().stop();
		PlayerEntity player = this.glimpsePlayer == null ? null : world.getPlayerByUuid(this.glimpsePlayer);
		if (player != null) {
			this.getLookControl().lookAt(player, 30.0f, 30.0f);
			if (this.distanceTo(player) < ModConfig.KNIGHT_NOTICE_DISTANCE && this.encounterCooldown <= 0) {
				this.encounter(world, player);
				return;
			}
		}
		if (this.random.nextInt(3) == 0) {
			world.spawnParticles(ParticleTypes.LARGE_SMOKE, this.getX(), this.getBodyY(0.5), this.getZ(), 1, 0.3, 0.6, 0.3, 0.0);
		}
		if (--this.glimpseTimer <= 0) {
			this.vanish(world, player);
		}
	}

	/** Для команды /darkfountains spawnknight revealed: рыцарь сразу выходит на бой. */
	public void forceReveal(PlayerEntity player) {
		if (this.getWorld() instanceof ServerWorld world) {
			this.reveal(world, player);
		}
	}

	private void reveal(ServerWorld world, PlayerEntity player) {
		this.applyState(REVEALED);
		this.setTarget(player);
		this.lostTargetTicks = 0;
		world.spawnParticles(ParticleTypes.SOUL_FIRE_FLAME, this.getX(), this.getBodyY(0.5), this.getZ(), 40, 0.4, 0.9, 0.4, 0.05);
		world.spawnParticles(ParticleTypes.LARGE_SMOKE, this.getX(), this.getBodyY(0.5), this.getZ(), 30, 0.5, 1.0, 0.5, 0.02);
		world.playSound(null, this.getBlockPos(), SoundEvents.ENTITY_ILLUSIONER_MIRROR_MOVE, SoundCategory.HOSTILE, 1.5f, 0.6f);
		world.playSound(null, this.getBlockPos(), SoundEvents.ENTITY_WARDEN_HEARTBEAT, SoundCategory.HOSTILE, 2.0f, 0.6f);
		for (ServerPlayerEntity p : world.getPlayers(p -> p.squaredDistanceTo(this) < 48.0 * 48.0)) {
			p.sendMessage(Text.translatable("message.darkfountains.knight_reveal"), true);
		}
	}

	/** Исчезает и переносится далеко от игрока. */
	private void vanish(ServerWorld world, PlayerEntity near) {
		world.spawnParticles(ParticleTypes.PORTAL, this.getX(), this.getBodyY(0.5), this.getZ(), 40, 0.4, 0.9, 0.4, 0.3);
		world.spawnParticles(ParticleTypes.LARGE_SMOKE, this.getX(), this.getBodyY(0.5), this.getZ(), 15, 0.3, 0.8, 0.3, 0.02);
		world.playSound(null, this.getBlockPos(), SoundEvents.ENTITY_ENDERMAN_TELEPORT, SoundCategory.HOSTILE, 1.0f, 0.5f);
		this.applyState(HIDDEN);
		this.getNavigation().stop();
		Vec3d from = near != null ? near.getPos() : this.getPos();
		this.teleportAway(world, from);
	}

	private boolean teleportAway(ServerWorld world, Vec3d from) {
		for (int i = 0; i < 16; i++) {
			double angle = this.random.nextDouble() * Math.PI * 2.0;
			double dist = 40.0 + this.random.nextDouble() * 40.0;
			int x = MathHelper.floor(from.x + Math.cos(angle) * dist);
			int z = MathHelper.floor(from.z + Math.sin(angle) * dist);
			if (!world.isChunkLoaded(x >> 4, z >> 4)) {
				continue;
			}
			int y = world.getTopY(Heightmap.Type.MOTION_BLOCKING_NO_LEAVES, x, z);
			BlockPos below = new BlockPos(x, y - 1, z);
			if (y <= world.getBottomY() + 1 || !world.getBlockState(below).isSolidBlock(world, below)
					|| !world.getFluidState(below.up()).isEmpty()) {
				continue;
			}
			this.requestTeleport(x + 0.5, y, z + 0.5);
			return true;
		}
		return false;
	}

	private void tickRevealed(ServerWorld world) {
		LivingEntity target = this.getTarget();
		if (target == null || !target.isAlive() || this.squaredDistanceTo(target) > 48.0 * 48.0) {
			if (++this.lostTargetTicks > 200) {
				this.vanish(world, null);
				this.encounterCooldown = 600;
			}
			return;
		}
		this.lostTargetTicks = 0;
		if (!this.escapeUsed && this.getHealth() < this.getMaxHealth() * 0.35f) {
			this.escapeUsed = true;
			if (this.random.nextFloat() < ModConfig.KNIGHT_ESCAPE_CHANCE) {
				for (ServerPlayerEntity p : world.getPlayers(p -> p.squaredDistanceTo(this) < 48.0 * 48.0)) {
					p.sendMessage(Text.translatable("message.darkfountains.knight_escape"), true);
				}
				this.vanish(world, target instanceof PlayerEntity p ? p : null);
				this.encounterCooldown = 1200;
				return;
			}
		}
		double d = this.distanceTo(target);
		if (--this.volleyCooldown <= 0 && d > 5.0 && d < 22.0 && this.canSee(target)) {
			this.starVolley(world, target);
			this.volleyCooldown = 90 + this.random.nextInt(40);
		}
		if (--this.dashCooldown <= 0 && d > 3.0 && d < 20.0) {
			if (this.random.nextBoolean()) {
				this.dashBehind(world, target);
			}
			this.dashCooldown = 140 + this.random.nextInt(60);
		}
	}

	private void starVolley(ServerWorld world, LivingEntity target) {
		double dx = target.getX() - this.getX();
		double dy = target.getBodyY(0.5) - this.getEyeY();
		double dz = target.getZ() - this.getZ();
		for (int i = -1; i <= 1; i++) {
			double a = Math.toRadians(i * 12.0);
			double rx = dx * Math.cos(a) - dz * Math.sin(a);
			double rz = dx * Math.sin(a) + dz * Math.cos(a);
			DarkBoltEntity bolt = new DarkBoltEntity(world, this, BoltKind.STAR, 7.0f);
			bolt.setVelocity(rx, dy, rz, 1.3f, 1.0f);
			world.spawnEntity(bolt);
		}
		this.swingHand(Hand.MAIN_HAND);
		world.playSound(null, this.getBlockPos(), SoundEvents.ENTITY_EVOKER_CAST_SPELL, SoundCategory.HOSTILE, 1.2f, 0.8f);
	}

	private void dashBehind(ServerWorld world, LivingEntity target) {
		Vec3d look = target.getRotationVector();
		Vec3d dest = new Vec3d(target.getX() - look.x * 2.5, target.getY(), target.getZ() - look.z * 2.5);
		if (!world.isSpaceEmpty(this, this.getBoundingBox().offset(dest.subtract(this.getPos())))) {
			return;
		}
		world.spawnParticles(ParticleTypes.PORTAL, this.getX(), this.getBodyY(0.5), this.getZ(), 25, 0.3, 0.8, 0.3, 0.3);
		this.requestTeleport(dest.x, dest.y, dest.z);
		world.spawnParticles(ParticleTypes.REVERSE_PORTAL, dest.x, dest.y + 1.0, dest.z, 25, 0.3, 0.8, 0.3, 0.1);
		world.playSound(null, this.getBlockPos(), SoundEvents.ENTITY_ENDERMAN_TELEPORT, SoundCategory.HOSTILE, 1.0f, 0.7f);
		this.getLookControl().lookAt(target, 90.0f, 90.0f);
	}

	@Override
	public boolean tryAttack(Entity target) {
		float amount = DarkDamage.reduce(target, (float) this.getAttributeValue(EntityAttributes.GENERIC_ATTACK_DAMAGE));
		boolean hit = target.damage(this.getDamageSources().mobAttack(this), amount);
		if (hit) {
			this.applyDamageEffects(this, target);
			if (target instanceof LivingEntity living) {
				float yaw = this.getYaw() * MathHelper.RADIANS_PER_DEGREE;
				living.takeKnockback(0.8, MathHelper.sin(yaw), -MathHelper.cos(yaw));
				if (!DarkDamage.wearsMantle(living)) {
					living.addStatusEffect(new StatusEffectInstance(StatusEffects.DARKNESS, 60, 0), this);
				}
			}
			this.onAttacking(target);
		}
		return hit;
	}

	// ------------------------------------------------------------------ фонтаны

	private void tryOpenFountain(ServerWorld world) {
		if (DarkWorld.isDarkWorld(world) || FountainState.get(world.getServer()).count() >= ModConfig.MAX_AUTO_FOUNTAINS) {
			return;
		}
		BlockPos pos = this.getBlockPos();
		BlockState here = world.getBlockState(pos);
		BlockPos below = pos.down();
		if (!(here.isAir() || here.isReplaceable()) || !world.getBlockState(below).isSolidBlock(world, below)) {
			return;
		}
		world.setBlockState(pos, ModBlocks.DARK_FOUNTAIN.getDefaultState().with(DarkFountainBlock.OPEN, true));
		world.playSound(null, pos, SoundEvents.BLOCK_END_PORTAL_SPAWN, SoundCategory.HOSTILE, 1.0f, 0.5f);
		world.spawnParticles(ParticleTypes.SQUID_INK, pos.getX() + 0.5, pos.getY() + 1.0, pos.getZ() + 0.5, 30, 0.4, 0.5, 0.4, 0.05);
		List<ServerPlayerEntity> near = world.getPlayers(p -> p.squaredDistanceTo(this) < 64.0 * 64.0);
		for (ServerPlayerEntity p : near) {
			p.sendMessage(Text.translatable("message.darkfountains.knight_opened"), true);
		}
	}

	// ------------------------------------------------------------------ полоса здоровья, смерть, звуки

	@Override
	public void onStartedTrackingBy(ServerPlayerEntity player) {
		super.onStartedTrackingBy(player);
		this.bossBar.addPlayer(player);
	}

	@Override
	public void onStoppedTrackingBy(ServerPlayerEntity player) {
		super.onStoppedTrackingBy(player);
		this.bossBar.removePlayer(player);
	}

	@Override
	public void onDeath(DamageSource damageSource) {
		super.onDeath(damageSource);
		if (this.getWorld() instanceof ServerWorld world && damageSource.getAttacker() instanceof PlayerEntity killer) {
			world.getServer().getPlayerManager().broadcast(
					Text.translatable("message.darkfountains.knight_defeated", killer.getDisplayName()), false);
		}
		this.bossBar.clearPlayers();
	}

	@Override
	public boolean canImmediatelyDespawn(double distanceSquared) {
		return false;
	}

	@Override
	protected SoundEvent getAmbientSound() {
		return this.isRevealed() ? SoundEvents.ENTITY_WITHER_SKELETON_AMBIENT : null;
	}

	@Override
	protected SoundEvent getHurtSound(DamageSource source) {
		return SoundEvents.ENTITY_WITHER_SKELETON_HURT;
	}

	@Override
	protected SoundEvent getDeathSound() {
		return SoundEvents.ENTITY_WITHER_SKELETON_DEATH;
	}

	@Override
	public void writeCustomDataToNbt(NbtCompound nbt) {
		super.writeCustomDataToNbt(nbt);
		nbt.putBoolean("EscapeUsed", this.escapeUsed);
		nbt.putInt("FountainCooldown", this.fountainCooldown);
	}

	@Override
	public void readCustomDataFromNbt(NbtCompound nbt) {
		super.readCustomDataFromNbt(nbt);
		this.escapeUsed = nbt.getBoolean("EscapeUsed");
		this.fountainCooldown = nbt.getInt("FountainCooldown");
		this.applyState(HIDDEN);
	}
}
