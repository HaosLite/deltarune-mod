package ru.danil.darkfountains.item;

import java.util.Comparator;
import java.util.List;

import net.minecraft.client.item.TooltipContext;
import net.minecraft.entity.player.PlayerEntity;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.text.Text;
import net.minecraft.util.Hand;
import net.minecraft.util.TypedActionResult;
import net.minecraft.world.World;
import org.jetbrains.annotations.Nullable;
import ru.danil.darkfountains.ModConfig;
import ru.danil.darkfountains.entity.TitanEntity;

/** Искра света. Пять искр + ПКМ рядом с титаном срывают с него покров тьмы. */
public class LightSparkItem extends Item {
	public LightSparkItem(Settings settings) {
		super(settings);
	}

	@Override
	public TypedActionResult<ItemStack> use(World world, PlayerEntity user, Hand hand) {
		ItemStack stack = user.getStackInHand(hand);
		if (world.isClient) {
			return TypedActionResult.success(stack);
		}
		boolean creative = user.getAbilities().creativeMode;
		if (stack.getCount() < ModConfig.BANISH_COST && !creative) {
			user.sendMessage(Text.translatable("message.darkfountains.need_sparks"), true);
			return TypedActionResult.fail(stack);
		}
		List<TitanEntity> titans = world.getEntitiesByClass(TitanEntity.class, user.getBoundingBox().expand(16.0), TitanEntity::isAlive);
		if (titans.isEmpty()) {
			user.sendMessage(Text.translatable("message.darkfountains.no_titan"), true);
			return TypedActionResult.fail(stack);
		}
		TitanEntity nearest = titans.stream().min(Comparator.comparingDouble(t -> t.squaredDistanceTo(user))).orElse(titans.get(0));
		nearest.banish(user);
		if (!creative) {
			stack.decrement(ModConfig.BANISH_COST);
		}
		user.getItemCooldownManager().set(this, 20);
		return TypedActionResult.success(stack);
	}

	@Override
	public boolean hasGlint(ItemStack stack) {
		return true;
	}

	@Override
	public void appendTooltip(ItemStack stack, @Nullable World world, List<Text> tooltip, TooltipContext context) {
		Tooltips.add(tooltip, "light_spark", 3);
	}
}
