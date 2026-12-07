import pygame
from typing import Tuple, Dict
from src.game_camera import Camera
from src.entities import TileMap
from src.game_state import GameState

class Renderer:
    """Odpowiedzialny za całe renderowanie graficzne (brak logiki w renderze)."""

    def __init__(self, screen: pygame.Surface, tile_size: int) -> None:
        self.screen: pygame.Surface = screen
        self.tile_size: int = tile_size

        # Buforowane kolory dla grafiki początkowej
        self.tile_colors: Dict[int, Tuple[int, int, int]] = {
            0: (34, 139, 34),    # Trawa (Forest Green)
            1: (30, 144, 255),   # Woda (Dodger Blue)
            2: (218, 165, 32),   # Złoto (Goldenrod)
        }

    def render(self, camera: Camera, tile_map: TileMap, game_state: GameState) -> None:
        """Rysuje mapę, budynki oraz jednostki z uwzględnieniem kamery i początkowej grafiki."""
        self.screen.fill((25, 25, 25))  # Ciemne tło

        scaled_tile_size = int(self.tile_size * camera.zoom)
        min_x, max_x, min_y, max_y = camera.get_visible_tile_bounds(tile_map.width, tile_map.height)

        # 1. Renderowanie mapy (Początkowa grafika kafelków i obramowań)
        for x in range(min_x, max_x):
            for y in range(min_y, max_y):
                tile_type = tile_map.tiles[x][y]
                color = self.tile_colors.get(tile_type, (50, 50, 50))

                screen_x = int((x * self.tile_size - camera.x) * camera.zoom)
                screen_y = int((y * self.tile_size - camera.y) * camera.zoom)

                rect = pygame.Rect(screen_x, screen_y, scaled_tile_size, scaled_tile_size)
                pygame.draw.rect(self.screen, color, rect)
                # Wyraźniejsze obramowanie kafelka dla lepszej czytelności graficznej
                pygame.draw.rect(self.screen, (50, 50, 50), rect, 1)

        # 2. Renderowanie budynków (Estetyczna baza z ramką)
        for b in game_state.buildings:
            bx = int((b.x * self.tile_size - camera.x) * camera.zoom)
            by = int((b.y * self.tile_size - camera.y) * camera.zoom)
            b_rect = pygame.Rect(bx, by, scaled_tile_size * 2, scaled_tile_size * 2)
            pygame.draw.rect(self.screen, (139, 69, 19), b_rect)  # Saddle Brown
            pygame.draw.rect(self.screen, (200, 150, 50), b_rect, 2)  # Złota ramka budynku

        # 3. Renderowanie jednostek (Zróżnicowane kolory i obramowanie)
        for unit in game_state.units:
            ux = int((unit.x - camera.x) * camera.zoom)
            uy = int((unit.y - camera.y) * camera.zoom)
            radius = max(4, int(8 * camera.zoom))

            # Kolor zależny od typu jednostki
            u_color = (255, 255, 0) if unit.unit_type == "worker" else (255, 100, 100)
            pygame.draw.circle(self.screen, u_color, (ux, uy), radius)
            pygame.draw.circle(self.screen, (255, 255, 255), (ux, uy), radius, 1)  # Biała obwódka