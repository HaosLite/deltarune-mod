package ru.danil.darkfountains.entity;

import net.minecraft.entity.effect.StatusEffect;
import net.minecraft.entity.effect.StatusEffects;
import net.minecraft.particle.ParticleEffect;
import net.minecraft.particle.ParticleTypes;

/**
 * Виды тёмных снарядов: внешний вид (иконка предмета), след и эффект при попадании.
 */
public enum BoltKind {
	DARK("dark_bolt", StatusEffects.DARKNESS, 80, 0),
	INK("ink_bolt", StatusEffects.BLINDNESS, 50, 0),
	EMBER("ember_bolt", null, 0, 0),
	NOTE("note_bolt", StatusEffects.NAUSEA, 100, 0),
	STAR("star_bolt", StatusEffects.SLOWNESS, 50, 1),
	SPORE("spore_bolt", StatusEffects.POISON, 70, 0),
	BUBBLE("bubble_bolt", StatusEffects.LEVITATION, 20, 0);

	public final String itemId;
	public final StatusEffect effect;
	public final int duration;
	public final int amplifier;

	BoltKind(String itemId, StatusEffect effect, int duration, int amplifier) {
		this.itemId = itemId;
		this.effect = effect;
		this.duration = duration;
		this.amplifier = amplifier;
	}

	public ParticleEffect trail() {
		return switch (this) {
			case DARK -> ParticleTypes.PORTAL;
			case INK -> ParticleTypes.SQUID_INK;
			case EMBER -> ParticleTypes.FLAME;
			case NOTE -> ParticleTypes.NOTE;
			case STAR -> ParticleTypes.END_ROD;
			case SPORE -> ParticleTypes.SPORE_BLOSSOM_AIR;
			case BUBBLE -> ParticleTypes.BUBBLE_POP;
		};
	}

	public static BoltKind byOrdinal(int i) {
		BoltKind[] values = values();
		return i >= 0 && i < values.length ? values[i] : DARK;
	}
}
