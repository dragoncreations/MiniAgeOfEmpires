from src.entities import Unit
from src.enums import TileType
from src.tilemap_loader import load_game_data


class GameState:
    """Zarządza pełnym stanem logiki gry (jednostki, budynki, zasoby, mapa)."""

    def __init__(self, map_file: str, tile_size: int) -> None:
        data = load_game_data(map_file, tile_size)
        self.tile_map = data["tile_map"]
        self.buildings = data["buildings"]
        self.units = data["units"]

        self.gold: int = 200
        self.wood: int = 150
        self.food: int = 100
        self.housing_capacity: int = 10

    def get_obstacles(self, excluding_unit: Unit | None = None, excluding_units: list[Unit] | None = None) -> set[tuple[int, int]]:
        """Zwraca zbiór zablokowanych pól: woda, złoto, budynki oraz inne jednostki."""
        obstacles: set[tuple[int, int]] = set()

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
        excluded_set: set[Unit] = set()
        if excluding_unit:
            excluded_set.add(excluding_unit)
        if excluding_units:
            excluded_set.update(excluding_units)

        for unit in self.units:
            if unit not in excluded_set:
                obstacles.add((round(unit.x), round(unit.y)))

        return obstacles

    def update(self, dt: float) -> None:
        """Aktualizacja logiki wszystkich jednostek."""
        for unit in self.units:
            unit.update(dt)
