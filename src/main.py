import sys
import pygame
from src.game_camera import Camera
from src.game_state import GameState
from src.renderer import Renderer
from src.entities import UnitState

def main() -> None:
    pygame.init()
    width, height = 1024, 768
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Mini Age of Empires - Grywalna wersja")
    clock = pygame.time.Clock()

    tile_size = 32
    camera = Camera(width, height, tile_size)

    # Inicjalizacja stanu gry i mapy 50x50
    game_state = GameState(50, 50, tile_size)

    # Dodanie początkowych złóż na mapie
    game_state.tile_map.set_tile(5, 5, 2)
    game_state.tile_map.set_tile(5, 6, 2)

    renderer = Renderer(screen, tile_size)

    running = True
    while running:
        dt = clock.tick(60) / 1000.0  # Delta time w sekundach

        # 1. Obsługa zdarzeń wejścia
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Lewy przycisk myszy
                    mx, my = event.pos
                    world_x, world_y = camera.screen_to_iso(mx, my, tile_size * 2, tile_size)

                    # Korekta przesunięcia o 1 wiersz
                    world_x = round(world_x) - 1
                    world_y = round(world_y)

                    world_x = max(0.0, min(49.0, world_x))
                    world_y = max(0.0, min(49.0, world_y))

                    if game_state.units:
                        game_state.units[0].target_x = world_x
                        game_state.units[0].target_y = world_y
                        game_state.units[0].state = UnitState.MOVING

        # Sterowanie kamerą (WSAD lub strzałki)
        keys = pygame.key.get_pressed()
        cam_speed = 300.0 * dt
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            camera.move(-cam_speed, 0)
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            camera.move(cam_speed, 0)
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            camera.move(0, -cam_speed)
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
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