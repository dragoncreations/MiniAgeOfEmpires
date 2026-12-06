from typing import Tuple

class Camera:
    """Klasa obsługująca przesuwanie i zoomowanie kamery oraz obliczanie widocznych kafelków."""

    def __init__(self, width: int, height: int, tile_size: int) -> None:
        self.width: int = width
        self.height: int = height
        self.tile_size: int = tile_size
        self.x: float = 0.0
        self.y: float = 0.0
        self.zoom: float = 1.0

    def move(self, dx: float, dy: float) -> None:
        """Przesuwa kamerę o zadany wektor z uwzględnieniem zoomu."""
        self.x += dx / self.zoom
        self.y += dy / self.zoom

    def get_visible_tile_bounds(self, map_width: int, map_height: int) -> Tuple[int, int, int, int]:
        """Zwraca zakres widocznych kafelków (min_x, max_x, min_y, max_y) pod camera culling."""
        scaled_tile_size = int(self.tile_size * self.zoom)
        if scaled_tile_size <= 0:
            return 0, 0, 0, 0

        min_x = max(0, int(self.x // self.tile_size))
        max_x = min(map_width, int((self.x + self.width / self.zoom) // self.tile_size) + 2)
        min_y = max(0, int(self.y // self.tile_size))
        max_y = min(map_height, int((self.y + self.height / self.zoom) // self.tile_size) + 2)

        return min_x, max_x, min_y, max_y