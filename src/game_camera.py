from typing import Tuple, TYPE_CHECKING

if TYPE_CHECKING:
    from src.entities import Building

class Camera:
    """Klasa obsługująca kamerę 2D i transformacje widoku w izometrii."""
    def __init__(self, screen_width: int, screen_height: int, tile_size: int, map_width: int = 50, map_height: int = 50) -> None:
        self.screen_width: int = screen_width
        self.screen_height: int = screen_height
        self.tile_size: int = tile_size
        self.map_width: int = map_width
        self.map_height: int = map_height
        self.x: float = 0.0
        self.y: float = 0.0
        self.zoom: float = 1.0

    def move(self, dx: float, dy: float) -> None:
        """Przesuwa kamerę z idealnym zbalansowaniem lewego i prawego rogu mapy."""
        self.x += dx
        self.y += dy

        tile_w = self.tile_size * 2
        tile_h = self.tile_size

        # Dokładne granice uwzględniające specyfikę izometrycznego diamentu
        left_limit = -self.map_height * (tile_w / 2) + (tile_w / 2)
        right_limit = self.map_width * (tile_w / 2) - (tile_w / 2)

        top_limit = 0.0
        bottom_limit = (self.map_width + self.map_height) * (tile_h / 2)

        # Ograniczenia pozycji kamery
        self.x = max(left_limit, min(self.x, right_limit - self.screen_width / self.zoom + tile_w))
        self.y = max(top_limit, min(self.y, bottom_limit - self.screen_height / self.zoom))

    def center_on(self, world_x: float, world_y: float) -> None:
        """Centruje kamerę na podanych współrzędnych świata z zachowaniem granic."""
        self.x = world_x - self.screen_width / (2 * self.zoom)
        self.y = world_y - self.screen_height / (2 * self.zoom)
        self.move(0.0, 0.0)  # Wymusza zastosowanie granic min/max

    def center_on_building(self, building: 'Building') -> None:
        """Centruje widok kamery bezpośrednio na wybranym budynku."""
        tile_w = self.tile_size * 2
        tile_h = self.tile_size
        iso_bx = (building.x - building.y) * (tile_w / 2) + tile_w / 2
        iso_by = (building.x + building.y) * (tile_h / 2) + tile_h / 2
        self.center_on(iso_bx, iso_by)

    def get_visible_tile_bounds(self, map_width: int, map_height: int) -> tuple[int, int, int, int]:
        """Zwraca zakres widocznych kafelków (culling) dla optymalizacji renderowania."""
        # Używamy self.screen_width, self.screen_height oraz self.tile_size
        tw = self.tile_size * 2
        th = self.tile_size

        # Przybliżony bounding box w przestrzeni siatki
        start_x = max(0, int((self.x / (tw / 2) + self.y / (th / 2)) / 2) - 5)
        end_x = min(map_width, start_x + int(self.screen_width / (tw * self.zoom) * 2) + 10)

        start_y = max(0, int((self.y / (th / 2) - (self.x + self.screen_width / self.zoom) / (tw / 2)) / 2) - 5)
        end_y = min(map_height, start_y + int(self.screen_height / (th * self.zoom) * 2) + 10)

        return start_x, end_x, start_y, end_y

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