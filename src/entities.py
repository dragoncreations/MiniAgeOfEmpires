from typing import List, Tuple
from src.enums import UnitState, UnitType, BuildingType

class Unit:
    """Reprezentuje jednostkę w grze (robotnik, żołnierz)."""

    def __init__(self, x: float, y: float, unit_type: str = UnitType.WORKER.value, speed: float = 3.0) -> None:
        self.x: float = x
        self.y: float = y
        self.target_x: float = x
        self.target_y: float = y
        self.unit_type: str = unit_type
        self.speed: float = speed
        self.state: UnitState = UnitState.IDLE
        self.path: List[Tuple[float, float]] = []
        self.is_selected: bool = False
        self.carried_resource: int = 0
        self.max_health: int = 50
        self.health: int = 50

    def update(self, dt: float) -> None:
        """Aktualizacja pozycji jednostki wzdłuż ścieżki A*."""
        if self.state == UnitState.MOVING:
            if not self.path:
                self.state = UnitState.IDLE
                return

            target_wx, target_wy = self.path[0]
            dx = target_wx - self.x
            dy = target_wy - self.y
            dist = (dx ** 2 + dy ** 2) ** 0.5
            step = self.speed * dt

            if dist <= step:
                self.x = target_wx
                self.y = target_wy
                self.path.pop(0)
                if not self.path:
                    self.state = UnitState.IDLE
            else:
                self.x += (dx / dist) * step
                self.y += (dy / dist) * step


class Building:
    """Reprezentuje budynek w grze (Ratusz, Koszary, Dom)."""

    def __init__(self, x: int, y: int, building_type: str = BuildingType.TOWN_CENTER.value, width: int = 2, height: int = 2) -> None:
        self.x: int = x
        self.y: int = y
        self.building_type: str = building_type
        self.width: int = width
        self.height: int = height
        self.max_health: int = 500
        self.health: int = 500


class TileMap:
    """Reprezentuje siatkę kafelków świata gry."""

    def __init__(self, width: int, height: int, tile_size: int = 32) -> None:
        self.width: int = width
        self.height: int = height
        self.tile_size: int = tile_size
        self.tiles: List[List[int]] = [[0 for _ in range(height)] for _ in range(width)]

    def set_tile(self, x: int, y: int, tile_type: int) -> None:
        """Ustawia typ kafelka na podanych współrzędnych siatki."""
        if 0 <= x < self.width and 0 <= y < self.height:
            self.tiles[x][y] = tile_type