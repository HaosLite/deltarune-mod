package ru.danil.darkfountains.item;

import java.util.List;

import net.minecraft.client.item.TooltipContext;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.text.Text;
import net.minecraft.world.World;
import org.jetbrains.annotations.Nullable;

/** Простой предмет с подсказкой (и, по желанию, блеском). */
public class TooltipItem extends Item {
	private final String key;
	private final int lines;
	private final boolean glint;

	public TooltipItem(Settings settings, String key, int lines, boolean glint) {
		super(settings);
		this.key = key;
		this.lines = lines;
		this.glint = glint;
	}

	@Override
	public void appendTooltip(ItemStack stack, @Nullable World world, List<Text> tooltip, TooltipContext context) {
		Tooltips.add(tooltip, this.key, this.lines);
	}

	@Override
	public boolean hasGlint(ItemStack stack) {
		return this.glint || super.hasGlint(stack);
	}
}
