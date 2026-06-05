from worlds.generic.Rules import forbid_items_for_player, add_rule, LocationProgressType
from .Options import Goal


def create_rules(self, location_table):
    multiworld = self.multiworld
    player = self.player
    options = self.options
