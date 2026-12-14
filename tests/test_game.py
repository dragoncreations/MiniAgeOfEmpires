import pygame

from src.config import SCREEN_WIDTH
from src.entities import Building, TileMap, Unit
from src.enums import BuildingType, TileType, UnitState, UnitType
from src.game_camera import Camera
from src.game_state import GameState
from src.pathfinding import find_path
from src.theme import TILE_COLORS


# 1. Testy Encji i mapy (100% metod)
def test_entities_creation():
    unit = Unit(10.0, 20.0, UnitType.WORKER.value)
    assert unit.unit_type == UnitType.WORKER.value

    building = Building(2, 2, BuildingType.TOWN_CENTER.value, width=2, height=2)
    assert building.width == 2

    tm = TileMap(10, 10, 32)
    tm.set_tile(5, 5, TileType.GOLD.value)
    tm.set_tile(-1, -1, TileType.GOLD.value)  # Sprawdzenie zabezpieczenia
    assert tm.tiles[5][5] == TileType.GOLD.value


# 2. Testy Stanu Gry (Obstacles i logika)
def test_game_state_logic():
    gs = GameState("assets/map2.json", 32)
    # Test wykluczenia jednostek (None i lista)
    obs = gs.get_obstacles(excluding_unit=None, excluding_units=None)
    assert (2, 2) in obs  # Budynek

    # Test wykluczenia konkretnej jednostki
    u = gs.units[0]
    obs_excl = gs.get_obstacles(excluding_unit=u)
    assert (round(u.x), round(u.y)) not in obs_excl


# 3. Testy Pathfindingu (A*)
def test_pathfinding():
    # Pełna ściana blokująca dostęp do celu (kolumna x=1 cała zablokowana)
    obstacles = {(1, 0), (1, 1), (1, 2)}
    # Droga przez przeszkodę jest niemożliwa
    assert find_path(0, 1, 2, 1, 3, 3, obstacles) == []

    # Droga poprawna (luka w przeszkodzie)
    obstacles_with_gap = {(1, 0), (1, 2)}
    path = find_path(0, 1, 2, 1, 3, 3, obstacles_with_gap)
    assert len(path) > 0
    assert (1, 1) in path


# 4. Testy Logiki Jednostki (State Machine)
def test_unit_logic():
    unit = Unit(0.0, 0.0, UnitType.WORKER.value)
    unit.path = [(10.0, 0.0)]
    unit.state = UnitState.MOVING
    unit.update(10.0)
    assert unit.state == UnitState.IDLE

    unit.path = []
    unit.update(0.1)  # Test dla pustej ścieżki
    assert unit.state == UnitState.IDLE


# 5. Testy Kamery (Clamping i center)
def test_camera_clamping():
    camera = Camera(800, 600, 32, 50, 50)
    camera.move(-5000, -5000)  # Próba ucieczki w pustkę
    assert camera.x >= -1600  # Granica min
    camera.move(5000, 5000)
    assert camera.x < 1600  # Granica max


# 6. Testy Renderowania
def test_renderer_setup():
    pygame.init()
    # Nie inicjalizujemy pełnego rendera bo wymaga Surface, testujemy logikę theme
    assert TILE_COLORS[TileType.GRASS.value] == (34, 139, 34)
    pygame.quit()


def test_config():
    assert SCREEN_WIDTH == 1280
