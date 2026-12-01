package ru.danil.darkfountains.entity;

import net.minecraft.entity.EntityType;
import net.minecraft.entity.effect.StatusEffect;
import net.minecraft.entity.effect.StatusEffects;
import net.minecraft.sound.SoundEvent;
import net.minecraft.sound.SoundEvents;
import ru.danil.darkfountains.registry.ModEntities;

/**
 * Все существа тёмных миров. У каждого своя модель, текстура, характеристики и поведение.
 *
 * Поведение: WALKER ходит и бьёт вблизи, FLOATER парит и стреляет снарядами. У ходячих может быть и
 * дальняя атака (поле bolt).
 */
public enum DarkMobKind {
	//            id                   поведение   шир.  выс.  здор. урон скор.  броня эффект при ударе           тики  снаряд          опыт яйцо (цвета)
	BOOKLING("bookling", Arch.WALKER, 0.6f, 0.9f, 12, 3, 0.31, 0, null, 0, null, 5, 0x5a1a3a, 0xe0b44a,
			SoundEvents.ITEM_BOOK_PAGE_TURN, SoundEvents.ENTITY_SILVERFISH_HURT, SoundEvents.ENTITY_SILVERFISH_DEATH),
	INK_WISP("ink_wisp", Arch.FLOATER, 0.6f, 0.9f, 14, 2, 0.25, 0, null, 0, BoltKind.INK, 7, 0x1d1934, 0x7ef0ff,
			SoundEvents.ENTITY_SQUID_AMBIENT, SoundEvents.ENTITY_SQUID_HURT, SoundEvents.ENTITY_SQUID_DEATH),
	CINDER_SMITH("cinder_smith", Arch.WALKER, 0.8f, 1.6f, 26, 6, 0.26, 4, null, 0, null, 10, 0x2b2421, 0xff7a1a,
			SoundEvents.ENTITY_HUSK_AMBIENT, SoundEvents.ENTITY_HUSK_HURT, SoundEvents.ENTITY_HUSK_DEATH),
	EMBER_SPRITE("ember_sprite", Arch.FLOATER, 0.6f, 0.9f, 16, 2, 0.25, 0, null, 0, BoltKind.EMBER, 8, 0xffb43a, 0xa8200a,
			SoundEvents.ENTITY_BLAZE_AMBIENT, SoundEvents.ENTITY_BLAZE_HURT, SoundEvents.ENTITY_BLAZE_DEATH),
	THORNLING("thornling", Arch.WALKER, 0.6f, 1.5f, 18, 4, 0.28, 2, StatusEffects.POISON, 80, null, 7, 0x2c4a2a, 0xff6ab0,
			SoundEvents.ENTITY_SPIDER_AMBIENT, SoundEvents.ENTITY_SPIDER_HURT, SoundEvents.ENTITY_SPIDER_DEATH),
	SPORECAP("sporecap", Arch.WALKER, 0.7f, 1.1f, 16, 2, 0.22, 0, null, 0, BoltKind.SPORE, 7, 0x6a1a4a, 0xc8ff7a,
			SoundEvents.ENTITY_SLIME_SQUISH, SoundEvents.ENTITY_SLIME_HURT, SoundEvents.ENTITY_SLIME_DEATH),
	COGWALKER("cogwalker", Arch.WALKER, 0.8f, 1.4f, 28, 5, 0.24, 6, StatusEffects.SLOWNESS, 60, null, 10, 0x9a6a3a, 0x5af0ff,
			SoundEvents.ENTITY_IRON_GOLEM_STEP, SoundEvents.ENTITY_IRON_GOLEM_HURT, SoundEvents.ENTITY_IRON_GOLEM_DEATH),
	SPARKBUG("sparkbug", Arch.WALKER, 0.9f, 0.5f, 12, 3, 0.36, 2, null, 0, null, 6, 0x1a3a44, 0x7af0ff,
			SoundEvents.ENTITY_ENDERMITE_AMBIENT, SoundEvents.ENTITY_ENDERMITE_HURT, SoundEvents.ENTITY_ENDERMITE_DEATH),
	DRUMLING("drumling", Arch.WALKER, 0.7f, 1.0f, 20, 4, 0.27, 2, StatusEffects.NAUSEA, 80, null, 8, 0xa82a3a, 0xe0b44a,
			SoundEvents.ENTITY_ZOMBIE_ATTACK_WOODEN_DOOR, SoundEvents.ENTITY_ARMOR_STAND_HIT, SoundEvents.ENTITY_ARMOR_STAND_BREAK),
	NOTE_WRAITH("note_wraith", Arch.FLOATER, 0.6f, 1.1f, 14, 2, 0.25, 0, null, 0, BoltKind.NOTE, 7, 0xff5ad0, 0x3a1040,
			SoundEvents.BLOCK_AMETHYST_BLOCK_CHIME, SoundEvents.BLOCK_AMETHYST_BLOCK_HIT, SoundEvents.BLOCK_AMETHYST_CLUSTER_BREAK),
	DREAMER("dreamer", Arch.FLOATER, 0.9f, 0.8f, 16, 2, 0.22, 0, null, 0, BoltKind.STAR, 8, 0x9a84c8, 0x6a62c8,
			SoundEvents.ENTITY_PHANTOM_AMBIENT, SoundEvents.ENTITY_PHANTOM_HURT, SoundEvents.ENTITY_PHANTOM_DEATH),
	MIMIC("mimic", Arch.WALKER, 0.9f, 1.1f, 30, 7, 0.25, 4, null, 0, null, 12, 0x5a3a22, 0xff4a4a,
			SoundEvents.BLOCK_CHEST_LOCKED, SoundEvents.BLOCK_CHEST_CLOSE, SoundEvents.BLOCK_WOOD_BREAK),
	CAULDRON_CRAWLER("cauldron_crawler", Arch.WALKER, 0.9f, 1.0f, 24, 3, 0.22, 4, null, 0, BoltKind.BUBBLE, 9, 0x2e2e36, 0x6aff5a,
			SoundEvents.BLOCK_BREWING_STAND_BREW, SoundEvents.ENTITY_WITCH_HURT, SoundEvents.ENTITY_WITCH_DEATH),
	SCULK_CRAWLER("sculk_crawler", Arch.WALKER, 1.1f, 0.6f, 18, 4, 0.33, 2, StatusEffects.WITHER, 60, null, 8, 0x0e2a30, 0x3af0ff,
			SoundEvents.BLOCK_SCULK_SENSOR_CLICKING, SoundEvents.ENTITY_SPIDER_HURT, SoundEvents.ENTITY_SPIDER_DEATH),
	ECHO_SHADE("echo_shade", Arch.FLOATER, 0.6f, 1.3f, 16, 3, 0.25, 0, null, 0, BoltKind.DARK, 9, 0x1a2a32, 0x5ae8ff,
			SoundEvents.ENTITY_VEX_AMBIENT, SoundEvents.ENTITY_VEX_HURT, SoundEvents.ENTITY_VEX_DEATH),
	HOLLOW_VILLAGER("hollow_villager", Arch.WALKER, 0.6f, 1.9f, 20, 4, 0.27, 0, StatusEffects.WEAKNESS, 80, null, 6, 0x3a2a3a, 0x8a8090,
			SoundEvents.ENTITY_ZOMBIE_VILLAGER_AMBIENT, SoundEvents.ENTITY_ZOMBIE_VILLAGER_HURT, SoundEvents.ENTITY_ZOMBIE_VILLAGER_DEATH),
	SHADOW_HOUND("shadow_hound", Arch.WALKER, 0.8f, 0.9f, 16, 4, 0.36, 0, StatusEffects.SLOWNESS, 40, null, 6, 0x1a1424, 0xff3a3a,
			SoundEvents.ENTITY_WOLF_GROWL, SoundEvents.ENTITY_WOLF_HURT, SoundEvents.ENTITY_WOLF_DEATH),
	TITANLING("titanling", Arch.WALKER, 0.9f, 0.7f, 14, 4, 0.34, 2, null, 0, null, 5, 0x1e1a26, 0xb06aff,
			SoundEvents.ENTITY_ENDERMITE_AMBIENT, SoundEvents.ENTITY_ENDERMITE_HURT, SoundEvents.ENTITY_ENDERMITE_DEATH);

	public enum Arch {
		WALKER, FLOATER
	}

	public final String id;
	public final Arch arch;
	public final float width;
	public final float height;
	public final double health;
	public final double damage;
	public final double speed;
	public final double armor;
	public final StatusEffect hitEffect;
	public final int hitEffectTicks;
	public final BoltKind bolt;
	public final int xp;
	public final int eggPrimary;
	public final int eggSecondary;
	public final SoundEvent ambientSound;
	public final SoundEvent hurtSound;
	public final SoundEvent deathSound;

	DarkMobKind(String id, Arch arch, float width, float height, double health, double damage, double speed, double armor,
				StatusEffect hitEffect, int hitEffectTicks, BoltKind bolt, int xp, int eggPrimary, int eggSecondary,
				SoundEvent ambientSound, SoundEvent hurtSound, SoundEvent deathSound) {
		this.id = id;
		this.arch = arch;
		this.width = width;
		this.height = height;
		this.health = health;
		this.damage = damage;
		this.speed = speed;
		this.armor = armor;
		this.hitEffect = hitEffect;
		this.hitEffectTicks = hitEffectTicks;
		this.bolt = bolt;
		this.xp = xp;
		this.eggPrimary = eggPrimary;
		this.eggSecondary = eggSecondary;
		this.ambientSound = ambientSound;
		this.hurtSound = hurtSound;
		this.deathSound = deathSound;
	}

	public boolean floats() {
		return arch == Arch.FLOATER;
	}

	public EntityType<DarkCreatureEntity> type() {
		return ModEntities.creature(this);
	}

	public static DarkMobKind of(EntityType<?> type) {
		return ModEntities.kindOf(type);
	}
}
