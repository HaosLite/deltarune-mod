package ru.danil.darkfountains.entity;

import java.util.EnumSet;

import net.minecraft.entity.Entity;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.ai.goal.ActiveTargetGoal;
import net.minecraft.entity.ai.goal.Goal;
import net.minecraft.entity.ai.goal.LookAroundGoal;
import net.minecraft.entity.ai.goal.LookAtEntityGoal;
import net.minecraft.entity.ai.goal.MeleeAttackGoal;
import net.minecraft.entity.ai.goal.RevengeGoal;
import net.minecraft.entity.ai.goal.SwimGoal;
import net.minecraft.entity.ai.goal.WanderAroundFarGoal;
import net.minecraft.entity.attribute.DefaultAttributeContainer;
import net.minecraft.entity.attribute.EntityAttributeInstance;
import net.minecraft.entity.attribute.EntityAttributes;
import net.minecraft.entity.damage.DamageSource;
import net.minecraft.entity.data.DataTracker;
import net.minecraft.entity.data.TrackedData;
import net.minecraft.entity.data.TrackedDataHandlerRegistry;
import net.minecraft.entity.effect.StatusEffectInstance;
import net.minecraft.entity.mob.HostileEntity;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.sound.SoundEvent;
import net.minecraft.sound.SoundEvents;
import net.minecraft.text.Text;
import net.minecraft.util.math.MathHelper;
import net.minecraft.util.math.Vec3d;
import net.minecraft.world.World;
import ru.danil.darkfountains.state.FountainState;
import ru.danil.darkfountains.util.DarkDamage;

/**
 * Общее существо тёмных миров. Вид, характеристики и поведение берутся из {@link DarkMobKind}.
 */
public class DarkCreatureEntity extends HostileEntity {
	private static final TrackedData<Boolean> ELITE = DataTracker.registerData(DarkCreatureEntity.class, TrackedDataHandlerRegistry.BOOLEAN);

	private DarkMobKind cachedKind;
	private int boltCooldown = 40;
	private boolean fadesWithProphecy;
	private int fadeCheck;

	public DarkCreatureEntity(EntityType<? extends DarkCreatureEntity> type, World world) {
		super(type, world);
		this.experiencePoints = this.kind().xp;
		if (this.kind().floats()) {
			this.setNoGravity(true);
		}
	}

	public static DefaultAttributeContainer.Builder createAttributes(DarkMobKind kind) {
		return HostileEntity.createHostileAttributes()
				.add(EntityAttributes.GENERIC_MAX_HEALTH, kind.health)
				.add(EntityAttributes.GENERIC_ATTACK_DAMAGE, kind.damage)
				.add(EntityAttributes.GENERIC_MOVEMENT_SPEED, kind.speed)
				.add(EntityAttributes.GENERIC_ARMOR, kind.armor)
				.add(EntityAttributes.GENERIC_FOLLOW_RANGE, 28.0);
	}

	public DarkMobKind kind() {
		if (this.cachedKind == null) {
			DarkMobKind k = DarkMobKind.of(this.getType());
			this.cachedKind = k != null ? k : DarkMobKind.BOOKLING;
		}
		return this.cachedKind;
	}

	@Override
	protected void initDataTracker() {
		super.initDataTracker();
		this.dataTracker.startTracking(ELITE, false);
	}

	@Override
	protected void initGoals() {
		DarkMobKind k = this.kind();
		this.goalSelector.add(0, new SwimGoal(this));
		if (k.floats()) {
			this.goalSelector.add(2, new FloatChaseGoal(this));
			this.goalSelector.add(6, new FloatWanderGoal(this));
		} else {
			this.goalSelector.add(3, new MeleeAttackGoal(this, 1.1, false));
			this.goalSelector.add(6, new WanderAroundFarGoal(this, 0.8, 0.001f));
		}
		this.goalSelector.add(7, new LookAtEntityGoal(this, PlayerEntity.class, 10.0f));
		this.goalSelector.add(8, new LookAroundGoal(this));
		this.targetSelector.add(1, new RevengeGoal(this, DarkCreatureEntity.class));
		this.targetSelector.add(2, new ActiveTargetGoal<>(this, PlayerEntity.class, true));
	}

	// ------------------------------------------------------------------ страж региона

	public boolean isElite() {
		return this.dataTracker.get(ELITE);
	}

	public void makeElite() {
		this.dataTracker.set(ELITE, true);
		EntityAttributeInstance health = this.getAttributeInstance(EntityAttributes.GENERIC_MAX_HEALTH);
		if (health != null) {
			health.setBaseValue(this.kind().health * 3.0);
		}
		EntityAttributeInstance damage = this.getAttributeInstance(EntityAttributes.GENERIC_ATTACK_DAMAGE);
		if (damage != null) {
			damage.setBaseValue(this.kind().damage * 1.5);
		}
		this.setHealth(this.getMaxHealth());
		this.setCustomName(Text.translatable("message.darkfountains.guardian", this.getType().getName()));
		this.setCustomNameVisible(true);
		this.setPersistent();
		this.experiencePoints = this.kind().xp * 4;
	}

	public void setFadesWithProphecy(boolean value) {
		this.fadesWithProphecy = value;
	}

	@Override
	public boolean canImmediatelyDespawn(double distanceSquared) {
		return !this.isElite() && super.canImmediatelyDespawn(distanceSquared);
	}

	// ------------------------------------------------------------------ бой

	@Override
	public boolean tryAttack(Entity target) {
		float amount = DarkDamage.reduce(target, (float) this.getAttributeValue(EntityAttributes.GENERIC_ATTACK_DAMAGE));
		boolean hit = target.damage(this.getDamageSources().mobAttack(this), amount);
		if (hit) {
			this.applyDamageEffects(this, target);
			if (target instanceof LivingEntity living) {
				float yaw = this.getYaw() * MathHelper.RADIANS_PER_DEGREE;
				living.takeKnockback(0.4, MathHelper.sin(yaw), -MathHelper.cos(yaw));
				if (this.kind().hitEffect != null) {
					living.addStatusEffect(new StatusEffectInstance(this.kind().hitEffect, this.kind().hitEffectTicks, 0), this);
				}
			}
			this.onAttacking(target);
		}
		return hit;
	}

	@Override
	protected void mobTick() {
		super.mobTick();
		BoltKind bolt = this.kind().bolt;
		LivingEntity target = this.getTarget();
		if (bolt != null && target != null && target.isAlive()) {
			if (--this.boltCooldown <= 0) {
				double dist = this.distanceTo(target);
				boolean melee = !this.kind().floats() && dist < 3.0;
				if (!melee && dist < 18.0 && this.canSee(target)) {
					this.shootBolt(target, bolt);
					this.boltCooldown = 45 + this.random.nextInt(30);
				} else {
					this.boltCooldown = 10;
				}
			}
		}
		if (this.fadesWithProphecy && ++this.fadeCheck >= 100) {
			this.fadeCheck = 0;
			if (this.getWorld() instanceof ServerWorld world && FountainState.get(world.getServer()).count() == 0) {
				world.spawnParticles(ParticleTypes.LARGE_SMOKE, this.getX(), this.getBodyY(0.5), this.getZ(), 20, 0.3, 0.3, 0.3, 0.02);
				this.discard();
			}
		}
	}

	private void shootBolt(LivingEntity target, BoltKind bolt) {
		float damage = (float) (this.getAttributeValue(EntityAttributes.GENERIC_ATTACK_DAMAGE) * 0.8 + 1.0);
		DarkBoltEntity entity = new DarkBoltEntity(this.getWorld(), this, bolt, damage);
		double dx = target.getX() - this.getX();
		double dy = target.getBodyY(0.5) - entity.getY();
		double dz = target.getZ() - this.getZ();
		entity.setVelocity(dx, dy, dz, 0.9f, 3.0f);
		this.getWorld().spawnEntity(entity);
		this.playSound(SoundEvents.ENTITY_ILLUSIONER_CAST_SPELL, 0.6f, 1.4f + this.random.nextFloat() * 0.3f);
		this.swingHand(net.minecraft.util.Hand.MAIN_HAND);
	}

	@Override
	public boolean handleFallDamage(float fallDistance, float damageMultiplier, DamageSource damageSource) {
		if (this.kind().floats()) {
			return false;
		}
		return super.handleFallDamage(fallDistance, damageMultiplier, damageSource);
	}

	// ------------------------------------------------------------------ звуки и сохранение

	@Override
	protected SoundEvent getAmbientSound() {
		return this.kind().ambientSound;
	}

	@Override
	protected SoundEvent getHurtSound(DamageSource source) {
		return this.kind().hurtSound;
	}

	@Override
	protected SoundEvent getDeathSound() {
		return this.kind().deathSound;
	}

	@Override
	public void writeCustomDataToNbt(NbtCompound nbt) {
		super.writeCustomDataToNbt(nbt);
		nbt.putBoolean("Elite", this.isElite());
		nbt.putBoolean("FadesWithProphecy", this.fadesWithProphecy);
	}

	@Override
	public void readCustomDataFromNbt(NbtCompound nbt) {
		super.readCustomDataFromNbt(nbt);
		if (nbt.getBoolean("Elite")) {
			this.dataTracker.set(ELITE, true);
		}
		this.fadesWithProphecy = nbt.getBoolean("FadesWithProphecy");
	}

	// ------------------------------------------------------------------ полёт

	/** Парит возле цели, держась чуть выше и не подлетая вплотную. */
	static class FloatChaseGoal extends Goal {
		private final DarkCreatureEntity mob;

		FloatChaseGoal(DarkCreatureEntity mob) {
			this.mob = mob;
			this.setControls(EnumSet.of(Goal.Control.MOVE, Goal.Control.LOOK));
		}

		@Override
		public boolean canStart() {
			LivingEntity target = this.mob.getTarget();
			return target != null && target.isAlive();
		}

		@Override
		public boolean shouldRunEveryTick() {
			return true;
		}

		@Override
		public void tick() {
			LivingEntity target = this.mob.getTarget();
			if (target == null) {
				return;
			}
			this.mob.getLookControl().lookAt(target, 30.0f, 30.0f);
			double hover = 2.2 + Math.sin(this.mob.age * 0.05) * 0.6;
			Vec3d goal = target.getPos().add(0, hover, 0);
			Vec3d to = goal.subtract(this.mob.getPos());
			double horizontal = Math.sqrt(to.x * to.x + to.z * to.z);
			if (horizontal < 4.0) {
				// слишком близко: отлетаем вбок, продолжая стрелять
				to = new Vec3d(-to.z, to.y, to.x);
			}
			if (to.lengthSquared() < 1.0E-4) {
				return;
			}
			Vec3d dir = to.normalize();
			double speed = this.mob.kind().speed * 0.12;
			this.mob.setVelocity(this.mob.getVelocity().multiply(0.9).add(dir.multiply(speed)));
			if (horizontal < 1.8 && this.mob.age % 20 == 0) {
				this.mob.tryAttack(target);
			}
		}
	}

	/** Без цели медленно дрейфует по воздуху. */
	static class FloatWanderGoal extends Goal {
		private final DarkCreatureEntity mob;
		private Vec3d point;
		private int time;

		FloatWanderGoal(DarkCreatureEntity mob) {
			this.mob = mob;
			this.setControls(EnumSet.of(Goal.Control.MOVE));
		}

		@Override
		public boolean canStart() {
			return this.mob.getTarget() == null && this.mob.getRandom().nextInt(30) == 0;
		}

		@Override
		public boolean shouldContinue() {
			return this.mob.getTarget() == null && this.point != null && this.time > 0;
		}

		@Override
		public void start() {
			double x = this.mob.getX() + (this.mob.getRandom().nextDouble() - 0.5) * 14.0;
			double z = this.mob.getZ() + (this.mob.getRandom().nextDouble() - 0.5) * 14.0;
			double y = this.mob.getY() + (this.mob.getRandom().nextDouble() - 0.5) * 3.0;
			this.point = new Vec3d(x, y, z);
			this.time = 100;
		}

		@Override
		public boolean shouldRunEveryTick() {
			return true;
		}

		@Override
		public void tick() {
			this.time--;
			Vec3d to = this.point.subtract(this.mob.getPos());
			if (to.lengthSquared() < 1.0) {
				this.time = 0;
				return;
			}
			Vec3d dir = to.normalize();
			this.mob.setVelocity(this.mob.getVelocity().multiply(0.9).add(dir.multiply(0.012)));
			this.mob.getLookControl().lookAt(this.point.x, this.point.y, this.point.z);
		}
	}
}
