from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Region

if TYPE_CHECKING:
    from .world import MHWildsWorld
    
ORIGIN_REGION_NAME = "Origin"

# In the future, it's probably worth splitting this off into a universal thing so that we can use it throughout
MAP_ENTRANCES = tuple(["Unlock Scarlet Forest", "Unlock Oilwell Basin", "Unlock Iceshard Cliffs", "Unlock Wyveria"])

def create_and_connect_regions(world: MHWildsWorld) -> None:
    """Windward plains is unlocked by default (might be changed later), all others require unlock items"""
    all_regions = []
    origin = Region(ORIGIN_REGION_NAME, world.player, world.multiworld)
    all_regions.append(origin)
    
    # There's definitely better a way to do this with a for loop to save on repetition and space
    forest = Region("Scarlet Forest", world.player, world.multiworld)
    origin.connect(forest, MAP_ENTRANCES[0])
    all_regions.append(forest)
    
    basin = Region("Oilwell Basin", world.player, world.multiworld)
    origin.connect(basin, MAP_ENTRANCES[1])
    all_regions.append(basin)
    
    cliffs = Region("Iceshard Cliffs", world.player, world.multiworld)
    origin.connect(cliffs, MAP_ENTRANCES[2])
    all_regions.append(cliffs)
    
    ruins = Region("Wyveria", world.player, world.multiworld)
    origin.connect(ruins, MAP_ENTRANCES[3])
    all_regions.append(ruins)
    
    world.multiworld.regions += all_regions
    world.region_names = [r.name for r in all_regions]
