package ru.danil.darkfountains.item;

import java.util.List;
import java.util.UUID;

import net.minecraft.client.item.TooltipContext;
import net.minecraft.item.ItemStack;
import net.minecraft.item.SwordItem;
import net.minecraft.text.Text;
import net.minecraft.world.World;
import org.jetbrains.annotations.Nullable;
import ru.danil.darkfountains.world.DarkTransform;

/**
 * Тёмный облик меча игрока. Исходный меч хранится внутри и возвращается при выходе из тёмного мира.
 * Сила удара записана в самом предмете (берётся у исходного меча и умножается).
 */
public class DarkSwordItem extends SwordItem {
	public DarkSwordItem(Settings settings) {
		super(ModToolMaterials.DARK_FORM, 3, -2.4f, settings);
	}

	public static UUID damageModifierId() {
		return ATTACK_DAMAGE_MODIFIER_ID;
	}

	public static UUID speedModifierId() {
		return ATTACK_SPEED_MODIFIER_ID;
	}

	@Override
	public Text getName(ItemStack stack) {
		return Text.translatable("item.darkfountains.dark_sword.of", DarkTransform.originalName(stack));
	}

	@Override
	public void appendTooltip(ItemStack stack, @Nullable World world, List<Text> tooltip, TooltipContext context) {
		Tooltips.addDark(tooltip, "wrapped", 2);
	}
}
