import sys
import pygame
from src.game_camera import Camera
from src.game_state import GameState
from src.renderer import Renderer
from src.entities import UnitState
from src.pathfinding import find_path

def main() -> None:
    pygame.init()
    width, height = 1024, 768
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Mini Age of Empires - Grywalna wersja")
    clock = pygame.time.Clock()

    tile_size = 32
    camera = Camera(width, height, tile_size, map_width=50, map_height=50)

    # Inicjalizacja stanu gry i mapy 50x50
    game_state = GameState(50, 50, tile_size)

     # --- Centrowanie kamery na bazie (2, 2) ---
    base_building = game_state.buildings[0]
    tile_w = tile_size * 2
    tile_h = tile_size
    iso_bx = (base_building.x - base_building.y) * (tile_w / 2) + tile_w / 2
    iso_by = (base_building.x + base_building.y) * (tile_h / 2) + tile_h / 2

    camera.center_on(iso_bx, iso_by)
    # ------------------------------------------

    # Dodanie początkowych złóż na mapie
    game_state.tile_map.set_tile(5, 5, 2)
    game_state.tile_map.set_tile(5, 6, 2)

    # Dodanie rzeczki/wody (typ 1) blokującej przejście
    for y in range(0, 10):
        game_state.tile_map.set_tile(7, y, 1)

    renderer = Renderer(screen, tile_size)

    # Zmienne dla ramki zaznaczenia (Box Selection)
    is_dragging = False
    drag_start_x = 0
    drag_start_y = 0
    current_mouse_x = 0
    current_mouse_y = 0

    running = True
    while running:
        dt = clock.tick(60) / 1000.0  # Delta time w sekundach

        # 1. Obsługa zdarzeń wejścia
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos

                # Sprawdzenie czy kliknięto w minimapę
                mm_size = 150
                margin = 15
                screen_w, screen_h = screen.get_size()
                mm_x = screen_w - mm_size - margin
                mm_y = screen_h - mm_size - margin

                if mm_x <= mx <= mm_x + mm_size and mm_y <= my <= mm_y + mm_size and event.button == 1:
                    # Nawigacja po minimapie
                    fx = (mx - mm_x) / mm_size
                    fy = (my - mm_y) / mm_size
                    map_w, map_h = game_state.tile_map.width, game_state.tile_map.height
                    norm_y = (fy - 0.15) / 0.5
                    norm_x = fx
                    sum_wh = map_w + map_h
                    gx = (norm_x + norm_y - (map_h / sum_wh)) * sum_wh / 2.0
                    gy = (norm_y - norm_x + (map_h / sum_wh)) * sum_wh / 2.0
                    gx, gy = max(0.0, min(gx, float(map_w))), max(0.0, min(gy, float(map_h)))
                    target_px_x = (gx - gy) * (tile_size)
                    target_px_y = (gx + gy) * (tile_size / 2)
                    camera.center_on(target_px_x, target_px_y)
                else:
                    # Kliknięcie w pole gry
                    if event.button == 1:  # Lewy Przycisk Myszy - Start ramki zaznaczenia
                        is_dragging = True
                        drag_start_x, drag_start_y = mx, my
                        current_mouse_x, current_mouse_y = mx, my

                        keys_pressed = pygame.key.get_pressed()
                        has_modifier = keys_pressed[pygame.K_LSHIFT] or keys_pressed[pygame.K_RSHIFT] or keys_pressed[pygame.K_LCTRL] or keys_pressed[pygame.K_RCTRL]
                        if not has_modifier:
                            for unit in game_state.units:
                                unit.is_selected = False

                    elif event.button == 3:  # Prawy Przycisk Myszy - Rozkaz ruchu grupy
                        world_x, world_y = camera.screen_to_iso(mx, my, tile_size * 2, tile_size)
                        base_goal_x = int(round(world_x) - 1)
                        base_goal_y = int(round(world_y))

                        selected_units = [u for u in game_state.units if u.is_selected]
                        if selected_units:
                            # 1. Wykluczamy WSZYSTKIE zaznaczone jednostki z przeszkód startowych!
                            obstacles = game_state.get_obstacles(excluding_units=selected_units)

                            # Wektory formacji (unikalne kafelki wokół punktu docelowego)
                            offsets = [(0, 0), (1, 0), (0, 1), (-1, 0), (0, -1), (1, 1), (-1, 1), (1, -1), (-1, -1)]
                            assigned_goals: set[tuple[int, int]] = set()

                            for idx, unit in enumerate(selected_units):
                                start_x = int(round(unit.x))
                                start_y = int(round(unit.y))

                                # Szukamy wolnego i nieprzypisanego jeszcze kafelka dla tej jednostki
                                goal_x, goal_y = base_goal_x, base_goal_y
                                for ox, oy in offsets:
                                    gx = max(0, min(49, base_goal_x + ox))
                                    gy = max(0, min(49, base_goal_y + oy))
                                    if (gx, gy) not in obstacles and (gx, gy) not in assigned_goals:
                                        goal_x, goal_y = gx, gy
                                        break

                                assigned_goals.add((goal_x, goal_y))

                                raw_path = find_path(start_x, start_y, goal_x, goal_y, game_state.tile_map.width, game_state.tile_map.height, obstacles)

                                if raw_path:
                                    unit.path = [(float(px), float(py)) for px, py in raw_path]
                                    unit.target_x = float(goal_x)
                                    unit.target_y = float(goal_y)
                                    unit.state = UnitState.MOVING

            elif event.type == pygame.MOUSEMOTION:
                mx, my = event.pos
                mm_size = 150
                margin = 15
                screen_w, screen_h = screen.get_size()
                mm_x = screen_w - mm_size - margin
                mm_y = screen_h - mm_size - margin

                # Przeciąganie po minimapie
                if pygame.mouse.get_pressed()[0] and mm_x <= mx <= mm_x + mm_size and mm_y <= my <= mm_y + mm_size:
                    fx = (mx - mm_x) / mm_size
                    fy = (my - mm_y) / mm_size
                    map_w, map_h = game_state.tile_map.width, game_state.tile_map.height
                    norm_y = (fy - 0.15) / 0.5
                    norm_x = fx
                    sum_wh = map_w + map_h
                    gx = (norm_x + norm_y - (map_h / sum_wh)) * sum_wh / 2.0
                    gy = (norm_y - norm_x + (map_h / sum_wh)) * sum_wh / 2.0
                    gx, gy = max(0.0, min(gx, float(map_w))), max(0.0, min(gy, float(map_h)))
                    target_px_x = (gx - gy) * (tile_size)
                    target_px_y = (gx + gy) * (tile_size / 2)
                    camera.center_on(target_px_x, target_px_y)
                elif is_dragging:
                    current_mouse_x, current_mouse_y = mx, my

            elif event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1 and is_dragging:
                    is_dragging = False
                    end_x, end_y = event.pos

                    rect_x = min(drag_start_x, end_x)
                    rect_y = min(drag_start_y, end_y)
                    rect_w = abs(end_x - drag_start_x)
                    rect_h = abs(end_y - drag_start_y)

                    keys_pressed = pygame.key.get_pressed()
                    has_modifier = keys_pressed[pygame.K_LSHIFT] or keys_pressed[pygame.K_RSHIFT] or keys_pressed[pygame.K_LCTRL] or keys_pressed[pygame.K_RCTRL]

                    if rect_w < 5 and rect_h < 5:  # Pojedyncze kliknięcie
                        clicked_unit = None
                        for unit in game_state.units:
                            iso_ux = (unit.x - unit.y) * (tile_size * 2 / 2)
                            iso_uy = (unit.x + unit.y) * (tile_size / 2)
                            ux = int((iso_ux - camera.x) * camera.zoom + tile_size)
                            uy = int((iso_uy - camera.y) * camera.zoom + tile_size // 2)
                            if ((end_x - ux) ** 2 + (end_y - uy) ** 2) ** 0.5 <= 15 * camera.zoom:
                                clicked_unit = unit
                                break

                        if clicked_unit:
                            if has_modifier:
                                # Ctrl / Shift przełącza selekcję
                                clicked_unit.is_selected = not clicked_unit.is_selected
                            else:
                                for u in game_state.units:
                                    u.is_selected = False
                                clicked_unit.is_selected = True
                        elif not has_modifier:
                            for u in game_state.units:
                                u.is_selected = False

                    else:  # Zaznaczanie prostokątem wielu jednostek
                        selection_rect = pygame.Rect(rect_x, rect_y, rect_w, rect_h)
                        for unit in game_state.units:
                            iso_ux = (unit.x - unit.y) * (tile_size * 2 / 2)
                            iso_uy = (unit.x + unit.y) * (tile_size / 2)
                            ux = int((iso_ux - camera.x) * camera.zoom + tile_size)
                            uy = int((iso_uy - camera.y) * camera.zoom + tile_size // 2)

                            if selection_rect.collidepoint(ux, uy):
                                unit.is_selected = True

        # Sterowanie kamerą (WSAD, strzałki lub krawędzie ekranu myszą)
        keys = pygame.key.get_pressed()
        cam_speed = 400.0 * dt

        # Sterowanie klawiaturą
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            camera.move(-cam_speed, 0)
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            camera.move(cam_speed, 0)
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            camera.move(0, -cam_speed)
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            camera.move(0, cam_speed)

        # Sterowanie krawędziami ekranu myszą (Edge Scrolling)
        edge_margin = 20  # Liczba pikseli od krawędzi ekranu
        mouse_x, mouse_y = pygame.mouse.get_pos()

        # Ignorujemy pozycję (0, 0) na start, jeśli kursor nie został fizycznie poruszony
        if not (mouse_x == 0 and mouse_y == 0):
            if mouse_x < edge_margin:
                camera.move(-cam_speed, 0)
            elif mouse_x > width - edge_margin:
                camera.move(cam_speed, 0)
            if mouse_y < edge_margin:
                camera.move(0, -cam_speed)
            elif mouse_y > height - edge_margin:
                camera.move(0, cam_speed)

        # 2. Aktualizacja stanu gry
        game_state.update(dt)

        # 3. Renderowanie grafiki
        sel_rect = None
        if is_dragging:
            rx = min(drag_start_x, current_mouse_x)
            ry = min(drag_start_y, current_mouse_y)
            rw = abs(current_mouse_x - drag_start_x)
            rh = abs(current_mouse_y - drag_start_y)
            sel_rect = pygame.Rect(rx, ry, rw, rh)

        renderer.render(camera, game_state.tile_map, game_state, selection_rect=sel_rect)
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()