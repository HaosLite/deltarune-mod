package ru.danil.darkfountains.world;

/**
 * Какое место вокруг фонтана. От него зависит, как выглядит участок тёмного мира:
 * зал, деревня из хижин, руины древнего города или открытая местность с менгирами.
 */
public enum PlaceType {
	HOUSE("house"),
	VILLAGE("village"),
	CITY("city"),
	WILD("wild");

	public final String id;

	PlaceType(String id) {
		this.id = id;
	}

	public String translationKey() {
		return "place.darkfountains." + this.id;
	}

	public static PlaceType byId(String id) {
		for (PlaceType type : values()) {
			if (type.id.equals(id)) {
				return type;
			}
		}
		return WILD;
	}
}
