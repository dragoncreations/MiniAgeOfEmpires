from enum import Enum
from typing import List

class UnitState(Enum):
    IDLE = 1
    MOVING = 2
    GATHERING = 3
    ATTACKING = 4


class Unit:
    """Reprezentacja pojedynczej jednostki w grze z maszyną stanów."""

    def __init__(self, x: float, y: float, unit_type: str) -> None:
        self.x: float = x
        self.y: float = y
        self.unit_type: str = unit_type
        self.health: int = 100
        self.state: UnitState = UnitState.IDLE
        self.target_x: float = x
        self.target_y: float = y

    def update(self, dt: float) -> None:
        """Aktualizacja logiki jednostki (ruch w przestrzeni siatki)."""
        if self.state == UnitState.MOVING:
            dx = self.target_x - self.x
            dy = self.target_y - self.y
            dist = (dx ** 2 + dy ** 2) ** 0.5

            # Prędkość poruszania się po siatce (np. 5 kafelków na sekundę)
            speed = 5.0
            step = speed * dt

            if dist <= step:
                self.x = self.target_x
                self.y = self.target_y
                self.state = UnitState.IDLE
            else:
                self.x += (dx / dist) * step
                self.y += (dy / dist) * step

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