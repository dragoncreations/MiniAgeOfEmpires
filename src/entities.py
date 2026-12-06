from typing import List

class Unit:
    """Reprezentacja pojedynczej jednostki w grze."""

    def __init__(self, x: float, y: float, unit_type: str) -> None:
        self.x: float = x
        self.y: float = y
        self.unit_type: str = unit_type
        self.health: int = 100


class Building:
    """Reprezentacja budynku w grze."""

    def __init__(self, x: int, y: int, building_type: str) -> None:
        self.x: int = x
        self.y: int = y
        self.building_type: str = building_type
        self.health: int = 500


class TileMap:
    """Reprezentacja mapy kafelkowej świata gry."""

    def __init__(self, width: int, height: int, tile_size: int) -> None:
        self.width: int = width
        self.height: int = height
        self.tile_size: int = tile_size
        # 0: trawa, 1: woda, 2: złoto
        self.tiles: List[List[int]] = [[0 for _ in range(height)] for _ in range(width)]

    def set_tile(self, x: int, y: int, tile_type: int) -> None:
        """Ustawia typ kafelka na podanych współrzędnych siatki."""
        if 0 <= x < self.width and 0 <= y < self.height:
            self.tiles[x][y] = tile_type