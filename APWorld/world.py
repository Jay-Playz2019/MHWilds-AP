from collections.abc import Mapping
from typing import Any
import logging

from worlds.AutoWorld import World

from . import web_world
from . import options as mhwilds_options

from . import items
from . import locations
from . import regions
from . import rules
from .data.monsters import MONSTERS
from .data.weapons import WEAPONS

class MHWildsWorld(World):
    """
    {PLACEHOLDER} Monster Hunter Wilds is an action game about hunting monsters.
    """
    game = "MHWilds"
    
    web = web_world.MHWildsWebWorld()
    
    # Options
    options_dataclass = mhwilds_options.MHWildsOptions
    options: mhwilds_options.MHWildsOptions
    
    # ID lookups
    location_name_to_id = locations.LOCATION_NAME_TO_ID
    item_name_to_id = items.ITEM_NAME_TO_ID
    
    # Regions
    # In the future, we can have different starting areas as an option
    origin_region_name = regions.ORIGIN_REGION_NAME
    region_names:list[Any] # Populated by regions.py
    
    # Weapons
    starting_weapon: dict # Populated by generate_early
    weapon_pool: list[dict] = [w for w in WEAPONS] # Used to populate starting_weapon
    
    # Monsters
    monsters: list[dict] = [m for m in MONSTERS] # Used to populate itempool and location rules
    
    def generate_early(self) -> None:
        """Generates the starting weapon. In the future, starting monster licenses should go here"""
        # Weapons
        self.starting_weapon = self.random.choice(self.weapon_pool)
        
        logging.info(f"Starting weapon is {self.starting_weapon["name"]}")
    
    def create_regions(self) -> None:
        """Creates all world regions, adds them to their locations"""
        regions.create_and_connect_regions(self)
        locations.create_all_locations(self)
    
    def set_rules(self) -> None:
        """Sets all world rules"""
        rules.set_all_rules(self)
    
    def create_items(self) -> None:
        """Creates all world items"""
        items.create_all_items(self)
    
    def create_item(self, name:str) -> items.MHWildsItem:
        """Helper function to create an item"""
        return items.create_item_with_correct_classification(self, name)
    
    def get_filler_item_name(self) -> str:
        """
        Gets the name of a random filler item. This chain of functions could probably be made clearer, 
        but that's what I get from learning from and using various sections of other APWorlds.
        """
        return items.get_random_filler_item_name(self)
    
    def fill_slot_data(self) -> Mapping[str, Any]:
        """
        Sends client-side config to the in-game Lua plugin. 
        Currently not used, as we're just focusing on the APWorld side.
        """
        return self.options.as_dict()
