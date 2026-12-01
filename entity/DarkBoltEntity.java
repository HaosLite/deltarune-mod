package ru.danil.darkfountains.entity;

import net.minecraft.entity.Entity;
import net.minecraft.entity.EntityType;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.damage.DamageSource;
import net.minecraft.entity.effect.StatusEffectInstance;
import net.minecraft.entity.projectile.thrown.ThrownItemEntity;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.server.world.ServerWorld;
import net.minecraft.util.hit.EntityHitResult;
import net.minecraft.util.hit.HitResult;
import net.minecraft.world.World;
import ru.danil.darkfountains.registry.ModEntities;
import ru.danil.darkfountains.registry.ModItems;
import ru.danil.darkfountains.util.DarkDamage;

/**
 * Тёмный снаряд: летит прямо, не падает, на попадании наносит урон и накладывает эффект своего вида.
 */
public class DarkBoltEntity extends ThrownItemEntity {
	private BoltKind kind = BoltKind.DARK;
	private float damage = 4.0f;

	public DarkBoltEntity(EntityType<? extends DarkBoltEntity> type, World world) {
		super(type, world);
	}

	public DarkBoltEntity(World world, LivingEntity owner, BoltKind kind, float damage) {
		super(ModEntities.DARK_BOLT, owner, world);
		this.kind = kind;
		this.damage = damage;
		this.setItem(new ItemStack(ModItems.bolt(kind)));
	}

	@Override
	protected Item getDefaultItem() {
		return ModItems.DARK_BOLT;
	}

	@Override
	protected float getGravity() {
		return 0.0f;
	}

	@Override
	public void tick() {
		super.tick();
		World world = this.getWorld();
		if (world.isClient) {
			BoltKind visual = ModItems.boltKindOf(this.getItem().getItem());
			world.addParticle(visual.trail(), this.getX(), this.getY() + 0.1, this.getZ(), 0.0, 0.0, 0.0);
		} else if (this.age > 100) {
			this.discard();
		}
	}

	@Override
	protected boolean canHit(Entity entity) {
		if (!super.canHit(entity)) {
			return false;
		}
		Entity owner = this.getOwner();
		boolean darkOwner = owner instanceof DarkCreatureEntity || owner instanceof DarkKnightEntity || owner instanceof TitanEntity;
		boolean darkTarget = entity instanceof DarkCreatureEntity || entity instanceof DarkKnightEntity || entity instanceof TitanEntity;
		return !(darkOwner && darkTarget);
	}

	@Override
	protected void onEntityHit(EntityHitResult hit) {
		super.onEntityHit(hit);
		Entity target = hit.getEntity();
		Entity owner = this.getOwner();
		DamageSource source = owner instanceof LivingEntity living
				? this.getDamageSources().mobProjectile(this, living)
				: this.getDamageSources().magic();
		float amount = DarkDamage.reduce(target, this.damage);
		if (target.damage(source, amount) && target instanceof LivingEntity living) {
			if (this.kind == BoltKind.EMBER) {
				target.setOnFireFor(3);
			} else if (this.kind.effect != null) {
				boolean blockedByMantle = this.kind == BoltKind.DARK && DarkDamage.wearsMantle(living);
				if (!blockedByMantle) {
					living.addStatusEffect(new StatusEffectInstance(this.kind.effect, this.kind.duration, this.kind.amplifier), owner);
				}
			}
		}
	}

	@Override
	protected void onCollision(HitResult hitResult) {
		super.onCollision(hitResult);
		if (this.getWorld() instanceof ServerWorld world) {
			world.spawnParticles(this.kind.trail(), this.getX(), this.getY(), this.getZ(), 10, 0.2, 0.2, 0.2, 0.05);
			this.discard();
		}
	}

	@Override
	public void writeCustomDataToNbt(NbtCompound nbt) {
		super.writeCustomDataToNbt(nbt);
		nbt.putInt("BoltKind", this.kind.ordinal());
		nbt.putFloat("BoltDamage", this.damage);
	}

	@Override
	public void readCustomDataFromNbt(NbtCompound nbt) {
		super.readCustomDataFromNbt(nbt);
		this.kind = BoltKind.byOrdinal(nbt.getInt("BoltKind"));
		if (nbt.contains("BoltDamage")) {
			this.damage = nbt.getFloat("BoltDamage");
		}
	}
}
