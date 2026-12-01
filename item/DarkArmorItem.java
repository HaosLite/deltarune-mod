package ru.danil.darkfountains.item;

import java.util.List;
import java.util.UUID;

import net.minecraft.client.item.TooltipContext;
import net.minecraft.item.ArmorItem;
import net.minecraft.item.ItemStack;
import net.minecraft.text.Text;
import net.minecraft.world.World;
import org.jetbrains.annotations.Nullable;
import ru.danil.darkfountains.world.DarkTransform;

/** Тёмный облик брони игрока. Защита записана в самом предмете (исходная × множитель). */
public class DarkArmorItem extends ArmorItem {
	private static final UUID HELMET_ID = UUID.fromString("2AD3F246-FEE1-4E67-B886-69FD380BB150");
	private static final UUID CHESTPLATE_ID = UUID.fromString("9F3D476D-C118-4544-8365-64846904B48E");
	private static final UUID LEGGINGS_ID = UUID.fromString("D8499B04-0E66-4726-AB29-64469D734E0D");
	private static final UUID BOOTS_ID = UUID.fromString("845DB27C-C624-495F-8C9F-6020A9A58B6B");

	public DarkArmorItem(ArmorItem.Type type, Settings settings) {
		super(ModArmorMaterials.DARK_PLATE, type, settings);
	}

	public static UUID modifierId(ArmorItem.Type type) {
		return switch (type) {
			case HELMET -> HELMET_ID;
			case CHESTPLATE -> CHESTPLATE_ID;
			case LEGGINGS -> LEGGINGS_ID;
			case BOOTS -> BOOTS_ID;
		};
	}

	@Override
	public Text getName(ItemStack stack) {
		String key = switch (this.getType()) {
			case HELMET -> "item.darkfountains.dark_helmet.of";
			case CHESTPLATE -> "item.darkfountains.dark_chestplate.of";
			case LEGGINGS -> "item.darkfountains.dark_leggings.of";
			case BOOTS -> "item.darkfountains.dark_boots.of";
		};
		return Text.translatable(key, DarkTransform.originalName(stack));
	}

	@Override
	public void appendTooltip(ItemStack stack, @Nullable World world, List<Text> tooltip, TooltipContext context) {
		Tooltips.addDark(tooltip, "wrapped", 2);
	}
}
