package ru.danil.darkfountains.item;

import java.util.List;

import net.minecraft.client.item.TooltipContext;
import net.minecraft.item.ItemStack;
import net.minecraft.item.ItemUsageContext;
import net.minecraft.item.SwordItem;
import net.minecraft.text.Text;
import net.minecraft.util.ActionResult;
import net.minecraft.world.World;
import org.jetbrains.annotations.Nullable;

/** Клинок Сумрачного рыцаря: сильный меч, который тоже открывает и запечатывает фонтаны. */
public class DuskBladeItem extends SwordItem {
	public DuskBladeItem(Settings settings) {
		super(ModToolMaterials.DUSK, 3, -2.2f, settings);
	}

	@Override
	public ActionResult useOnBlock(ItemUsageContext context) {
		ActionResult result = FountainKeys.use(context);
		return result != null ? result : super.useOnBlock(context);
	}

	@Override
	public void appendTooltip(ItemStack stack, @Nullable World world, List<Text> tooltip, TooltipContext context) {
		Tooltips.add(tooltip, "dusk_blade", 2);
	}
}
