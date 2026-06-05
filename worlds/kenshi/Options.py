from dataclasses import dataclass
from Options import Choice, OptionGroup, PerGameCommonOptions, Range, StartInventoryPool, Toggle, DefaultOnToggle

class Goal(Choice):
    """Choose the end goal.
    Research: Gain enough AP Research Materials to research releasing your game"""
    display_name = "Goal"
    option_research = 0
    default = 0

class Stealing(Toggle):
    """When enabled, items that need to be stolen in order to be obtained can hold progression items."""
    display_name = "Require Stealing"
    default = False

class CostRange(Range):
    """PLACEHOLDER: The Range in which a shop item can be valued at."""
    display_name = "Shop Cost Range"
    range_start = 25
    range_end = 200
    default = 100

@dataclass
class KenshiOptions(PerGameCommonOptions):
    start_inventory_from_pool: StartInventoryPool
    goal: Goal
    cost_range: CostRange
    stealing: Stealing

kenshi_option_groups = [
    OptionGroup("General Options", [
        Goal
    ]),
    OptionGroup("Logic Options", [
        Stealing
    ]),
    OptionGroup("Shop Options", [
        CostRange
    ])
]
