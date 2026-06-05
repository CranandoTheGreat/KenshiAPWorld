from typing import List, TypedDict

class LocationInfo(TypedDict):
    name: str
    id: int
    inGameId: str
    isStealing: bool

base_id = 83000

location_table: List[LocationInfo] = [
    # The Hub - Bar Shop
    {"name": "The Hub Bar Shop Item 1", 
        "id": base_id + 1, 
        "inGameId": "10-archipelago.mod", 
        "isStealing": False},
    {"name": "The Hub Bar Shop Item 2", 
        "id": base_id + 2, 
        "inGameId": "12-archipelago.mod", 
        "isStealing": False},

    # The Hub - Freestanding Items
    {"name": "The Hub Bar Table Item 1",
        "id": base_id + 3,
        "inGameId": "16-archipelago.mod",
        "isStealing": True},
]
