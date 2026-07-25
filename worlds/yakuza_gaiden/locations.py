from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Location
<<<<<<< HEAD
import re
=======

>>>>>>> da8f9059 (first ap implementation for yak gaiden)
import orjson
import pkgutil

if TYPE_CHECKING:
    from .world import YakuzaGaiden


def load_json_data(data_name: str):
    return orjson.loads(
        pkgutil.get_data(__name__, "data/" + data_name).decode("utf-8-sig")
    )


LOCATIONS = load_json_data("locations.json")


<<<<<<< HEAD
LOCATION_NAME_TO_DATA = {
    location["label"]: location
    for location in LOCATIONS.values()
}

LOCATION_NAME_TO_ID = {
    location["label"]: int(location["id"])
    for location in LOCATIONS.values()
    if location.get("region", "").upper() != "JUNK"
}


OPTION_TAGS = {
    "POCKET CIRCUIT": "pocket_circuit",
    "WEIRD SHOPS": "weird_shops",
    "SHOPS": "shops",
    "CONSUMABLE SHOPS": "consumable_shops",
    "CASINO": "casino",
    "DARTS": "darts",
    "POOL": "pool",
    "GOLF": "golf",
    "SHOGI": "shogi",
    "MINIGAMES": "minigames",
    "AKAME TASK": "akame_tasks",
    "AKAME TRIAL": "akame_trial",
    "AKAME COMBAT": "akame_combat",
    "AKAME FETCH": "akame_fetch",
    "AKAME PHOTO": "akame_photo",
    "AKAME OUTFIT": "akame_outfit",
    "SUBSTORY": "substory",
}

POCKET_CIRCUIT_SPECIAL_TAGS = {
    "CAR FRAME": "Car Frame",
    "CAR TIRES": "Car Tires",
    "CAR MOTOR": "Car Motor",
    "CAR GEARS": "Car Gears",
    "CAR MISC": "Car Misc",
}

=======
# Every location must have a unique integer ID associated with it.
# Lookup from location name to ID.
LOCATION_NAME_TO_ID = {
    location["label"]: int(location["id"])
    for location in LOCATIONS.values()
}

LOCATION_REGION_MAP = {
    "SOTENBORI": "Sotenbori",
    "YOKOHAMA": "Yokohama",
    "POCKET_CIRCUIT": "Pocket Circuit",
    "COLOSSEUM": "Colosseum Entrance",
}

# Each Location instance must correctly report the "game" it belongs to.
# To make this simple, it is common practice to subclass the basic Location class and override the "game" field.
>>>>>>> da8f9059 (first ap implementation for yak gaiden)
class YakuzaGaidenLocation(Location):
    game = "YakuzaGaiden"


<<<<<<< HEAD
=======
# Let's make one more helper method before we begin actually creating locations.
# Later on in the code, we'll want specific subsections of LOCATION_NAME_TO_ID.
# To reduce the chance of copy-paste errors writing something like {"Chest": LOCATION_NAME_TO_ID["Chest"]},
# let's make a helper method that takes a list of location names and returns them as a dict with their IDs.
# Note: There is a minor typing quirk here. Some functions want location addresses to be an "int | None",
# so while our function here only ever returns dict[str, int], we annotate it as dict[str, int | None].
>>>>>>> da8f9059 (first ap implementation for yak gaiden)
def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}


<<<<<<< HEAD
def get_pocket_circuit_special_category(location_name: str) -> str | None:
    location_data = LOCATION_NAME_TO_DATA.get(location_name)

    if location_data is None:
        return None

    raw_tags = location_data.get("tags", "")

    tags = {
        tag.strip().upper()
        for tag in raw_tags.split(",")
    }

    for tag, category in POCKET_CIRCUIT_SPECIAL_TAGS.items():
        if tag in tags:
            return category

    return None

def create_all_locations(world: YakuzaGaiden) -> None:
    create_regular_locations(world)
    create_events(world)

def get_grapple_limit(world, region_name):
    if region_name == "YOKOHAMA":
        return world.options.important_grapple_items_yokohama.value

    if region_name.startswith("SOTENBORI"):
        return world.options.important_grapple_items_sotenbori.value

    if region_name.startswith("COLOSSEUM"):
        return world.options.important_grapple_items_colosseum.value

    return 0

def create_regular_locations(world: YakuzaGaiden) -> None:
    # Grab regions created in regions.py
    yokohama = world.get_region("Yokohama")

    sotenbori_1 = world.get_region("Sotenbori 1")
    sotenbori_2 = world.get_region("Sotenbori 2")
    sotenbori_3 = world.get_region("Sotenbori 3")
    sotenbori_4 = world.get_region("Sotenbori 4")

    colosseum_1 = world.get_region("Colosseum 1")
    colosseum_2 = world.get_region("Colosseum 2")
    colosseum_3 = world.get_region("Colosseum 3")
    colosseum_4 = world.get_region("Colosseum 4")

    pocket_circuit_1 = world.get_region("Pocket Circuit 1")
    pocket_circuit_2 = world.get_region("Pocket Circuit 2")
    pocket_circuit_3 = world.get_region("Pocket Circuit 3")
    pocket_circuit_4 = world.get_region("Pocket Circuit 4")

    region_lookup = {
        "YOKOHAMA": yokohama,

        "SOTENBORI_1": sotenbori_1,
        "SOTENBORI_2": sotenbori_2,
        "SOTENBORI_3": sotenbori_3,
        "SOTENBORI_4": sotenbori_4,

        "COLOSSEUM_1": colosseum_1,
        "COLOSSEUM_2": colosseum_2,
        "COLOSSEUM_3": colosseum_3,
        "COLOSSEUM_4": colosseum_4,

        "POCKET_CIRCUIT_1": pocket_circuit_1,
        "POCKET_CIRCUIT_2": pocket_circuit_2,
        "POCKET_CIRCUIT_3": pocket_circuit_3,
        "POCKET_CIRCUIT_4": pocket_circuit_4,
=======
def create_all_locations(world: YakuzaGaiden) -> None:
    create_regular_locations(world)
    #create_events(world)


def create_regular_locations(world: YakuzaGaiden) -> None:
    # Finally, we need to put the Locations ("checks") into their regions.
    # Once again, before we do anything, we can grab our regions we created by using world.get_region()
    yokohama = world.get_region("Yokohama")
    sotenbori = world.get_region("Sotenbori")
    sotenbori_akame_3 = world.get_region("Sotenbori Post Akame 3")
    colosseum_bottom = world.get_region("Colosseum Entrance")
    colosseum_silver = world.get_region("Colosseum Silver")
    colosseum_gold = world.get_region("Colosseum Gold")
    pocket_circuit = world.get_region("Pocket Circuit")

    region_lookup = {
        "YOKOHAMA": yokohama,
        "SOTENBORI": sotenbori,
        "POCKET_CIRCUIT": pocket_circuit,
        "COLOSSEUM": colosseum_bottom,
>>>>>>> da8f9059 (first ap implementation for yak gaiden)
    }

    for location in LOCATIONS.values():

        if location["region"] == "JUNK":
            continue
<<<<<<< HEAD
        if location["region"] == "GOAL":
            continue

        tags = location.get("tags", "").upper()

        if location.get("region", "").upper() == "JUNK" or "JUNK" in tags:
            continue

        # Skip locations whose option is disabled
        skip = False

        for tag, option_name in OPTION_TAGS.items():

            if tag in tags and not getattr( world.options, option_name ):
                skip = True
                break

        if skip:
            continue

        if "PROGRESSIVE WIRE" in tags:

            if not world.options.progressive_grapple_items:
                continue

            max_grapple = get_grapple_limit( world, location["region"] )

            match = re.search( r"(\d+)$", location["label"] )

            if match:
                grapple_number = int(match.group(1))

                if grapple_number > max_grapple:
                    continue

        if "WIRE" in tags and "PROGRESSIVE WIRE" not in tags:
            if world.options.progressive_grapple_items:
                continue

        region = region_lookup.get(location["region"], sotenbori_1)

        region.add_locations( {location["label"]: int(location["id"])}, YakuzaGaidenLocation, )


def create_events(world: YakuzaGaiden) -> None:
    yokohama = world.get_region("Yokohama")

    yokohama.add_event( "[Goal] Defeat Shishido", "EVENT_DEFEAT_SHISHIDO" )

    if world.options.golden_ball_wincon:
        yokohama.add_event( "Collect All Golden Balls", "EVENT_GOLDEN_BALLS" )

    yokohama.add_event( "[Goal] Defeat Pocket Circuit Owner Rival Race", "EVENT_DEFEAT_POCKET_CIRCUIT_OWNER" )
=======

        region = region_lookup.get(location["region"], sotenbori)

        region.add_locations(
            {location["label"]: int(location["id"])},
            YakuzaGaidenLocation,
        )

    # Locations may be in different regions depending on the player's options.
    # In our case, the hammer option puts the Top Middle Chest into its own room called Top Middle Room.
    #top_middle_room_locations = get_location_names_with_ids(["Top Middle Chest"])
    #if world.options.hammer:
        #top_middle_room = world.get_region("Top Middle Room")
        #top_middle_room.add_locations(top_middle_room_locations, YakuzaGaidenLocation)
    #else:
        #yokohama.add_locations(top_middle_room_locations, YakuzaGaidenLocation)

    # Locations may exist only if the player enables certain options.
    # In our case, the extra_starting_chest option adds the Bottom Left Extra Chest location.
    #if world.options.pocket_circuit:
        # Once again, it is important to stress that even though the Bottom Left Extra Chest location doesn't always
        # exist, it must still always be present in the world's location_name_to_id.
        # Whether the location actually exists in the seed is purely determined by whether we create and add it here.
        #pocket_circuit_locations = get_location_names_with_ids(["Bottom Left Extra Chest"])
        #pocket_circuit.add_locations(pocket_circuit_locations, YakuzaGaidenLocation)


#def create_events(world: YakuzaGaiden) -> None:
    # Sometimes, the player may perform in-game actions that allow them to progress which are not related to Items.
    # In our case, the player must press a button in the top left room to open the final boss door.
    # AP has something for this purpose: "Event locations" and "Event items".
    # An event location is no different than a regular location, except it has the address "None".
    # It is treated during generation like any other location, but then it is discarded.
    # This location cannot be "sent" and its item cannot be "received", but the item can be used in logic rules.
    # Since we are creating more locations and adding them to regions, we need to grab those regions again first.
    #top_left_room = world.get_region("Top Left Room")
    #final_boss_room = world.get_region("Final Boss Room")

    # One way to create an event is simply to use one of the normal methods of creating a location.
    #button_in_top_left_room = YakuzaGaidenLocation(world.player, "Top Left Room Button", None, top_left_room)
    #top_left_room.locations.append(button_in_top_left_room)

    # We then need to put an event item onto the location.
    # An event item is an item whose code is "None" (same as the event location's address),
    # and whose classification is "progression". Item creation will be discussed more in items.py.
    # Note: Usually, items are created in world.create_items(), which for us happens in items.py.
    # However, when the location of an item is known ahead of time (as is the case with an event location/item pair),
    # it is common practice to create the item when creating the location.
    # Since locations also have to be finalized after world.create_regions(), which runs before world.create_items(),
    # we'll create both the event location and the event item in our locations.py code.
    #button_item = items.YakuzaGaidenItem("Top Left Room Button Pressed", ItemClassification.progression, None, world.player)
    #button_in_top_left_room.place_locked_item(button_item)

    # A way simpler way to do create an event location/item pair is by using the region.create_event helper.
    # Luckily, we have another event we want to create: The Victory event.
    # We will use this event to track whether the player can win the game.
    # The Victory event is a completely optional abstraction - This will be discussed more in set_rules().
    #final_boss_room.add_event(
        #"Final Boss Defeated", "Victory", location_type=YakuzaGaidenLocation, item_type=items.YakuzaGaidenItem
    #)

    # If you create all your regions and locations line-by-line like this,
    # the length of your create_regions might get out of hand.
    # Many worlds use more data-driven approaches using dataclasses or NamedTuples.
    # However, it is worth understanding how the actual creation of regions and locations works,
    # That way, we're not just mindlessly copy-pasting! :)
>>>>>>> da8f9059 (first ap implementation for yak gaiden)
