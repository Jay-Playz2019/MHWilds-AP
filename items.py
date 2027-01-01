"""
ID Layout:
1-100: Monster license items {PLACEHOLDER - DOESNT INCLUDE FRENZIED AND AT}
101-120: Weapon license items - Yes, I know there are only 14 weapon types, this is to keep nums easy
121-130: Region unlock items
10001-10999: Filler + Traps
"""

from __future__ import annotations
from typing import TYPE_CHECKING
from BaseClasses import Item, ItemClassification

if TYPE_CHECKING:
    from .world import MHWildsWorld

from .data.monsters import MONSTERS, PLAINS_MONSTERS
from .data.weapons import WEAPONS

# Unique int IDs associated with each item
ITEM_NAME_TO_ID: dict[str, int] = {}

# WEAPONS
for _i, _weapon in enumerate(WEAPONS): # Iterate through weapons
    _name =f"{_weapon["name"]} License" # Give them a name
    ITEM_NAME_TO_ID[_name] = 101 + _i # Add them to the ID map
    
def weapon_license_item_name(weapon: dict) -> str:
    """
    Return the AP item name for the license of a given weapon type
    Formatted as `Hammer License`, etc.
    """
    return f"{weapon['name']} License"

_WEAPON_LICENSE_NAMES = frozenset(weapon_license_item_name(w) for w in WEAPONS)

# MONSTERS
for _i, _monster in enumerate(MONSTERS): # Iterate through monsters
    _name = f"{_monster["name"]} License" # Give them a name
    ITEM_NAME_TO_ID[_name] = 1 + _i # Add to the ID map
    
def monster_license_item_name(monster: dict) -> str:
    """
    Return the AP item name for the license of a given monster
    Formatted as `Rathian License`, etc.
    """
    return f"{monster['name']} License"

# REGION UNLOCKS
for _i, _region in enumerate(["Scarlet Forest", "Oilwell Basin", "Iceshard Cliffs", "Wyveria"]): # Iterate through regions
    _name = f"Unlock {_region}" # Give them a name
    ITEM_NAME_TO_ID[_name] = 121 + _i # Add to the ID map

# FILLER
FILLER_ITEM_NAMES = ["Full Heal"]
TRAP_ITEM_NAMES = ["On The Edge"]

for _i, _item in enumerate(FILLER_ITEM_NAMES + TRAP_ITEM_NAMES): # Iterate through all filler and traps
    ITEM_NAME_TO_ID[_item] = 10_000 + _i # Add to the ID map

def get_random_filler_item_name(world:MHWildsWorld) -> str:
    """
    Gets the name of a random filler item, as defined in TRAP_ITEM_NAMES and FILLER_ITEM_NAMES
    The chance of a trap is defined in world options. Called in world.get_filler_item_name
    """
    if world.random.randint(0, 99) < world.options.trap_chance: # If they rolled a trap
        return world.random.choice(TRAP_ITEM_NAMES) # Trap
    return world.random.choice(FILLER_ITEM_NAMES) # Filler

class MHWildsItem(Item):
    game = "MHWilds"

def create_item_with_correct_classification(world:MHWildsWorld, name: str) -> MHWildsItem:
    """Creates an item with the correct classification based on its name"""
    if name in FILLER_ITEM_NAMES: # Filler
        classification = ItemClassification.filler
    elif name in TRAP_ITEM_NAMES: # Traps
        classification = ItemClassification.trap
    elif name == "Victory": # Victory
        classification = ItemClassification.progression_skip_balancing
    elif name in _WEAPON_LICENSE_NAMES: # Weapons
        # Potentially in the future this can be progressive if we add any weapon-specific checks
        classification = ItemClassification.useful
    elif name in (monster_license_item_name(m) for m in MONSTERS): # Monsters
        classification = ItemClassification.progression
    elif name.startswith("Unlock "): # Region unlocks
        # Should maybe rename in the future to avoid conflict with any other unlocks
        classification = ItemClassification.progression
    else: # Anything else
        raise Exception(f"Unknown item name {name} in create_item_with_correct_classification")

    # PLACEHOLDER insert any items that change class with options here
    return MHWildsItem(name, classification, ITEM_NAME_TO_ID[name], world.player)

def create_all_items(world: MHWildsWorld) -> None:  
    """
    Creates all items and adds them to the itempool
    Also precollects the starting weapon license
    """  
    
    itempool: list[MHWildsItem] = []
    precollected: list[MHWildsItem] = []
    
    # Weapons
    starting_weapon_name = world.starting_weapon["name"] # Get the starting weapon
    precollected.append(create_item_with_correct_classification( 
        world, weapon_license_item_name(world.starting_weapon))) # Add it to the precollected list
    
    non_starter_weapons = [w for w in world.weapon_pool if w["name"] != starting_weapon_name] # Get remanining weapons
    for weapon in non_starter_weapons: 
        itempool.append(create_item_with_correct_classification( # Add to itempool
            world, weapon_license_item_name(weapon)))
    
    # Monsters
    starting_monsters = [
        monster for monster in world.monsters if monster["name"] in PLAINS_MONSTERS
    ]
    starting_monster_names = {monster["name"] for monster in starting_monsters}

    for monster in starting_monsters:
        precollected.append(create_item_with_correct_classification(
            world, monster_license_item_name(monster)))

    for monster in world.monsters:
        if monster["name"] in starting_monster_names:
            continue
        item_name = monster_license_item_name(monster) # Get the item name
        item = create_item_with_correct_classification(world, item_name) # Create the item
        itempool.append(item) # Add to the itempool 
    
    # Region Unlocks
    # In the future, maybe we can have an option to pick which starting region, or randomize it
    for region in ["Scarlet Forest", "Oilwell Basin", "Iceshard Cliffs", "Wyveria"]: # Iterate through regions
        item_name = f"Unlock {region}" # Get the item name
        item = create_item_with_correct_classification(world, item_name) # Create the item
        itempool.append(item) # Add to the itempool
    
    # Filler
    # Fills the remainder of the itempool with filler or traps
    unfilled = len(world.multiworld.get_unfilled_locations(world.player))
    needed_filler = unfilled - len(itempool)
    
    itempool += [world.create_filler() for _ in range(needed_filler)]
    
    world.multiworld.itempool += itempool # Add itempool to the multiworld pool
    
    for item in precollected: # For every precollected item
        world.push_precollected(item) # Precollect it
