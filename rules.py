"""Sets all rules for the world"""
from __future__ import annotations

from typing import TYPE_CHECKING

from rule_builder.rules import Has, HasAll

from .items import monster_license_item_name
from .locations import hunt_location_names

if TYPE_CHECKING:
    from .world import MHWildsWorld
    
def set_all_rules(world: MHWildsWorld) -> None:
    """Sets all rules for the APWorld"""
    set_all_entrance_rules(world)
    set_all_location_rules(world)
    set_completion_condition(world)
    
def set_all_entrance_rules(world: MHWildsWorld) -> None:
    """Maps all start locked (except plains), and need an item to unlock."""
    from .regions import MAP_ENTRANCES
        
    # Once again, probably could be improved via for loop
    # Get entrances for map areas
    forest_entrance = world.get_entrance(MAP_ENTRANCES[0])
    basin_entrance = world.get_entrance(MAP_ENTRANCES[1])
    cliffs_entrance = world.get_entrance(MAP_ENTRANCES[2])
    ruins_entrance = world.get_entrance(MAP_ENTRANCES[3])
    
    # Create rules
    forest_rule = Has("Unlock Scarlet Forest")
    basin_rule = Has("Unlock Oilwell Basin")
    cliffs_rule = Has("Unlock Iceshard Cliffs")
    ruins_rule = Has("Unlock Wyveria")
    
    # Set rules
    world.set_rule(forest_entrance, forest_rule)
    world.set_rule(basin_entrance, basin_rule)
    world.set_rule(cliffs_entrance, cliffs_rule)
    world.set_rule(ruins_entrance, ruins_rule)
    return
    
def set_all_location_rules(world: MHWildsWorld) -> None:
    # Monsters
    # Logically, any set of checks needs both their monster license and corresponding locale
    for monster in world.monsters: # For every monster
        license_name = monster_license_item_name(monster) # Get their license name
        license_rule = Has(license_name) # Create the rule
        for location_name in hunt_location_names(monster): # For every check the monster has
            world.set_rule(world.get_location(location_name), license_rule) # Apply the rule of needing a license

    # Victory - currently defined by having every monster license
    all_licenses = [monster_license_item_name(m) for m in world.monsters]
    # `HasAll()` takes in several strings, not a list, * is Python's unpacking operator to do exactly that. Handy!
    victory_rule = HasAll(*all_licenses)
    world.set_rule(world.get_location("Victory"), victory_rule)

def set_completion_condition(world: MHWildsWorld):
    """Sets the completion condition.  Currently defined by having every monster's licnese."""
    world.multiworld.completion_condition[world.player] = (
        lambda state: state.has("Victory", world.player)
    )
