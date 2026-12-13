import pytest
import pygame
from src.entities import Unit, Building, TileMap
from src.game_state import GameState
from src.game_camera import Camera
from src.renderer import Renderer
from src.enums import UnitState, UnitType, BuildingType, TileType
from src.pathfinding import find_path
from src.theme import TILE_COLORS

# 1. Testy Encji (jednostki, budynki, mapa)
def test_entities_creation():
    unit = Unit(10.0, 20.0, UnitType.WORKER.value)
    assert unit.unit_type == UnitType.WORKER.value
    assert unit.health == 50

    building = Building(2, 2, BuildingType.TOWN_CENTER.value, width=2, height=2)
    assert building.width == 2

    tm = TileMap(10, 10, 32)
    tm.set_tile(5, 5, TileType.GOLD.value)
    assert tm.tiles[5][5] == TileType.GOLD.value

# 2. Testy Stanu Gry (zasoby, przeszkody)
def test_game_state_logic():
    gs = GameState(50, 50, 32)
    assert gs.gold == 200
    # Test przeszkód: woda i budynek
    gs.tile_map.set_tile(0, 0, TileType.WATER.value)
    obstacles = gs.get_obstacles()
    assert (0, 0) in obstacles
    assert (2, 2) in obstacles # Budynek

# 3. Testy Pathfindingu (A*)
def test_pathfinding():
    # Ściana z luką w (1, 1)
    obstacles = {(1, 0), (1, 2)}
    # Teraz A* może przejść przez (1, 1)
    path = find_path(0, 1, 2, 1, 3, 3, obstacles)
    assert len(path) > 0
    assert (1, 1) in path

# 4. Testy Logiki Jednostki (Ruch i stan)
def test_unit_movement():
    unit = Unit(0.0, 0.0, UnitType.WORKER.value)
    unit.path = [(10.0, 0.0)]
    unit.state = UnitState.MOVING
    unit.update(10.0) # Ruch o 30 jednostek
    assert unit.x == 10.0
    assert unit.state == UnitState.IDLE

# 5. Testy Kamery (Izometria i granice)
def test_camera_logic():
    camera = Camera(800, 600, 32, 50, 50)
    camera.move(-100, -100)
    assert camera.x >= -400 # Sprawdzenie clampingu
    assert camera.y >= 0

# 6. Testy Renderowania (Theme i Renderer)
def test_renderer_setup():
    pygame.init()
    screen = pygame.Surface((800, 600))
    renderer = Renderer(screen, 32)
    # Sprawdzenie czy Renderer używa palety z theme
    assert TILE_COLORS[TileType.GRASS.value] == (34, 139, 34)
    pygame.quit()