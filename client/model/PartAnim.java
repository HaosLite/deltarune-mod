package ru.danil.darkfountains.client.model;

import net.fabricmc.api.EnvType;
import net.fabricmc.api.Environment;

/**
 * Как двигается часть модели. Роли совпадают с ROLES в tools/gen/modelkit.py.
 */
@Environment(EnvType.CLIENT)
public final class PartAnim {
	public static final int NONE = 0;
	public static final int HEAD = 1;
	public static final int LEG = 2;
	public static final int ARM = 3;
	public static final int ARM_ATTACK = 4;
	public static final int WING = 5;
	public static final int TAIL = 6;
	public static final int BOB = 7;
	public static final int SPIN = 8;
	public static final int SPIN_Z = 9;
	public static final int JAW = 10;
	public static final int SWAY = 11;
	public static final int LEG_SIDE = 12;
	public static final int ANTENNA = 13;
	public static final int DRUM = 14;
	public static final int WOBBLE = 15;
	public static final int CAPE = 16;

	/** Путь к части через «/», например "float/head/tail1". */
	public final String path;
	public final int role;
	/** Сдвиг фазы (радианы) — чтобы ноги и крылья двигались не синхронно. */
	public final float phase;
	/** Сила движения (отрицательная — зеркально). */
	public final float amp;

	public PartAnim(String path, int role, float phase, float amp) {
		this.path = path;
		this.role = role;
		this.phase = phase;
		this.amp = amp;
	}
}
