package ru.danil.darkfountains.world;

import java.util.Collection;
import java.util.Map;
import java.util.UUID;

import com.google.common.collect.ImmutableMap;
import net.minecraft.entity.EquipmentSlot;
import net.minecraft.entity.LivingEntity;
import net.minecraft.entity.attribute.EntityAttribute;
import net.minecraft.entity.attribute.EntityAttributeInstance;
import net.minecraft.entity.attribute.EntityAttributeModifier;
import net.minecraft.entity.attribute.EntityAttributes;
import net.minecraft.entity.effect.StatusEffects;
import net.minecraft.entity.player.PlayerInventory;
import net.minecraft.item.ArmorItem;
import net.minecraft.item.AxeItem;
import net.minecraft.item.Item;
import net.minecraft.item.ItemStack;
import net.minecraft.item.Items;
import net.minecraft.item.SwordItem;
import net.minecraft.nbt.NbtCompound;
import net.minecraft.nbt.NbtElement;
import net.minecraft.particle.ParticleTypes;
import net.minecraft.registry.Registries;
import net.minecraft.server.network.ServerPlayerEntity;
import net.minecraft.sound.SoundCategory;
import net.minecraft.sound.SoundEvents;
import net.minecraft.text.Text;
import net.minecraft.util.math.MathHelper;
import ru.danil.darkfountains.DarkFountainsMod;
import ru.danil.darkfountains.ModConfig;
import ru.danil.darkfountains.item.DarkArmorItem;
import ru.danil.darkfountains.item.DarkAxeItem;
import ru.danil.darkfountains.item.DarkSwordItem;
import ru.danil.darkfountains.registry.ModItems;
import ru.danil.darkfountains.state.FountainState;
import ru.danil.darkfountains.util.DarkDamage;

/**
 * Превращения при переходе между мирами (как в тёмных мирах из игр):
 *  - тело: в тёмном мире больше здоровья, урона и скорости; реальное здоровье сохраняется и возвращается;
 *  - оружие и броня получают тёмный облик (исходный предмет хранится внутри и возвращается без потерь);
 *  - парные предметы: карандаш ↔ теневой клинок, конфета ↔ тёмная конфета, палка ↔ посох, бумага ↔ свиток.
 * Нож, клинок рыцаря, мантия и прочие вещи из мода не меняются.
 */
public final class DarkTransform {
	private DarkTransform() {
	}

	private static final String ROOT = DarkFountainsMod.MOD_ID;
	private static final String ORIGINAL = "Original";
	private static final String DARK_DAMAGE = "DarkDamage";

	private static final UUID HEALTH_ID = UUID.fromString("6c1f2d4a-6b1e-4a7e-9c55-1f7d3a8e2b01");
	private static final UUID DAMAGE_ID = UUID.fromString("6c1f2d4a-6b1e-4a7e-9c55-1f7d3a8e2b02");
	private static final UUID SPEED_ID = UUID.fromString("6c1f2d4a-6b1e-4a7e-9c55-1f7d3a8e2b03");

	private static Map<Item, Item> realToDark;
	private static Map<Item, Item> darkToReal;

	private static void initPairs() {
		if (realToDark != null) {
			return;
		}
		realToDark = ImmutableMap.of(
				ModItems.PENCIL, ModItems.SHADOW_BLADE,
				ModItems.CANDY, ModItems.DARK_CANDY,
				Items.STICK, ModItems.DARK_STAFF,
				Items.PAPER, ModItems.LIGHT_SCROLL);
		ImmutableMap.Builder<Item, Item> inverse = ImmutableMap.builder();
		realToDark.forEach((real, dark) -> inverse.put(dark, real));
		darkToReal = inverse.build();
	}

	public static Item darkFormOf(Item real) {
		initPairs();
		return realToDark.get(real);
	}

	private static boolean isModItem(Item item) {
		return Registries.ITEM.getId(item).getNamespace().equals(DarkFountainsMod.MOD_ID);
	}

	// ------------------------------------------------------------------ предметы

	/** Тёмный облик предмета (или тот же стек, если предмет не меняется). */
	public static ItemStack toDark(ItemStack stack) {
		if (stack.isEmpty()) {
			return stack;
		}
		initPairs();
		Item item = stack.getItem();
		Item paired = realToDark.get(item);
		if (paired != null) {
			ItemStack out = new ItemStack(paired, stack.getCount());
			NbtCompound root = stack.getSubNbt(ROOT);
			if (out.isDamageable() && root != null && root.contains(DARK_DAMAGE)) {
				out.setDamage(MathHelper.clamp(root.getInt(DARK_DAMAGE), 0, out.getMaxDamage() - 1));
			}
			if (stack.hasCustomName()) {
				out.setCustomName(stack.getName());
			}
			return out;
		}
		if (isModItem(item)) {
			return stack;
		}
		if (item instanceof SwordItem) {
			return wrapWeapon(stack, ModItems.DARK_SWORD);
		}
		if (item instanceof AxeItem) {
			return wrapWeapon(stack, ModItems.DARK_AXE);
		}
		if (item instanceof ArmorItem armor) {
			return wrapArmor(stack, armor);
		}
		return stack;
	}

	/** Обычный облик предмета (или тот же стек). */
	public static ItemStack toReal(ItemStack stack) {
		if (stack.isEmpty()) {
			return stack;
		}
		initPairs();
		Item item = stack.getItem();
		if (item instanceof DarkSwordItem || item instanceof DarkAxeItem || item instanceof DarkArmorItem) {
			ItemStack original = getOriginal(stack);
			if (original.isEmpty()) {
				return fallback(stack);
			}
			original.setCount(stack.getCount());
			if (original.isDamageable() && stack.isDamageable()) {
				original.setDamage(scaleDamage(stack.getDamage(), stack.getMaxDamage(), original.getMaxDamage()));
			}
			return original;
		}
		Item paired = darkToReal.get(item);
		if (paired != null) {
			ItemStack out = new ItemStack(paired, stack.getCount());
			if (stack.isDamageable() && stack.getDamage() > 0) {
				out.getOrCreateSubNbt(ROOT).putInt(DARK_DAMAGE, stack.getDamage());
			}
			if (stack.hasCustomName()) {
				out.setCustomName(stack.getName());
			}
			return out;
		}
		return stack;
	}

	private static ItemStack fallback(ItemStack stack) {
		if (stack.getItem() instanceof DarkArmorItem armor) {
			Item leather = switch (armor.getType()) {
				case HELMET -> Items.LEATHER_HELMET;
				case CHESTPLATE -> Items.LEATHER_CHESTPLATE;
				case LEGGINGS -> Items.LEATHER_LEGGINGS;
				case BOOTS -> Items.LEATHER_BOOTS;
			};
			return new ItemStack(leather, stack.getCount());
		}
		return new ItemStack(Items.STICK, stack.getCount());
	}

	public static ItemStack getOriginal(ItemStack wrapped) {
		NbtCompound root = wrapped.getSubNbt(ROOT);
		if (root == null || !root.contains(ORIGINAL, NbtElement.COMPOUND_TYPE)) {
			return ItemStack.EMPTY;
		}
		return ItemStack.fromNbt(root.getCompound(ORIGINAL));
	}

	/** Имя исходного предмета для подписи «Тёмный меч (Алмазный меч)». */
	public static Text originalName(ItemStack wrapped) {
		ItemStack original = getOriginal(wrapped);
		return original.isEmpty() ? Text.literal("?") : original.getName();
	}

	private static int scaleDamage(int damage, int fromMax, int toMax) {
		if (toMax <= 0) {
			return 0;
		}
		int scaled = (int) Math.round((double) damage / Math.max(1, fromMax) * toMax);
		return MathHelper.clamp(scaled, 0, toMax - 1);
	}

	private static double sum(ItemStack stack, EquipmentSlot slot, EntityAttribute attribute) {
		Collection<EntityAttributeModifier> mods = stack.getAttributeModifiers(slot).get(attribute);
		double total = 0.0;
		for (EntityAttributeModifier m : mods) {
			if (m.getOperation() == EntityAttributeModifier.Operation.ADDITION) {
				total += m.getValue();
			}
		}
		return total;
	}

	private static ItemStack wrapCommon(ItemStack stack, Item wrapper) {
		ItemStack out = new ItemStack(wrapper, stack.getCount());
		out.getOrCreateSubNbt(ROOT).put(ORIGINAL, stack.writeNbt(new NbtCompound()));
		if (stack.hasEnchantments()) {
			out.getOrCreateNbt().put("Enchantments", stack.getEnchantments().copy());
		}
		NbtCompound nbt = stack.getNbt();
		if (nbt != null && nbt.getBoolean("Unbreakable")) {
			out.getOrCreateNbt().putBoolean("Unbreakable", true);
		}
		if (stack.isDamageable()) {
			out.setDamage(scaleDamage(stack.getDamage(), stack.getMaxDamage(), out.getMaxDamage()));
		}
		return out;
	}

	private static ItemStack wrapWeapon(ItemStack stack, Item wrapper) {
		ItemStack out = wrapCommon(stack, wrapper);
		double damage = sum(stack, EquipmentSlot.MAINHAND, EntityAttributes.GENERIC_ATTACK_DAMAGE);
		double speed = sum(stack, EquipmentSlot.MAINHAND, EntityAttributes.GENERIC_ATTACK_SPEED);
		out.addAttributeModifier(EntityAttributes.GENERIC_ATTACK_DAMAGE, new EntityAttributeModifier(DarkSwordItem.damageModifierId(),
				"Dark form damage", damage * ModConfig.DARK_WEAPON_MULTIPLIER + 1.0, EntityAttributeModifier.Operation.ADDITION), EquipmentSlot.MAINHAND);
		out.addAttributeModifier(EntityAttributes.GENERIC_ATTACK_SPEED, new EntityAttributeModifier(DarkSwordItem.speedModifierId(),
				"Dark form speed", speed, EntityAttributeModifier.Operation.ADDITION), EquipmentSlot.MAINHAND);
		return out;
	}

	private static ItemStack wrapArmor(ItemStack stack, ArmorItem armor) {
		Item wrapper = switch (armor.getType()) {
			case HELMET -> ModItems.DARK_HELMET;
			case CHESTPLATE -> ModItems.DARK_CHESTPLATE;
			case LEGGINGS -> ModItems.DARK_LEGGINGS;
			case BOOTS -> ModItems.DARK_BOOTS;
		};
		EquipmentSlot slot = armor.getSlotType();
		ItemStack out = wrapCommon(stack, wrapper);
		UUID id = DarkArmorItem.modifierId(armor.getType());
		double protection = sum(stack, slot, EntityAttributes.GENERIC_ARMOR);
		double toughness = sum(stack, slot, EntityAttributes.GENERIC_ARMOR_TOUGHNESS);
		double knockback = sum(stack, slot, EntityAttributes.GENERIC_KNOCKBACK_RESISTANCE);
		out.addAttributeModifier(EntityAttributes.GENERIC_ARMOR, new EntityAttributeModifier(id, "Dark form armor",
				Math.round(protection * ModConfig.DARK_ARMOR_MULTIPLIER) + 1.0, EntityAttributeModifier.Operation.ADDITION), slot);
		out.addAttributeModifier(EntityAttributes.GENERIC_ARMOR_TOUGHNESS, new EntityAttributeModifier(id, "Dark form toughness",
				toughness + 1.0, EntityAttributeModifier.Operation.ADDITION), slot);
		if (knockback > 0.0) {
			out.addAttributeModifier(EntityAttributes.GENERIC_KNOCKBACK_RESISTANCE, new EntityAttributeModifier(id, "Dark form knockback",
					knockback, EntityAttributeModifier.Operation.ADDITION), slot);
		}
		return out;
	}

	private static boolean transformInventory(ServerPlayerEntity player, boolean dark) {
		PlayerInventory inventory = player.getInventory();
		boolean changed = false;
		for (int i = 0; i < inventory.size(); i++) {
			ItemStack stack = inventory.getStack(i);
			if (stack.isEmpty()) {
				continue;
			}
			ItemStack converted = dark ? toDark(stack) : toReal(stack);
			if (converted != stack) {
				inventory.setStack(i, converted);
				changed = true;
			}
		}
		ItemStack cursor = player.currentScreenHandler.getCursorStack();
		if (!cursor.isEmpty()) {
			ItemStack converted = dark ? toDark(cursor) : toReal(cursor);
			if (converted != cursor) {
				player.currentScreenHandler.setCursorStack(converted);
				changed = true;
			}
		}
		return changed;
	}

	// ------------------------------------------------------------------ тело

	private static void setModifier(LivingEntity entity, EntityAttribute attribute, UUID id, String name, double value,
									EntityAttributeModifier.Operation operation, boolean present) {
		EntityAttributeInstance instance = entity.getAttributeInstance(attribute);
		if (instance == null) {
			return;
		}
		EntityAttributeModifier current = instance.getModifier(id);
		if (present && current == null) {
			instance.addPersistentModifier(new EntityAttributeModifier(id, name, value, operation));
		} else if (!present && current != null) {
			instance.removeModifier(id);
		}
	}

	private static void applyStats(ServerPlayerEntity player, boolean dark) {
		setModifier(player, EntityAttributes.GENERIC_MAX_HEALTH, HEALTH_ID, "Dark world body", ModConfig.DARK_BONUS_HEALTH,
				EntityAttributeModifier.Operation.ADDITION, dark);
		setModifier(player, EntityAttributes.GENERIC_ATTACK_DAMAGE, DAMAGE_ID, "Dark world strength", ModConfig.DARK_BONUS_DAMAGE,
				EntityAttributeModifier.Operation.ADDITION, dark);
		setModifier(player, EntityAttributes.GENERIC_MOVEMENT_SPEED, SPEED_ID, "Dark world speed", ModConfig.DARK_BONUS_SPEED,
				EntityAttributeModifier.Operation.MULTIPLY_BASE, dark);
		if (player.getHealth() > player.getMaxHealth()) {
			player.setHealth(player.getMaxHealth());
		}
	}

	/** Вызывается регулярно для каждого игрока: приводит тело и вещи в соответствие с миром, где он находится. */
	public static void reconcile(ServerPlayerEntity player) {
		if (player.isRemoved() || player.isDead()) {
			return;
		}
		boolean inDark = DarkWorld.isDarkWorld(player.getWorld());
		FountainState state = FountainState.get(player.getServer());
		boolean wasDark = state.isOnDarkSide(player.getUuid());
		if (inDark != wasDark) {
			state.setDarkSide(player.getUuid(), inDark);
			if (inDark) {
				state.setRealHealth(player.getUuid(), player.getHealth());
				applyStats(player, true);
				player.setHealth(player.getMaxHealth());
				player.sendMessage(Text.translatable("message.darkfountains.transform_dark"), true);
				player.getWorld().playSound(null, player.getBlockPos(), SoundEvents.BLOCK_RESPAWN_ANCHOR_CHARGE, SoundCategory.PLAYERS, 0.8f, 0.6f);
			} else {
				applyStats(player, false);
				Float real = state.takeRealHealth(player.getUuid());
				float health = real != null ? real : player.getHealth();
				player.setHealth(MathHelper.clamp(health, 1.0f, player.getMaxHealth()));
				player.sendMessage(Text.translatable("message.darkfountains.transform_real"), true);
				player.getWorld().playSound(null, player.getBlockPos(), SoundEvents.BLOCK_BEACON_DEACTIVATE, SoundCategory.PLAYERS, 0.8f, 1.2f);
			}
			player.getServerWorld().spawnParticles(inDark ? ParticleTypes.SQUID_INK : ParticleTypes.END_ROD,
					player.getX(), player.getBodyY(0.5), player.getZ(), 40, 0.4, 0.8, 0.4, 0.05);
		}
		applyStats(player, inDark);
		transformInventory(player, inDark);
		if (DarkDamage.wearsMantle(player) && player.hasStatusEffect(StatusEffects.DARKNESS)) {
			player.removeStatusEffect(StatusEffects.DARKNESS);
		}
	}

	/** После возрождения: реальное здоровье не восстанавливаем (игрок погиб), просто приводим всё к текущему миру. */
	public static void onRespawn(ServerPlayerEntity player) {
		FountainState state = FountainState.get(player.getServer());
		boolean inDark = DarkWorld.isDarkWorld(player.getWorld());
		state.takeRealHealth(player.getUuid());
		state.setDarkSide(player.getUuid(), inDark);
		applyStats(player, inDark);
		transformInventory(player, inDark);
	}
}
