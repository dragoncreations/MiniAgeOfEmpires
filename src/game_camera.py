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

    def screen_to_iso(self, screen_x: float, screen_y: float, tile_width: int, tile_height: int) -> Tuple[float, float]:
        """Dokładne wyznaczenie kafelka na podstawie pozycji ekranowej myszy."""
        # 1. Przejście do współrzędnych świata uwzględniających kamerę i zoom
        wx = screen_x / self.zoom + self.x
        wy = screen_y / self.zoom + self.y

        # 2. Odwrócenie układu izometrycznego 2:1
        # Skoro iso_x = (x - y) * (tw/2) i iso_y = (x + y) * (th/2)
        tw2 = tile_width / 2
        th2 = tile_height / 2

        gx = (wx / tw2 + wy / th2) / 2
        gy = (wy / th2 - wx / tw2) / 2

        return float(gx), float(gy)