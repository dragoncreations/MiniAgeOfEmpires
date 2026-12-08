from enum import Enum
from typing import List, Tuple

class UnitState(Enum):
    IDLE = 1
    MOVING = 2
    GATHERING = 3
    ATTACKING = 4


class Unit:
    """Reprezentuje jednostkę w grze."""
    def __init__(self, x: float, y: float, unit_type: str) -> None:
        self.x: float = x
        self.y: float = y
        self.target_x: float = x
        self.target_y: float = y
        self.unit_type: str = unit_type
        self.state: UnitState = UnitState.IDLE
        self.path: List[Tuple[float, float]] = []  # Lista punktów ścieżki (waypoints)
        self.is_selected: bool = False  # Flaga zaznaczenia jednostki

    def update(self, dt: float) -> None:
        """Aktualizacja ruchu jednostki wzdłuż ścieżki A*."""
        if self.state == UnitState.MOVING:
            if not self.path:
                self.state = UnitState.IDLE
                return

            # Celuj w pierwszy punkt z kolejki ścieżki
            target_wx, target_wy = self.path[0]

            dx = target_wx - self.x
            dy = target_wy - self.y
            dist = (dx ** 2 + dy ** 2) ** 0.5

            speed = 3.0  # Prędkość poruszania się po siatce
            step = speed * dt

            if dist <= step:
                # Osiągnęliśmy punkt pośredni, przechodzimy do następnego
                self.x = target_wx
                self.y = target_wy
                self.path.pop(0)
                if not self.path:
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