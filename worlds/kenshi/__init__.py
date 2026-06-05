from typing import ClassVar, Dict, Any, Type
from BaseClasses import ItemClassification, Region, Location, Item, Tutorial
from Options import PerGameCommonOptions
from worlds.AutoWorld import World, WebWorld
from worlds.generic.Rules import LocationProgressType
from .Items import item_table, group_table, base_id
from .Locations import location_table
from .Rules import create_rules
from .Options import KenshiOptions, kenshi_option_groups

class KenshiWeb(WebWorld):
    theme = "ocean"
    tutorials = [Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up the A Short Hike randomizer connected to an Archipelago Multiworld",
        "English",
        "setup_en.md",
        "setup/en",
        ["Chandler"]
    )]
    option_groups = kenshi_option_groups

class KenshiWorld(World):
    """
    A Short Hike is a relaxing adventure set on the islands of Hawk Peak. Fly and climb using Claire's wings and Golden Feathers
    to make your way up to the summit. Along the way you'll meet other hikers, discover hidden treasures,
    and take in the beautiful world around you.
    """

    game = "Kenshi"
    web = KenshiWeb()

    item_name_to_id = {item["name"]: item["id"] for item in item_table}
    location_name_to_id = {loc["name"]: loc["id"] for loc in location_table}
    location_name_to_game_id = {loc["name"]: loc["inGameId"] for loc in location_table}
    location_name_to_stealing = {loc["name"]: loc["isStealing"] for loc in location_table}

    item_name_groups = group_table
    
    options_dataclass: ClassVar[Type[PerGameCommonOptions]] = KenshiOptions
    options: KenshiOptions

    required_client_version = (0, 4, 4)

    def get_filler_item_name(self) -> str:
        return self.options.filler_coin_amount.current_option_name

    def create_item(self, name: str) -> "KenshiItem":
        item_id: int = self.item_name_to_id[name]
        id = item_id - base_id - 1

        classification = item_table[id]["classification"]

        return KenshiItem(name, classification, item_id, player=self.player)

    def create_items(self) -> None:
        itempool = []
        for item in item_table:
            count = item["count"]
            
            if count <= 0:
                continue
            else:
                for i in range(count):
                    itempool.append(self.create_item(item["name"]))

        junk = len(self.multiworld.get_unfilled_locations(self.player)) - len(itempool)
        itempool += [self.create_item(self.get_filler_item_name()) for _ in range(junk)]

        self.multiworld.itempool += itempool

    def create_regions(self) -> None:
        menu_region = Region("Menu", self.player, self.multiworld)
        self.multiworld.regions.append(menu_region)
        
        main_region = Region("The Hub", self.player, self.multiworld)

        for loc in self.location_name_to_id.keys():
            kenLoc = KenshiLocation(self.player, loc, self.location_name_to_id[loc], main_region)
            if self.location_name_to_stealing[loc] and not self.options.stealing:
                kenLoc.progress_type = LocationProgressType.EXCLUDED
            main_region.locations.append(kenLoc)

        self.multiworld.regions.append(main_region)

        menu_region.connect(main_region)

        if self.options.goal == "research":
            self.multiworld.completion_condition[self.player] = lambda state: state.has("AP Research Materials", self.player, 1)

    def set_rules(self):
        create_rules(self, location_table)

    def fill_slot_data(self) -> Dict[str, Any]:
        options = self.options

        settings = {
            "goal": int(options.goal),
            "stealing": bool(options.stealing),
        }
    
        slot_data = {
            "settings": settings,
        }
    
        return slot_data

class KenshiItem(Item):
    game: str = "Kenshi"

class KenshiLocation(Location):
    game: str = "Kenshi"
