from typing import List, Tuple, Set, Optional
from src.entities import Unit, Building, TileMap
from src.enums import TileType, UnitType, BuildingType

class GameState:
    """Zarządza pełnym stanem logiki gry (jednostki, budynki, zasoby, mapa)."""

    def __init__(self, map_width: int, map_height: int, tile_size: int) -> None:
        self.gold: int = 200
        self.wood: int = 150
        self.food: int = 100
        self.housing_capacity: int = 10

        self.tile_map: TileMap = TileMap(map_width, map_height, tile_size)

        # Początkowe obiekty w świecie
        self.units: List[Unit] = [
            Unit(4.0, 2.0, UnitType.WORKER.value),
            Unit(4.0, 3.0, UnitType.WORKER.value)
        ]
        self.buildings: List[Building] = [
            Building(2, 2, BuildingType.TOWN_CENTER.value, width=2, height=2)
        ]

    def get_obstacles(
        self,
        excluding_unit: Optional[Unit] = None,
        excluding_units: Optional[List[Unit]] = None
    ) -> Set[Tuple[int, int]]:
        """Zwraca zbiór zablokowanych pól: woda, złoto, budynki oraz inne jednostki."""
        obstacles: Set[Tuple[int, int]] = set()

        # 1. Kafelki nieprzejezdne (Woda, Złoto)
        for x in range(self.tile_map.width):
            for y in range(self.tile_map.height):
                t_type = self.tile_map.tiles[x][y]
                if t_type in (TileType.WATER.value, TileType.GOLD.value):
                    obstacles.add((x, y))

        # 2. Budynki na podstawie ich własnych wymiarów width x height
        for b in self.buildings:
            for bx in range(b.x, b.x + b.width):
                for by in range(b.y, b.y + b.height):
                    obstacles.add((bx, by))

        # 3. Wykluczone jednostki z kolizji
        excluded_set: Set[Unit] = set()
        if excluding_unit:
            excluded_set.add(excluding_unit)
        if excluding_units:
            excluded_set.update(excluding_units)

        for unit in self.units:
            if unit not in excluded_set:
                obstacles.add((int(round(unit.x)), int(round(unit.y))))

        return obstacles

    def update(self, dt: float) -> None:
        """Aktualizacja logiki wszystkich jednostek."""
        for unit in self.units:
            unit.update(dt)