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

    def render(self, camera: Camera, tile_map: TileMap, game_state: GameState, selection_rect: pygame.Rect | None = None) -> None:
        """Główna metoda renderująca świat gry, minimapę oraz ramkę zaznaczenia."""
        self.screen.fill((20, 20, 30))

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

        # --- KLASYCZNA KWADRATOWA MINIMAPA AOF ---
        mm_size = 150
        margin = 15
        screen_w, screen_h = self.screen.get_size()
        mm_x = screen_w - mm_size - margin
        mm_y = screen_h - mm_size - margin

        mm_surface = pygame.Surface((mm_size, mm_size))
        mm_surface.fill((20, 20, 25))  # Ciemne tło ramki

        map_w = game_state.tile_map.width
        map_h = game_state.tile_map.height

        def aoe_minimap_pos(gx: float, gy: float) -> tuple[int, int]:
            nx = (gx - gy + map_h) / (map_w + map_h) * mm_size
            ny = (gx + gy) / (map_w + map_h) * (mm_size / 2) + mm_size * 0.15
            return int(nx), int(ny)

        # 1. Rysowanie całego terenu (kafelki trawy i wody)
        for x in range(map_w):
            for y in range(map_h):
                px, py = aoe_minimap_pos(x, y)
                t_type = game_state.tile_map.tiles[x][y]

                if t_type == 1:
                    # Woda - odcień niebieskiego
                    color = (40, 90, 180)
                elif t_type == 2:
                    color = (218, 165, 32)   # Złoto
                else:
                    # Trawa / Ląd - klasyczny zielony odcień z AoE
                    color = (50, 110, 45)

                pygame.draw.circle(mm_surface, color, (px, py), 1)

        # 2. Budynki
        for b in game_state.buildings:
            bx, by = aoe_minimap_pos(b.x, b.y)
            pygame.draw.rect(mm_surface, (230, 180, 50), (bx - 1, by - 1, 3, 3))

        # 3. Jednostki
        for unit in game_state.units:
            ux, uy = aoe_minimap_pos(unit.x, unit.y)
            u_color = (255, 230, 50) if unit.unit_type == "worker" else (220, 40, 40)
            pygame.draw.circle(mm_surface, u_color, (ux, uy), 1)

        # 4. Ramka widoku kamery
        sw = camera.screen_width / camera.zoom
        sh = camera.screen_height / camera.zoom

        corners = [
            (camera.x, camera.y),
            (camera.x + sw, camera.y),
            (camera.x + sw, camera.y + sh),
            (camera.x, camera.y + sh)
        ]

        mm_corners = []
        tile_w = 64.0
        tile_h = 32.0
        for px, py in corners:
            gx = (px / (tile_w / 2) + py / (tile_h / 2)) / 2.0
            gy = (py / (tile_h / 2) - px / (tile_w / 2)) / 2.0
            mm_corners.append(aoe_minimap_pos(gx, gy))

        pygame.draw.polygon(mm_surface, (240, 240, 240), mm_corners, 1)

        self.screen.blit(mm_surface, (mm_x, mm_y))
        pygame.draw.rect(self.screen, (100, 100, 120), (mm_x, mm_y, mm_size, mm_size), 2)

        # Rysowanie ramki zaznaczenia myszą (Box Selection)
        if selection_rect and selection_rect.width > 2 and selection_rect.height > 2:
            selection_surface = pygame.Surface((selection_rect.width, selection_rect.height), pygame.SRCALPHA)
            selection_surface.fill((50, 200, 50, 40))  # Półprzezroczysta zieleń
            self.screen.blit(selection_surface, selection_rect.topleft)
            pygame.draw.rect(self.screen, (100, 255, 100), selection_rect, 1)  # Zielona obramówka

        pygame.display.flip()