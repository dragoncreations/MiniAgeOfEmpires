import pygame
from src.game_camera import Camera
from src.entities import TileMap
from src.game_state import GameState
from src.enums import TileType, UnitType
from src.theme import (
    TILE_COLORS, UNIT_COLORS, BUILDING_COLORS, UI_COLORS,
    SELECTION_BOX_FILL, MINIMAP_SIZE, MINIMAP_MARGIN,
    UNIT_BASE_RADIUS, UNIT_MIN_RADIUS
)

class Renderer:
    """Odpowiedzialny wyłącznie za renderowanie graficzne świata i interfejsu."""

    def __init__(self, screen: pygame.Surface, tile_size: int) -> None:
        self.screen: pygame.Surface = screen
        self.tile_size: int = tile_size

    def render(self, camera: Camera, tile_map: TileMap, game_state: GameState, selection_rect: pygame.Rect | None = None) -> None:
        """Główna pętla renderująca."""
        self.screen.fill(UI_COLORS["background"])
        tile_w, tile_h = self.tile_size * 2, self.tile_size

        self._render_terrain(camera, tile_map, tile_w, tile_h)
        self._render_buildings(camera, game_state, tile_w, tile_h)
        self._render_units(camera, game_state, tile_w, tile_h)

        if selection_rect:
            self._render_selection_box(selection_rect)

        self._render_minimap(game_state, camera)
        pygame.display.flip()

    def _render_terrain(self, camera: Camera, tile_map: TileMap, tile_w: int, tile_h: int) -> None:
        """Rysowanie terenu mapy w izometrii."""
        for x in range(tile_map.width):
            for y in range(tile_map.height):
                tile_type = tile_map.tiles[x][y]
                color = TILE_COLORS.get(tile_type, UI_COLORS["fallback_tile"])

                iso_x = (x - y) * (tile_w / 2)
                iso_y = (x + y) * (tile_h / 2)

                sx = int((iso_x - camera.x) * camera.zoom)
                sy = int((iso_y - camera.y) * camera.zoom)

                points = [
                    (sx + tile_w // 2, sy),
                    (sx + tile_w, sy + tile_h // 2),
                    (sx + tile_w // 2, sy + tile_h),
                    (sx, sy + tile_h // 2)
                ]
                pygame.draw.polygon(self.screen, color, points)
                pygame.draw.polygon(self.screen, UI_COLORS["grid_outline"], points, 1)

    def _render_buildings(self, camera: Camera, game_state: GameState, tile_w: int, tile_h: int) -> None:
        """Rysowanie budynków w izometrii."""
        for b in game_state.buildings:
            iso_bx = (b.x - b.y) * (tile_w / 2)
            iso_by = (b.x + b.y) * (tile_h / 2)

            sx = int((iso_bx - camera.x) * camera.zoom) - tile_w // 2
            sy = int((iso_by - camera.y) * camera.zoom)

            points = [
                (sx + tile_w, sy),
                (sx + tile_w * 2, sy + tile_h),
                (sx + tile_w, sy + tile_h * 2),
                (sx, sy + tile_h)
            ]
            color = BUILDING_COLORS.get(b.building_type, UI_COLORS["fallback_tile"])
            pygame.draw.polygon(self.screen, color, points)
            pygame.draw.polygon(self.screen, UI_COLORS["building_border"], points, 2)

    def _render_units(self, camera: Camera, game_state: GameState, tile_w: int, tile_h: int) -> None:
        """Rysowanie jednostek z otoczkami selekcji."""
        for unit in game_state.units:
            iso_ux = (unit.x - unit.y) * (tile_w / 2)
            iso_uy = (unit.x + unit.y) * (tile_h / 2)

            ux = int((iso_ux - camera.x) * camera.zoom + tile_w // 2)
            uy = int((iso_uy - camera.y) * camera.zoom + tile_h // 2)
            radius = max(UNIT_MIN_RADIUS, int(UNIT_BASE_RADIUS * camera.zoom))

            u_color = UNIT_COLORS.get(unit.unit_type, UI_COLORS["fallback_tile"])
            pygame.draw.circle(self.screen, u_color, (ux, uy), radius)

            if unit.is_selected:
                pygame.draw.circle(self.screen, UI_COLORS["selection_ring"], (ux, uy), radius + 3, 2)
            else:
                pygame.draw.circle(self.screen, UI_COLORS["selection_border"], (ux, uy), radius, 1)

    def _render_selection_box(self, rect: pygame.Rect) -> None:
        """Rysowanie ramki zaznaczenia myszą."""
        if rect.width > 2 and rect.height > 2:
            box_surf = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
            box_surf.fill(SELECTION_BOX_FILL)
            self.screen.blit(box_surf, rect.topleft)
            pygame.draw.rect(self.screen, UI_COLORS["box_border"], rect, 1)

    def _render_minimap(self, game_state: GameState, camera: Camera) -> None:
        """Rysowanie izometrycznej minimapy AoE."""
        screen_w, screen_h = self.screen.get_size()
        mm_x = screen_w - MINIMAP_SIZE - MINIMAP_MARGIN
        mm_y = screen_h - MINIMAP_SIZE - MINIMAP_MARGIN

        mm_surface = pygame.Surface((MINIMAP_SIZE, MINIMAP_SIZE))
        mm_surface.fill(UI_COLORS["minimap_bg"])

        map_w, map_h = game_state.tile_map.width, game_state.tile_map.height

        def aoe_minimap_pos(gx: float, gy: float) -> tuple[int, int]:
            nx = (gx - gy + map_h) / (map_w + map_h) * MINIMAP_SIZE
            ny = (gx + gy) / (map_w + map_h) * (MINIMAP_SIZE / 2) + MINIMAP_SIZE * 0.15
            return int(nx), int(ny)

        for x in range(map_w):
            for y in range(map_h):
                px, py = aoe_minimap_pos(x, y)
                t_type = game_state.tile_map.tiles[x][y]
                if t_type == TileType.WATER.value:
                    color = UI_COLORS["minimap_water"]
                elif t_type == TileType.GOLD.value:
                    color = UI_COLORS["minimap_gold"]
                else:
                    color = UI_COLORS["minimap_grass"]
                pygame.draw.circle(mm_surface, color, (px, py), 1)

        for b in game_state.buildings:
            bx, by = aoe_minimap_pos(b.x, b.y)
            pygame.draw.rect(mm_surface, UI_COLORS["minimap_building"], (bx - 1, by - 1, 3, 3))

        for unit in game_state.units:
            ux, uy = aoe_minimap_pos(unit.x, unit.y)
            u_color = UNIT_COLORS.get(unit.unit_type, UI_COLORS["minimap_building"])
            pygame.draw.circle(mm_surface, u_color, (ux, uy), 1)

        sw, sh = camera.screen_width / camera.zoom, camera.screen_height / camera.zoom
        corners = [(camera.x, camera.y), (camera.x + sw, camera.y), (camera.x + sw, camera.y + sh), (camera.x, camera.y + sh)]
        mm_corners = []
        tile_w, tile_h = 64.0, 32.0
        for px, py in corners:
            gx = (px / (tile_w / 2) + py / (tile_h / 2)) / 2.0
            gy = (py / (tile_h / 2) - px / (tile_w / 2)) / 2.0
            mm_corners.append(aoe_minimap_pos(gx, gy))

        pygame.draw.polygon(mm_surface, UI_COLORS["minimap_viewport"], mm_corners, 1)
        self.screen.blit(mm_surface, (mm_x, mm_y))
        pygame.draw.rect(self.screen, UI_COLORS["minimap_border"], (mm_x, mm_y, MINIMAP_SIZE, MINIMAP_SIZE), 2)