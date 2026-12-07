from typing import List
from src.entities import Unit, Building, TileMap

class GameState:
    """Zarządza aktualnym stanem gry, zasobami oraz kolekcjami obiektów."""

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

    def update(self, dt: float) -> None:
        """Aktualizacja logiki stanu gry w każdej klatce."""
        for unit in self.units:
            unit.update(dt)

    def can_order_attack(self) -> bool:
        """Sprawdzenie ograniczenia zasobów: minimalna ilość złota (np. 10) do wykonania ataku."""
        return self.gold >= 10