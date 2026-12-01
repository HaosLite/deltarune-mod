package ru.danil.darkfountains.item;

import java.util.List;

import net.minecraft.client.item.TooltipContext;
import net.minecraft.item.ItemStack;
import net.minecraft.item.ItemUsageContext;
import net.minecraft.item.SwordItem;
import net.minecraft.item.ToolMaterials;
import net.minecraft.text.Text;
import net.minecraft.util.ActionResult;
import net.minecraft.world.World;
import org.jetbrains.annotations.Nullable;

/** Нож: короткий клинок, открывает и запечатывает тёмные фонтаны. Не меняет облик в тёмном мире. */
public class KnifeItem extends SwordItem {
	public KnifeItem(Settings settings) {
		super(ToolMaterials.IRON, 1, -1.4f, settings);
	}

	@Override
	public ActionResult useOnBlock(ItemUsageContext context) {
		ActionResult result = FountainKeys.use(context);
		return result != null ? result : super.useOnBlock(context);
	}

	@Override
	public void appendTooltip(ItemStack stack, @Nullable World world, List<Text> tooltip, TooltipContext context) {
		Tooltips.add(tooltip, "knife", 2);
	}
}
