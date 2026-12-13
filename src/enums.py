from enum import Enum, auto

class TileType(Enum):
    GRASS = 0
    WATER = 1
    GOLD = 2
    WOOD = 3     # Gotowe pod las/drewno
    STONE = 4    # Gotowe pod kamień


class BuildingType(Enum):
    TOWN_CENTER = "base"
    BARRACKS = "barracks"
    HOUSE = "house"


class UnitType(Enum):
    WORKER = "worker"
    SOLDIER = "soldier"


class UnitState(Enum):
    IDLE = 1
    MOVING = 2
    GATHERING = 3
    ATTACKING = 4