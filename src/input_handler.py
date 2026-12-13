import pygame
from typing import Optional
from src.game_camera import Camera
from src.game_state import GameState
from src.pathfinding import find_path
from src.enums import UnitState

class InputHandler:
    """Odpowiedzialny wyłącznie za przetwarzanie wejścia od gracza (mysz, klawiatura, minimapa)."""

    def __init__(self, tile_size: int) -> None:
        self.tile_size: int = tile_size
        self.is_dragging: bool = False
        self.drag_start_x: int = 0
        self.drag_start_y: int = 0
        self.current_mouse_x: int = 0
        self.current_mouse_y: int = 0

    def handle_events(self, screen: pygame.Surface, camera: Camera, game_state: GameState) -> bool:
        """Przetwarza pętlę zdarzeń Pygame. Zwraca False, jeśli gracz chce zamknąć grę."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                self._handle_mouse_down(event, screen, camera, game_state)

            elif event.type == pygame.MOUSEMOTION:
                self._handle_mouse_motion(event, screen, camera, game_state)

            elif event.type == pygame.MOUSEBUTTONUP:
                self._handle_mouse_up(event, camera, game_state)

        return True

    def update_camera_movement(self, camera: Camera, width: int, height: int, dt: float) -> None:
        """Przetwarza edge scrolling i klawisze sterowania kamerą."""
        keys = pygame.key.get_pressed()
        cam_speed = 400.0 * dt

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            camera.move(-cam_speed, 0)
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            camera.move(cam_speed, 0)
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            camera.move(0, -cam_speed)
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            camera.move(0, cam_speed)

        # Edge scrolling
        edge_margin = 20
        mouse_x, mouse_y = pygame.mouse.get_pos()
        if not (mouse_x == 0 and mouse_y == 0):
            if mouse_x < edge_margin:
                camera.move(-cam_speed, 0)
            elif mouse_x > width - edge_margin:
                camera.move(cam_speed, 0)
            if mouse_y < edge_margin:
                camera.move(0, -cam_speed)
            elif mouse_y > height - edge_margin:
                camera.move(0, cam_speed)

    def get_selection_rect(self) -> Optional[pygame.Rect]:
        """Zwraca aktualny prostokąt zaznaczania myszą (jeśli gracz przeciąga mysz)."""
        if self.is_dragging:
            rx = min(self.drag_start_x, self.current_mouse_x)
            ry = min(self.drag_start_y, self.current_mouse_y)
            rw = abs(self.current_mouse_x - self.drag_start_x)
            rh = abs(self.current_mouse_y - self.drag_start_y)
            return pygame.Rect(rx, ry, rw, rh)
        return None

    def _is_minimap_click(self, mx: int, my: int, screen: pygame.Surface) -> bool:
        """Sprawdza, czy kliknięto w obszar minimapy."""
        mm_size, margin = 150, 15
        screen_w, screen_h = screen.get_size()
        mm_x, mm_y = screen_w - mm_size - margin, screen_h - mm_size - margin
        return mm_x <= mx <= mm_x + mm_size and mm_y <= my <= mm_y + mm_size

    def _interact_minimap(self, mx: int, my: int, screen: pygame.Surface, camera: Camera, game_state: GameState) -> None:
        """Centruje kamerę na podstawie kliknięcia na minimapie."""
        mm_size, margin = 150, 15
        screen_w, screen_h = screen.get_size()
        mm_x, mm_y = screen_w - mm_size - margin, screen_h - mm_size - margin

        fx = (mx - mm_x) / mm_size
        fy = (my - mm_y) / mm_size
        map_w, map_h = game_state.tile_map.width, game_state.tile_map.height
        norm_y = (fy - 0.15) / 0.5
        norm_x = fx
        sum_wh = map_w + map_h
        gx = (norm_x + norm_y - (map_h / sum_wh)) * sum_wh / 2.0
        gy = (norm_y - norm_x + (map_h / sum_wh)) * sum_wh / 2.0
        gx, gy = max(0.0, min(gx, float(map_w))), max(0.0, min(gy, float(map_h)))
        target_px_x = (gx - gy) * (self.tile_size)
        target_px_y = (gx + gy) * (self.tile_size / 2)
        camera.center_on(target_px_x, target_px_y)

    def _handle_mouse_down(self, event: pygame.event.Event, screen: pygame.Surface, camera: Camera, game_state: GameState) -> None:
        mx, my = event.pos
        if self._is_minimap_click(mx, my, screen) and event.button == 1:
            self._interact_minimap(mx, my, screen, camera, game_state)
        else:
            if event.button == 1:
                self.is_dragging = True
                self.drag_start_x, self.drag_start_y = mx, my
                self.current_mouse_x, self.current_mouse_y = mx, my

                keys = pygame.key.get_pressed()
                if not (keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT] or keys[pygame.K_LCTRL] or keys[pygame.K_RCTRL]):
                    for unit in game_state.units:
                        unit.is_selected = False

            elif event.button == 3:
                self._issue_move_order(mx, my, camera, game_state)

    def _handle_mouse_motion(self, event: pygame.event.Event, screen: pygame.Surface, camera: Camera, game_state: GameState) -> None:
        mx, my = event.pos
        if pygame.mouse.get_pressed()[0] and self._is_minimap_click(mx, my, screen):
            self._interact_minimap(mx, my, screen, camera, game_state)
        elif self.is_dragging:
            self.current_mouse_x, self.current_mouse_y = mx, my

    def _handle_mouse_up(self, event: pygame.event.Event, camera: Camera, game_state: GameState) -> None:
        if event.button == 1 and self.is_dragging:
            end_x, end_y = event.pos
            # Pobieramy prostokąt przed wyłączeniem flagi is_dragging
            rect = self.get_selection_rect() or pygame.Rect(end_x, end_y, 0, 0)
            self.is_dragging = False

            keys = pygame.key.get_pressed()
            has_mod = keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT] or keys[pygame.K_LCTRL] or keys[pygame.K_RCTRL]

            if abs(end_x - self.drag_start_x) < 5 and abs(end_y - self.drag_start_y) < 5:
                # Kliknięcie pojedyncze
                clicked = None
                for unit in game_state.units:
                    iso_ux = (unit.x - unit.y) * (self.tile_size * 2 / 2)
                    iso_uy = (unit.x + unit.y) * (self.tile_size / 2)
                    ux = int((iso_ux - camera.x) * camera.zoom + self.tile_size)
                    uy = int((iso_uy - camera.y) * camera.zoom + self.tile_size // 2)
                    if ((end_x - ux) ** 2 + (end_y - uy) ** 2) ** 0.5 <= 15 * camera.zoom:
                        clicked = unit
                        break

                if clicked:
                    if has_mod:
                        clicked.is_selected = not clicked.is_selected
                    else:
                        for u in game_state.units:
                            u.is_selected = False
                        clicked.is_selected = True
                elif not has_mod:
                    for u in game_state.units:
                        u.is_selected = False
            else:
                # Zaznaczanie prostokątem (Box Selection)
                for unit in game_state.units:
                    iso_ux = (unit.x - unit.y) * (self.tile_size * 2 / 2)
                    iso_uy = (unit.x + unit.y) * (self.tile_size / 2)
                    ux = int((iso_ux - camera.x) * camera.zoom + self.tile_size)
                    uy = int((iso_uy - camera.y) * camera.zoom + self.tile_size // 2)
                    if rect.collidepoint(ux, uy):
                        unit.is_selected = True

    def _issue_move_order(self, mx: int, my: int, camera: Camera, game_state: GameState) -> None:
        """Kieruje zaznaczone jednostki do celu z formacją i omijaniem przeszkód."""
        world_x, world_y = camera.screen_to_iso(mx, my, self.tile_size * 2, self.tile_size)
        base_goal_x, base_goal_y = int(round(world_x) - 1), int(round(world_y))

        selected_units = [u for u in game_state.units if u.is_selected]
        if not selected_units:
            return

        obstacles = game_state.get_obstacles(excluding_units=selected_units)
        offsets = [(0, 0), (1, 0), (0, 1), (-1, 0), (0, -1), (1, 1), (-1, 1), (1, -1), (-1, -1)]
        assigned: set[tuple[int, int]] = set()

        for idx, unit in enumerate(selected_units):
            start_x, start_y = int(round(unit.x)), int(round(unit.y))
            goal_x, goal_y = base_goal_x, base_goal_y

            for ox, oy in offsets:
                gx = max(0, min(49, base_goal_x + ox))
                gy = max(0, min(49, base_goal_y + oy))
                if (gx, gy) not in obstacles and (gx, gy) not in assigned:
                    goal_x, goal_y = gx, gy
                    break

            assigned.add((goal_x, goal_y))
            raw_path = find_path(start_x, start_y, goal_x, goal_y, game_state.tile_map.width, game_state.tile_map.height, obstacles)

            if raw_path:
                unit.path = [(float(px), float(py)) for px, py in raw_path]
                unit.target_x = float(goal_x)
                unit.target_y = float(goal_y)
                unit.state = UnitState.MOVING