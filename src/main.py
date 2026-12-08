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

    running = True
    while running:
        dt = clock.tick(60) / 1000.0  # Delta time w sekundach

        # 1. Obsługa zdarzeń wejścia
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            # Kliknięcie lub przeciąganie myszą po minimapie
            elif event.type in (pygame.MOUSEBUTTONDOWN, pygame.MOUSEMOTION):
                if event.type == pygame.MOUSEBUTTONDOWN and event.button != 1:
                    continue
                if event.type == pygame.MOUSEMOTION and not pygame.mouse.get_pressed()[0]:
                    continue

                mouse_x, mouse_y = pygame.mouse.get_pos()

                mm_size = 150
                margin = 15
                screen_w, screen_h = screen.get_size()
                mm_x = screen_w - mm_size - margin
                mm_y = screen_h - mm_size - margin

                if mm_x <= mouse_x <= mm_x + mm_size and mm_y <= mouse_y <= mm_y + mm_size:
                    # Pozycja kliknięcia wewnątrz minimapy (0 do 1)
                    fx = (mouse_x - mm_x) / mm_size
                    fy = (mouse_y - mm_y) / mm_size

                    map_w = game_state.tile_map.width
                    map_h = game_state.tile_map.height

                    # Odwrócenie wzoru aoe_minimap_pos:
                    # nx = (gx - gy + map_h) / (map_w + map_h) -> fx
                    # ny = (gx + gy) / (map_w + map_h) * 0.5 + 0.15 -> fy

                    norm_y = (fy - 0.15) / 0.5
                    norm_x = fx

                    sum_wh = map_w + map_h
                    gx = (norm_x + norm_y - (map_h / sum_wh)) * sum_wh / 2.0
                    gy = (norm_y - norm_x + (map_h / sum_wh)) * sum_wh / 2.0

                    gx = max(0.0, min(gx, float(map_w)))
                    gy = max(0.0, min(gy, float(map_h)))

                    # Przeliczenie na piksele świata izometrycznego
                    tile_w = 64.0
                    tile_h = 32.0
                    target_px_x = (gx - gy) * (tile_w / 2)
                    target_px_y = (gx + gy) * (tile_h / 2)

                    # Wycentrowanie kamery w tym punkcie (z uwzględnieniem granic mapy w camera.center_on)
                    camera.center_on(target_px_x, target_px_y)
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                if event.button == 1:  # Lewy przycisk myszy - selekcja jednostki
                    # Sprawdzamy, czy kliknięto blisko którejś jednostki na ekranie
                    selected_any = False
                    for unit in game_state.units:
                        iso_ux = (unit.x - unit.y) * (tile_size * 2 / 2)
                        iso_uy = (unit.x + unit.y) * (tile_size / 2)
                        ux = int((iso_ux - camera.x) * camera.zoom + tile_size)
                        uy = int((iso_uy - camera.y) * camera.zoom + tile_size // 2)

                        dist = ((mx - ux) ** 2 + (my - uy) ** 2) ** 0.5
                        if dist <= 15 * camera.zoom:
                            unit.is_selected = True
                            selected_any = True
                        else:
                            unit.is_selected = False  # Pojedynczy wybór

                elif event.button == 3:  # Prawy przycisk myszy - ruch zaznaczonych jednostek
                    mx, my = event.pos
                    world_x, world_y = camera.screen_to_iso(mx, my, tile_size * 2, tile_size)

                    goal_x = int(round(world_x) - 1)
                    goal_y = int(round(world_y))
                    goal_x = max(0, min(49, goal_x))
                    goal_y = max(0, min(49, goal_y))

                    for unit in game_state.units:
                        if unit.is_selected:
                            start_x = int(round(unit.x))
                            start_y = int(round(unit.y))
                            obstacles = game_state.get_obstacles(excluding_unit=unit)
                            raw_path = find_path(start_x, start_y, goal_x, goal_y, game_state.tile_map.width, game_state.tile_map.height, obstacles)

                            if raw_path:
                                unit.path = [(float(px), float(py)) for px, py in raw_path]
                                unit.target_x = float(goal_x)
                                unit.target_y = float(goal_y)
                                unit.state = UnitState.MOVING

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
        renderer.render(camera, game_state.tile_map, game_state)
        pygame.display.flip()

    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()