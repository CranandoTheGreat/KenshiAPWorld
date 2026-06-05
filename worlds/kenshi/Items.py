from BaseClasses import ItemClassification
from typing import TypedDict, Dict, List, Set

class ItemDict(TypedDict):
    name: str
    id: int
    count: int
    classification: ItemClassification

base_id = 82000

item_table: List[ItemDict] = [
    {"name": "Basic Medkit", "id": base_id + 1, "count": 1, "classification": ItemClassification.useful},
    {"name": "Cats", "id": base_id + 2, "count": 1, "classification": ItemClassification.filler},
    {"name": "AP Research Materials", "id": base_id + 3, "count": 1, "classification": ItemClassification.progression},
    {"name": "Animal Claw", "id": base_id + 4, "count": 1, "classification": ItemClassification.filler},
    {"name": "Animal Horn", "id": base_id + 5, "count": 1, "classification": ItemClassification.filler},
    {"name": "Carbon", "id": base_id + 6, "count": 1, "classification": ItemClassification.filler},
    {"name": "Damaged Book", "id": base_id + 7, "count": 1, "classification": ItemClassification.trap},
]

group_table: Dict[str, Set[str]] = {
    # "Coins": {"7 Coins", "13 Coins", "15 Coins", "18 Coins", "21 Coins", "25 Coins", "27 Coins", "32 Coins", "33 Coins", "50 Coins"},
    # "Maps": {"A Stormy View Map", "The King Map", "The Treasure of Sid Beach Map", "In Her Shadow Map"},
}
