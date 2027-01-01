"""Eventually will have more options, but I just wanted to get this working for now."""

from dataclasses import dataclass

from Options import PerGameCommonOptions, Range

class TrapChance(Range):
    """Percent chance that any filler item will be replaced by a trap (higher = more traps)"""
    display_name = "Trap Chance"
    
    range_start = 0
    range_end = 100
    default = 0
    
@dataclass
class MHWildsOptions(PerGameCommonOptions):
    trap_chance: TrapChance
