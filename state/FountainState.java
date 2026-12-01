package ru.danil.darkfountains.state;

import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.UUID;

import net.minecraft.nbt.NbtCompound;
import net.minecraft.nbt.NbtElement;
import net.minecraft.nbt.NbtList;
import net.minecraft.nbt.NbtString;
import net.minecraft.registry.RegistryKey;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.server.MinecraftServer;
import net.minecraft.util.Identifier;
import net.minecraft.util.math.BlockPos;
import net.minecraft.world.PersistentState;
import net.minecraft.world.World;
import org.jetbrains.annotations.Nullable;
import ru.danil.darkfountains.world.DarkTheme;
import ru.danil.darkfountains.world.PlaceType;

/**
 * Всё, что мод помнит о мире: какие фонтаны открыты, куда ведёт каждый фонтан, куда возвращать игроков,
 * в каком теле сейчас игрок (реальном или тёмном) и сколько у него было сердец в реальности.
 * Хранится в data/darkfountains.dat основного мира.
 */
public class FountainState extends PersistentState {
	public static final String ID = "darkfountains";

	/** Фонтан: измерение + координаты. */
	public record FountainKey(String dimension, long pos) {
		public static FountainKey of(World world, BlockPos pos) {
			return new FountainKey(world.getRegistryKey().getValue().toString(), pos.asLong());
		}

		public BlockPos blockPos() {
			return BlockPos.fromLong(this.pos);
		}

		@Nullable
		public RegistryKey<World> worldKey() {
			Identifier id = Identifier.tryParse(this.dimension);
			return id == null ? null : RegistryKey.of(RegistryKeys.WORLD, id);
		}
	}

	/** Куда ведёт фонтан: тема тёмного мира, тип места и номер участка внутри измерения темы. */
	public record FountainInfo(DarkTheme theme, PlaceType place, int region) {
	}

	/** Откуда игрок ушёл во тьму. */
	public record ReturnPoint(String dimension, double x, double y, double z, float yaw, float pitch) {
		@Nullable
		public RegistryKey<World> worldKey() {
			Identifier id = Identifier.tryParse(this.dimension);
			return id == null ? null : RegistryKey.of(RegistryKeys.WORLD, id);
		}
	}

	private final Set<FountainKey> open = new LinkedHashSet<>();
	private final Map<FountainKey, FountainInfo> infos = new LinkedHashMap<>();
	private final Map<String, Integer> nextRegion = new HashMap<>();
	private final Set<String> builtRegions = new HashSet<>();
	private final Map<UUID, ReturnPoint> returns = new HashMap<>();
	private final Set<UUID> darkSide = new HashSet<>();
	private final Map<UUID, Float> realHealth = new HashMap<>();
	private int stage;

	public static FountainState get(MinecraftServer server) {
		return server.getOverworld().getPersistentStateManager().getOrCreate(FountainState::fromNbt, FountainState::new, ID);
	}

	// ------------------------------------------------------------------ открытые фонтаны

	public boolean addOpen(World world, BlockPos pos) {
		boolean added = this.open.add(FountainKey.of(world, pos));
		if (added) {
			this.markDirty();
		}
		return added;
	}

	public boolean removeOpen(World world, BlockPos pos) {
		return this.removeOpen(FountainKey.of(world, pos));
	}

	public boolean removeOpen(FountainKey key) {
		boolean removed = this.open.remove(key);
		if (removed) {
			this.markDirty();
		}
		return removed;
	}

	public boolean isOpen(World world, BlockPos pos) {
		return this.open.contains(FountainKey.of(world, pos));
	}

	/** Сколько фонтанов открыто во всех реальных мирах (от этого зависит пророчество). */
	public int count() {
		return this.open.size();
	}

	public List<FountainKey> openFountains() {
		return new ArrayList<>(this.open);
	}

	public List<BlockPos> openIn(World world) {
		String dim = world.getRegistryKey().getValue().toString();
		List<BlockPos> list = new ArrayList<>();
		for (FountainKey key : this.open) {
			if (key.dimension().equals(dim)) {
				list.add(key.blockPos());
			}
		}
		return list;
	}

	// ------------------------------------------------------------------ куда ведут фонтаны

	@Nullable
	public FountainInfo getInfo(World world, BlockPos pos) {
		return this.infos.get(FountainKey.of(world, pos));
	}

	public void setInfo(World world, BlockPos pos, FountainInfo info) {
		this.infos.put(FountainKey.of(world, pos), info);
		this.markDirty();
	}

	public void removeInfo(World world, BlockPos pos) {
		if (this.infos.remove(FountainKey.of(world, pos)) != null) {
			this.markDirty();
		}
	}

	/** Новый участок в измерении темы. Участок 0 оставлен для команды /darkfountains visit. */
	public int allocateRegion(DarkTheme theme) {
		int region = this.nextRegion.getOrDefault(theme.id, 1);
		this.nextRegion.put(theme.id, region + 1);
		this.markDirty();
		return region;
	}

	public boolean isBuilt(DarkTheme theme, int region) {
		return this.builtRegions.contains(theme.id + ":" + region);
	}

	public void markBuilt(DarkTheme theme, int region) {
		this.builtRegions.add(theme.id + ":" + region);
		this.markDirty();
	}

	// ------------------------------------------------------------------ игроки

	public void setReturn(UUID player, ReturnPoint point) {
		this.returns.put(player, point);
		this.markDirty();
	}

	@Nullable
	public ReturnPoint getReturn(UUID player) {
		return this.returns.get(player);
	}

	@Nullable
	public ReturnPoint takeReturn(UUID player) {
		ReturnPoint point = this.returns.remove(player);
		if (point != null) {
			this.markDirty();
		}
		return point;
	}

	public boolean isOnDarkSide(UUID player) {
		return this.darkSide.contains(player);
	}

	public void setDarkSide(UUID player, boolean dark) {
		boolean changed = dark ? this.darkSide.add(player) : this.darkSide.remove(player);
		if (changed) {
			this.markDirty();
		}
	}

	public void setRealHealth(UUID player, float health) {
		this.realHealth.put(player, health);
		this.markDirty();
	}

	@Nullable
	public Float takeRealHealth(UUID player) {
		Float health = this.realHealth.remove(player);
		if (health != null) {
			this.markDirty();
		}
		return health;
	}

	// ------------------------------------------------------------------ пророчество

	public int getStage() {
		return this.stage;
	}

	public void setStage(int stage) {
		if (this.stage != stage) {
			this.stage = stage;
			this.markDirty();
		}
	}

	// ------------------------------------------------------------------ сохранение

	@Override
	public NbtCompound writeNbt(NbtCompound nbt) {
		NbtList openList = new NbtList();
		for (FountainKey key : this.open) {
			NbtCompound c = new NbtCompound();
			c.putString("Dim", key.dimension());
			c.putLong("Pos", key.pos());
			openList.add(c);
		}
		nbt.put("Open", openList);

		NbtList infoList = new NbtList();
		for (Map.Entry<FountainKey, FountainInfo> e : this.infos.entrySet()) {
			NbtCompound c = new NbtCompound();
			c.putString("Dim", e.getKey().dimension());
			c.putLong("Pos", e.getKey().pos());
			c.putString("Theme", e.getValue().theme().id);
			c.putString("Place", e.getValue().place().id);
			c.putInt("Region", e.getValue().region());
			infoList.add(c);
		}
		nbt.put("Infos", infoList);

		NbtCompound regions = new NbtCompound();
		for (Map.Entry<String, Integer> e : this.nextRegion.entrySet()) {
			regions.putInt(e.getKey(), e.getValue());
		}
		nbt.put("NextRegion", regions);

		NbtList built = new NbtList();
		for (String s : this.builtRegions) {
			built.add(NbtString.of(s));
		}
		nbt.put("Built", built);

		NbtList returnList = new NbtList();
		for (Map.Entry<UUID, ReturnPoint> e : this.returns.entrySet()) {
			ReturnPoint p = e.getValue();
			NbtCompound c = new NbtCompound();
			c.putUuid("Player", e.getKey());
			c.putString("Dim", p.dimension());
			c.putDouble("X", p.x());
			c.putDouble("Y", p.y());
			c.putDouble("Z", p.z());
			c.putFloat("Yaw", p.yaw());
			c.putFloat("Pitch", p.pitch());
			returnList.add(c);
		}
		nbt.put("Returns", returnList);

		NbtList sideList = new NbtList();
		for (UUID id : this.darkSide) {
			NbtCompound c = new NbtCompound();
			c.putUuid("Player", id);
			sideList.add(c);
		}
		nbt.put("DarkSide", sideList);

		NbtList healthList = new NbtList();
		for (Map.Entry<UUID, Float> e : this.realHealth.entrySet()) {
			NbtCompound c = new NbtCompound();
			c.putUuid("Player", e.getKey());
			c.putFloat("Health", e.getValue());
			healthList.add(c);
		}
		nbt.put("RealHealth", healthList);

		nbt.putInt("Stage", this.stage);
		return nbt;
	}

	public static FountainState fromNbt(NbtCompound nbt) {
		FountainState state = new FountainState();
		NbtList openList = nbt.getList("Open", NbtElement.COMPOUND_TYPE);
		for (int i = 0; i < openList.size(); i++) {
			NbtCompound c = openList.getCompound(i);
			state.open.add(new FountainKey(c.getString("Dim"), c.getLong("Pos")));
		}
		NbtList infoList = nbt.getList("Infos", NbtElement.COMPOUND_TYPE);
		for (int i = 0; i < infoList.size(); i++) {
			NbtCompound c = infoList.getCompound(i);
			DarkTheme theme = DarkTheme.byId(c.getString("Theme"));
			PlaceType place = PlaceType.byId(c.getString("Place"));
			if (theme != null) {
				state.infos.put(new FountainKey(c.getString("Dim"), c.getLong("Pos")), new FountainInfo(theme, place, c.getInt("Region")));
			}
		}
		NbtCompound regions = nbt.getCompound("NextRegion");
		for (String key : regions.getKeys()) {
			state.nextRegion.put(key, regions.getInt(key));
		}
		NbtList built = nbt.getList("Built", NbtElement.STRING_TYPE);
		for (int i = 0; i < built.size(); i++) {
			state.builtRegions.add(built.getString(i));
		}
		NbtList returnList = nbt.getList("Returns", NbtElement.COMPOUND_TYPE);
		for (int i = 0; i < returnList.size(); i++) {
			NbtCompound c = returnList.getCompound(i);
			if (c.containsUuid("Player")) {
				state.returns.put(c.getUuid("Player"), new ReturnPoint(c.getString("Dim"), c.getDouble("X"), c.getDouble("Y"),
						c.getDouble("Z"), c.getFloat("Yaw"), c.getFloat("Pitch")));
			}
		}
		NbtList sideList = nbt.getList("DarkSide", NbtElement.COMPOUND_TYPE);
		for (int i = 0; i < sideList.size(); i++) {
			NbtCompound c = sideList.getCompound(i);
			if (c.containsUuid("Player")) {
				state.darkSide.add(c.getUuid("Player"));
			}
		}
		NbtList healthList = nbt.getList("RealHealth", NbtElement.COMPOUND_TYPE);
		for (int i = 0; i < healthList.size(); i++) {
			NbtCompound c = healthList.getCompound(i);
			if (c.containsUuid("Player")) {
				state.realHealth.put(c.getUuid("Player"), c.getFloat("Health"));
			}
		}
		state.stage = nbt.getInt("Stage");
		return state;
	}
}
