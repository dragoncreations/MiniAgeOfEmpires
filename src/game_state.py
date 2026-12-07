from typing import List, Tuple, Set, Optional
from src.entities import Unit, Building, TileMap, UnitState
from src.pathfinding import find_path

class GameState:
    """Przechowuje stan gry, jednostki, budynki oraz obsługę ścieżek."""
    def __init__(self, map_width: int, map_height: int, tile_size: int) -> None:
        self.gold: int = 250
        self.energy: int = 50

        # Inicjalizacja mapy świata
        self.tile_map: TileMap = TileMap(map_width, map_height, tile_size)

        # Początkowe pozycje jednostek na środkach kafelków obok bazy
        self.units: List[Unit] = [
            Unit(4.0, 2.0, "worker"),
            Unit(4.0, 3.0, "worker")
        ]
        self.buildings: List[Building] = [
            Building(2, 2, "base")
        ]

    def get_obstacles(self, excluding_unit: Optional[Unit] = None) -> Set[Tuple[int, int]]:
        """Zwraca przeszkody: woda, budynki oraz pozycje INNYCH jednostek."""
        obstacles: Set[Tuple[int, int]] = set()

        # 1. Woda
        for x in range(self.tile_map.width):
            for y in range(self.tile_map.height):
                if self.tile_map.tiles[x][y] == 1:
                    obstacles.add((x, y))

        # 2. Budynki (2x2)
        for b in self.buildings:
            for bx in range(b.x, b.x + 2):
                for by in range(b.y, b.y + 2):
                    obstacles.add((bx, by))

        # 3. Pozostałe jednostki jako przeszkody na siatce
        for unit in self.units:
            if unit is not excluding_unit:
                obstacles.add((int(round(unit.x)), int(round(unit.y))))

        return obstacles

    def update(self, dt: float) -> None:
        """Aktualizacja logiki stanu gry w każdej klatce."""
        for unit in self.units:
            unit.update(dt)

    def can_order_attack(self) -> bool:
        """Sprawdzenie ograniczenia zasobów: minimalna ilość złota (np. 10) do wykonania ataku."""
        return self.gold >= 10