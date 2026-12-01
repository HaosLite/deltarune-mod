package ru.danil.darkfountains.item;

import java.util.List;

import net.minecraft.client.item.TooltipContext;
import net.minecraft.item.ArmorItem;
import net.minecraft.item.ItemStack;
import net.minecraft.text.Text;
import net.minecraft.world.World;
import org.jetbrains.annotations.Nullable;

/**
 * Тёмная мантия (надевается вместо нагрудника). Урон от тёмных существ вдвое меньше, защищает от «Тьмы».
 * Выглядит как капюшон с накидкой и развевающимся плащом (см. MantleArmorRenderer на клиенте).
 */
public class DarkMantleItem extends ArmorItem {
	public DarkMantleItem(Settings settings) {
		super(ModArmorMaterials.DARK_MANTLE, ArmorItem.Type.CHESTPLATE, settings);
	}

	@Override
	public void appendTooltip(ItemStack stack, @Nullable World world, List<Text> tooltip, TooltipContext context) {
		Tooltips.add(tooltip, "dark_mantle", 2);
	}
}
