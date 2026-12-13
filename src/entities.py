from src.enums import UnitState


class Unit:
    """Reprezentuje jednostkę w grze."""

    def __init__(self, x: float, y: float, unit_type: str, speed: float = 3.0) -> None:
        self.x: float = x
        self.y: float = y
        self.target_x: float = x
        self.target_y: float = y
        self.unit_type: str = unit_type
        self.speed: float = speed
        self.state: UnitState = UnitState.IDLE
        self.path: list[tuple[float, float]] = []
        self.is_selected: bool = False
        self.health: int = 50

    def update(self, dt: float) -> None:
        if self.state == UnitState.MOVING:
            if not self.path:
                self.state = UnitState.IDLE
                return

            target_wx, target_wy = self.path[0]
            dx, dy = target_wx - self.x, target_wy - self.y
            dist = (dx**2 + dy**2) ** 0.5
            step = self.speed * dt

            if dist <= step:
                self.x, self.y = target_wx, target_wy
                self.path.pop(0)
                if not self.path:
                    self.state = UnitState.IDLE
            else:
                self.x += (dx / dist) * step
                self.y += (dy / dist) * step


class Building:
    """Reprezentuje budynek w grze."""

    def __init__(self, x: int, y: int, building_type: str, width: int = 2, height: int = 2) -> None:
        self.x, self.y = x, y
        self.building_type = building_type
        self.width, self.height = width, height
        self.health: int = 500


class TileMap:
    """Reprezentuje siatkę kafelków świata gry."""

    def __init__(self, width: int, height: int, tile_size: int = 32) -> None:
        self.width, self.height, self.tile_size = width, height, tile_size
        self.tiles: list[list[int]] = [[0 for _ in range(height)] for _ in range(width)]

    def set_tile(self, x: int, y: int, tile_type: int) -> None:
        if 0 <= x < self.width and 0 <= y < self.height:
            self.tiles[x][y] = tile_type
