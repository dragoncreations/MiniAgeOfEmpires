from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from src.entities import Building


class Camera:
    """Klasa obsługująca kamerę 2D i transformacje widoku w izometrii."""

    def __init__(self, screen_width: int, screen_height: int, tile_size: int, map_width: int = 50, map_height: int = 50) -> None:
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.tile_size = tile_size
        self.map_width = map_width
        self.map_height = map_height
        self.x, self.y, self.zoom = 0.0, 0.0, 1.0

    def move(self, dx: float, dy: float) -> None:
        """Przesuwa kamerę, zatrzymując krańce mapy przy krawędziach okna."""
        new_x = self.x + dx
        new_y = self.y + dy

        tile_w = self.tile_size * 2
        tile_h = self.tile_size

        world_min_x = -self.map_height * (tile_w / 2.0) + (tile_w / 2.0)
        world_max_x = self.map_width * (tile_w / 2.0) + (tile_w / 2.0)
        world_min_y = 0.0
        world_max_y = (self.map_width + self.map_height) * (tile_h / 2.0)

        view_w = self.screen_width / self.zoom
        view_h = self.screen_height / self.zoom

        min_x = world_min_x
        max_x = world_max_x - view_w
        min_y = world_min_y
        max_y = world_max_y - view_h

        if min_x > max_x:
            min_x = max_x = (world_min_x + world_max_x - view_w) / 2.0
        if min_y > max_y:
            min_y = max_y = (world_min_y + world_max_y - view_h) / 2.0

        self.x = max(min_x, min(new_x, max_x))
        self.y = max(min_y, min(new_y, max_y))

    def center_on(self, world_x: float, world_y: float) -> None:
        self.x = world_x - self.screen_width / (2 * self.zoom)
        self.y = world_y - self.screen_height / (2 * self.zoom)
        self.move(0.0, 0.0)

    def center_on_building(self, building: "Building") -> None:
        tile_w, tile_h = self.tile_size * 2, self.tile_size
        iso_bx = (building.x - building.y) * (tile_w / 2) + tile_w / 2
        iso_by = (building.x + building.y) * (tile_h / 2) + tile_h / 2
        self.center_on(iso_bx, iso_by)

    def screen_to_iso(self, screen_x: float, screen_y: float, tile_width: int, tile_height: int) -> tuple[float, float]:
        wx = screen_x / self.zoom + self.x
        wy = screen_y / self.zoom + self.y
        tw2, th2 = tile_width / 2, tile_height / 2
        return (wx / tw2 + wy / th2) / 2.0, (wy / th2 - wx / tw2) / 2.0
