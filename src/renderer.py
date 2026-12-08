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
        """Rysuje mapę w rzucie izometrycznym."""
        self.screen.fill((25, 25, 25))  # Ciemne tło

        tile_w = self.tile_size * 2
        tile_h = self.tile_size

        # 1. Renderowanie kafelków jako romby izometryczne
        for x in range(tile_map.width):
            for y in range(tile_map.height):
                tile_type = tile_map.tiles[x][y]
                color = self.tile_colors.get(tile_type, (50, 50, 50))

                # Transformacja izometryczna na ekran
                iso_x = (x - y) * (tile_w / 2)
                iso_y = (x + y) * (tile_h / 2)

                screen_x = int((iso_x - camera.x) * camera.zoom)
                screen_y = int((iso_y - camera.y) * camera.zoom)

                # Definicja 4 wierzchołków rombu
                points = [
                    (screen_x + tile_w // 2, screen_y),
                    (screen_x + tile_w, screen_y + tile_h // 2),
                    (screen_x + tile_w // 2, screen_y + tile_h),
                    (screen_x, screen_y + tile_h // 2)
                ]

                pygame.draw.polygon(self.screen, color, points)
                pygame.draw.polygon(self.screen, (60, 60, 60), points, 1)  # Obramowanie rombu

        # 2. Renderowanie budynków w izometrii (idealnie wycentrowane 2x2 kafelki)
        for b in game_state.buildings:
            iso_bx = (b.x - b.y) * (tile_w / 2)
            iso_by = (b.x + b.y) * (tile_h / 2)

            # Przesunięcie o -tile_w // 2 koryguje to "pół pola" przesunięcia
            screen_x = int((iso_bx - camera.x) * camera.zoom) - tile_w // 2
            screen_y = int((iso_by - camera.y) * camera.zoom)

            points = [
                (screen_x + tile_w, screen_y),                     # Góra
                (screen_x + tile_w * 2, screen_y + tile_h),        # Prawa
                (screen_x + tile_w, screen_y + tile_h * 2),        # Dół
                (screen_x, screen_y + tile_h)                      # Lewa
            ]

            pygame.draw.polygon(self.screen, (139, 69, 19), points)  # Saddle Brown
            pygame.draw.polygon(self.screen, (200, 150, 50), points, 2)  # Złota ramka

        # 3. Renderowanie jednostek w izometrii (wyśrodkowane na rombie)
        for unit in game_state.units:
            iso_ux = (unit.x - unit.y) * (tile_w / 2)
            iso_uy = (unit.x + unit.y) * (tile_h / 2)

            # Dodajemy przesunięcie o połowę szerokości i wysokości rombu, aby trafić w środek
            ux = int((iso_ux - camera.x) * camera.zoom + tile_w // 2)
            uy = int((iso_uy - camera.y) * camera.zoom + tile_h // 2)
            radius = max(4, int(8 * camera.zoom))

            u_color = (255, 255, 0) if unit.unit_type == "worker" else (255, 100, 100)
            pygame.draw.circle(self.screen, u_color, (ux, uy), radius)

            # Jeśli jednostka jest zaznaczona, rysujemy zieloną obwódkę
            if unit.is_selected:
                pygame.draw.circle(self.screen, (0, 255, 0), (ux, uy), radius + 3, 2)
            else:
                pygame.draw.circle(self.screen, (255, 255, 255), (ux, uy), radius, 1)