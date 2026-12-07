import pygame
from src.entities import Unit, UnitState, Building, TileMap
from src.game_state import GameState
from src.game_camera import Camera
from src.renderer import Renderer

def test_stage_1_and_2_entities_and_tilemap() -> None:
    """Testuje podstawowe elementy gry (Etap 2): Unit, Building, TileMap."""
    unit = Unit(10.0, 20.0, "worker")
    assert unit.x == 10.0
    assert unit.y == 20.0
    assert unit.health == 100

    building = Building(2, 3, "base")
    assert building.x == 2
    assert building.y == 3
    assert building.health == 500

    tile_map = TileMap(10, 10, 32)
    assert tile_map.width == 10
    assert tile_map.tiles[0][0] == 0
    tile_map.set_tile(5, 5, 2)
    assert tile_map.tiles[5][5] == 2

def test_stage_3_game_state() -> None:
    """Testuje klasę GameState (Etap 3): zasoby i kolekcje początkowe."""
    game = GameState(50, 50, 32)
    assert game.gold == 250
    assert game.energy == 50
    assert len(game.units) == 2
    assert len(game.buildings) == 1

def test_stage_4_unit_logic_and_resources() -> None:
    """Testuje logikę jednostek (Etap 4): maszynę stanów, ruch dt i ograniczenia zasobów."""
    unit = Unit(0.0, 0.0, "worker")
    assert unit.state == UnitState.IDLE

    unit.target_x = 50.0
    unit.target_y = 0.0
    unit.state = UnitState.MOVING

    # Symulacja ruchu (prędkość 100 px/s * 0.5 s = 50 px)
    unit.update(0.5)
    assert unit.x == 50.0
    assert unit.state == UnitState.IDLE

    game = GameState(50, 50, 32)
    assert game.can_order_attack() is True
    game.gold = 5
    assert game.can_order_attack() is False

def test_stage_5_camera() -> None:
    """Testuje klasę Camera (Etap 5): przesuwanie i widoczny zakres kafelków."""
    camera = Camera(800, 600, 32)
    assert camera.x == 0.0
    assert camera.y == 0.0
    assert camera.zoom == 1.0

    camera.move(100.0, 100.0)
    assert camera.x > 0.0

    min_x, max_x, min_y, max_y = camera.get_visible_tile_bounds(100, 100)
    assert min_x >= 0
    assert max_x > min_x
    assert min_y >= 0
    assert max_y > min_y

def test_stage_6_renderer_and_multiple_units() -> None:
    """Testuje stan wielu jednostek i obecność budynku (Etap 6)."""
    game = GameState(50, 50, 32)

    # Sprawdzenie budynków
    assert len(game.buildings) == 1
    assert game.buildings[0].building_type == "base"
    assert game.buildings[0].x == 2
    assert game.buildings[0].y == 2

    # Sprawdzenie ruchu wielu jednostek
    for unit in game.units:
        unit.target_x = 300.0
        unit.target_y = 300.0
        unit.state = UnitState.MOVING

    game.update(1.0)

    # Jednostki powinny się przesunąć
    for unit in game.units:
        assert unit.x > 150.0

def test_stage_7_renderer_graphics_setup() -> None:
    """Testuje poprawność inicjalizacji grafik początkowych w Rendererze (Etap 7)."""
    pygame.init()
    screen = pygame.Surface((800, 600))
    renderer = Renderer(screen, 32)

    # Sprawdzenie buforowanych kolorów kafelków
    assert renderer.tile_colors[0] == (34, 139, 34)    # Trawa
    assert renderer.tile_colors[1] == (30, 144, 255)   # Woda
    assert renderer.tile_colors[2] == (218, 165, 32)   # Złoto

    pygame.quit()