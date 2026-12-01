package ru.danil.darkfountains.item;

import java.util.List;

import net.minecraft.text.Text;
import net.minecraft.util.Formatting;

public final class Tooltips {
	private Tooltips() {
	}

	public static void add(List<Text> tooltip, String key, int lines) {
		for (int i = 0; i < lines; i++) {
			tooltip.add(Text.translatable("tooltip.darkfountains." + key + "." + i).formatted(Formatting.GRAY));
		}
	}

	public static void addDark(List<Text> tooltip, String key, int lines) {
		for (int i = 0; i < lines; i++) {
			tooltip.add(Text.translatable("tooltip.darkfountains." + key + "." + i).formatted(Formatting.DARK_PURPLE));
		}
	}
}
