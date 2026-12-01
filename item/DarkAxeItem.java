package ru.danil.darkfountains.item;

import java.util.List;

import net.minecraft.client.item.TooltipContext;
import net.minecraft.item.AxeItem;
import net.minecraft.item.ItemStack;
import net.minecraft.text.Text;
import net.minecraft.world.World;
import org.jetbrains.annotations.Nullable;
import ru.danil.darkfountains.world.DarkTransform;

/** Тёмный облик топора игрока (рубит, как обычный топор, но бьёт сильнее). */
public class DarkAxeItem extends AxeItem {
	public DarkAxeItem(Settings settings) {
		super(ModToolMaterials.DARK_FORM, 5.0f, -3.0f, settings);
	}

	@Override
	public Text getName(ItemStack stack) {
		return Text.translatable("item.darkfountains.dark_axe.of", DarkTransform.originalName(stack));
	}

	@Override
	public void appendTooltip(ItemStack stack, @Nullable World world, List<Text> tooltip, TooltipContext context) {
		Tooltips.addDark(tooltip, "wrapped", 2);
	}
}
