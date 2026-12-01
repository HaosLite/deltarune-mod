package ru.danil.darkfountains.item;

import java.util.List;

import net.minecraft.client.item.TooltipContext;
import net.minecraft.item.ItemStack;
import net.minecraft.item.SwordItem;
import net.minecraft.text.Text;
import net.minecraft.world.World;
import org.jetbrains.annotations.Nullable;

/** Теневой клинок — оружие тёмного мира. В реальности превращается в карандаш. */
public class ShadowBladeItem extends SwordItem {
	public ShadowBladeItem(Settings settings) {
		super(ModToolMaterials.SHADOW, 3, -2.0f, settings);
	}

	@Override
	public void appendTooltip(ItemStack stack, @Nullable World world, List<Text> tooltip, TooltipContext context) {
		Tooltips.addDark(tooltip, "shadow_blade", 2);
	}
}
