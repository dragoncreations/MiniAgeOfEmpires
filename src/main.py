import argparse
import sys

import pygame

from src.config import SCREEN_HEIGHT, SCREEN_WIDTH, TARGET_FPS, TILE_SIZE, WINDOW_TITLE
from src.game_camera import Camera
from src.game_state import GameState
from src.input_handler import InputHandler
from src.renderer import Renderer


def main() -> None:
    # Parsowanie argumentów linii komend
    parser = argparse.ArgumentParser(description="Mini Age of Empires")
    parser.add_argument("--map", type=str, required=True, help="Ścieżka do pliku mapy JSON")
    args = parser.parse_args()

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption(WINDOW_TITLE)
    clock = pygame.time.Clock()

    # 1. Najpierw ładujemy stan gry (plik zawiera wymiary mapy)
    game_state = GameState(args.map, TILE_SIZE)

    # 2. Inicjalizujemy kamerę wymiarami wczytanej mapy
    camera = Camera(SCREEN_WIDTH, SCREEN_HEIGHT, TILE_SIZE, map_width=game_state.tile_map.width, map_height=game_state.tile_map.height)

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
