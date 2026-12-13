import sys

import pygame

from src.config import MAP_HEIGHT, MAP_WIDTH, SCREEN_HEIGHT, SCREEN_WIDTH, TARGET_FPS, TILE_SIZE, WINDOW_TITLE
from src.enums import TileType
from src.game_camera import Camera
from src.game_state import GameState
from src.input_handler import InputHandler
from src.renderer import Renderer


def setup_demo_map(game_state: GameState) -> None:
    """Inicjalizacja demo złoża złota i rzeki na mapie."""
    game_state.tile_map.set_tile(5, 5, TileType.GOLD.value)
    game_state.tile_map.set_tile(5, 6, TileType.GOLD.value)
    for y in range(0, 10):
        game_state.tile_map.set_tile(7, y, TileType.WATER.value)


def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(WINDOW_TITLE)
    clock = pygame.time.Clock()

    camera = Camera(SCREEN_WIDTH, SCREEN_HEIGHT, TILE_SIZE, map_width=MAP_WIDTH, map_height=MAP_HEIGHT)

    # Inicjalizacja stanu gry z pliku mapy
    game_state = GameState("assets/map.json", TILE_SIZE)

    # Centrowanie kamery na pierwszej bazie
    if game_state.buildings:
        camera.center_on_building(game_state.buildings[0])

    renderer = Renderer(screen, TILE_SIZE)
    input_handler = InputHandler(TILE_SIZE)

    running = True
    while running:
        dt = clock.tick(TARGET_FPS) / 1000.0

        # 1. Obsługa zdarzeń
        running = input_handler.handle_events(screen, camera, game_state)
        input_handler.update_camera_movement(camera, SCREEN_WIDTH, SCREEN_HEIGHT, dt)

        # 2. Logika gry
        game_state.update(dt)

        # 3. Renderowanie
        sel_rect = input_handler.get_selection_rect()
        renderer.render(camera, game_state.tile_map, game_state, selection_rect=sel_rect)

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
