"""
Currently, Frenzied and AT versions of monsters will not count as their own checks.
Guardians will, because they are counted as their own monsters. This differentiates between regular and G. Arkveld
"""

from __future__ import annotations
from typing import TYPE_CHECKING
from BaseClasses import Location

from . import items
from .regions import ORIGIN_REGION_NAME

from .data.monsters import *

if TYPE_CHECKING:
    from .world import MHWildsWorld

LOCATION_ID_BASE = 0
LOCATIONS_PER_MONSTER = 2

LOCATION_NAME_TO_ID: dict[str, int] = {}

MONSTER_REGIONS = (
    ("Windward Plains", PLAINS_MONSTERS),
    ("Scarlet Forest", FOREST_MONSTERS),
    ("Oilwell Basin", BASIN_MONSTERS),
    ("Iceshard Cliffs", CLIFFS_MONSTERS),
    ("Wyveria", RUINS_MONSTERS),
)

_next_location_id = LOCATION_ID_BASE + 1

for _monster in MONSTERS: # Iterate through every monster
    for _region_name, _region_monsters in MONSTER_REGIONS: # Iterate through every region they can be found in
        if _monster["name"] not in _region_monsters:
            continue
        for _slot in range(LOCATIONS_PER_MONSTER):
            _name = (
                f"Hunt {_monster["name"]} - {_region_name} "
                f"({_slot + 1}/{LOCATIONS_PER_MONSTER})"
            )
            LOCATION_NAME_TO_ID[_name] = _next_location_id
            _next_location_id += 1


def hunt_location_names(monster: dict) -> list[str]:
    """
    Converts a monster's stored DB value into a set of checks. Each monster will have LOCATIONS_PER_MONSTER
    checks per region they can be found in. Nerscylla can be found in 3 locations, and thus has a total of 6 checks.
    
    """
    names: list[str] = []
    for region_name, region_monsters in MONSTER_REGIONS:
        if monster["name"] not in region_monsters:
            continue
        names.extend(
            f"Hunt {monster['name']} - {region_name} "
            f"({slot + 1}/{LOCATIONS_PER_MONSTER})"
            for slot in range(LOCATIONS_PER_MONSTER)
        )
    return names
    
class MHWildLocation(Location):
    game = "MHWilds"
    
def create_locations(world: MHWildsWorld) -> None:
    """Creates all locations for the multiworld."""
    regions = [world.get_region(n) for n in world.region_names]
    
    # Weapons aren't locations, only items.
    # Maybe in the future, we could have an option to send out a 
    # check for the first hunt completed with every weapon?
    
    # Region mapping for use with monster checks
    region_maps = [
        (regions[0], {}),
        (regions[1], {}),
        (regions[2], {}),
        (regions[3], {}),
        (regions[4], {}),
    ]

    # Monsters
    for monster in MONSTERS: # Iterate through all monsters
        for region_index, (region_name, region_monsters) in enumerate(MONSTER_REGIONS):
            # Iterate through every locale
            if monster["name"] not in region_monsters: # Skip if not in a certain locale
                # In the future, maybe change to only do locales they're part of, not skip ones they aren't
                continue
            location_names = [
                # If in the locale, create checks for each monster, per region they can be found in
                # E.G. Nerscylla can be found in 3 regions, so unlocking the Nerscylla license opens 6 checks
                f"Hunt {monster['name']} - {region_name} ({slot + 1}/{LOCATIONS_PER_MONSTER})"
                for slot in range(LOCATIONS_PER_MONSTER)
            ]
            region_maps[region_index][1].update({ # Update the region map with the location names and IDs
                name: LOCATION_NAME_TO_ID[name]
                for name in location_names
            })

    # Add all locations to their associated region
    for region, location_map in region_maps:
        region.add_locations(location_map, MHWildLocation)


def create_events(world: MHWildsWorld) -> None:
    """Creates all event 'items'."""
    origin = world.get_region(ORIGIN_REGION_NAME)
    origin.add_event(
        "Victory",
        "Victory",
        location_type=MHWildLocation,
        item_type=items.MHWildsItem,
    )


def create_all_locations(world: MHWildsWorld) -> None:
    """Creates all locations and events"""
    create_locations(world)
    create_events(world)
