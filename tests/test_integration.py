import os

import pygame
import pytest

# Tryb headless
os.environ["SDL_VIDEODRIVER"] = "dummy"

from src.enums import UnitState
from src.game_camera import Camera
from src.game_state import GameState
from src.input_handler import InputHandler
from src.renderer import Renderer


@pytest.fixture
def setup_game():
    pygame.init()
    screen = pygame.Surface((1024, 768))
    camera = Camera(1024, 768, 32, 50, 50)
    game_state = GameState("assets/map2.json", 32)
    renderer = Renderer(screen, 32)
    input_handler = InputHandler(32)
    yield screen, camera, game_state, renderer, input_handler
    pygame.quit()


def test_renderer_full_coverage(setup_game):
    _, camera, game_state, renderer, _ = setup_game
    rect = pygame.Rect(0, 0, 10, 10)

    # Renderujemy wszystko, w tym box selection
    renderer.render(camera, game_state.tile_map, game_state, selection_rect=rect, do_flip=False)


def test_input_handler_events(setup_game):
    screen, camera, game_state, _, input_handler = setup_game

    # 1. Test QUIT
    pygame.event.post(pygame.event.Event(pygame.QUIT))
    assert input_handler.handle_events(screen, camera, game_state) is False

    # 2. Test MOUSEBUTTONDOWN (Selekcja)
    ev_down = pygame.event.Event(pygame.MOUSEBUTTONDOWN, {"pos": (100, 100), "button": 1})
    input_handler._handle_mouse_down(ev_down, screen, camera, game_state)
    assert input_handler.is_dragging is True

    # 3. Test MOUSEMOTION (Drag)
    ev_motion = pygame.event.Event(pygame.MOUSEMOTION, {"pos": (150, 150)})
    input_handler._handle_mouse_motion(ev_motion, screen, camera, game_state)
    assert input_handler.current_mouse_x == 150

    # 4. Test MOUSEBUTTONUP (Selekcja końcowa)
    ev_up = pygame.event.Event(pygame.MOUSEBUTTONUP, {"pos": (150, 150), "button": 1})
    input_handler._handle_mouse_up(ev_up, camera, game_state)
    assert input_handler.is_dragging is False


def test_issue_move_order(setup_game):
    _, camera, game_state, _, input_handler = setup_game

    unit = game_state.units[0]
    unit.x, unit.y = 10.0, 10.0  # Ustawiamy jednostkę w bezpiecznym miejscu
    unit.is_selected = True

    # Cel blisko, na pewno dostępny (np. 11.0, 11.0)
    # 500, 500 w izometrii to może być daleko poza mapą 50x50
    input_handler._issue_move_order(11.0, 11.0, camera, game_state)

    assert unit.state == UnitState.MOVING
    assert len(unit.path) > 0


def test_camera_movement_input(setup_game):
    _, camera, _, _, input_handler = setup_game
    input_handler.update_camera_movement(camera, 1024, 768, 0.016)
    # Kamera powinna być w stanie spoczynku jeśli nie ma klawiszy
    assert camera.x == 0.0
