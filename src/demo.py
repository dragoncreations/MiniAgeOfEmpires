from src.game_state import GameState
from src.game_camera import Camera
from src.entities import UnitState

def run_simulation_demo() -> None:
    """Demonstracyjny test integracyjny uruchamiający logikę gry w pętli."""
    print("Uruchamianie demonstracji gry (Test Punkt 8)...")

    game = GameState(50, 50, 32)
    camera = Camera(800, 600, 32)

    # Symulacja wydania rozkazu ruchu dla jednostek
    target_x, target_y = 300.0, 300.0
    for unit in game.units:
        unit.target_x = target_x
        unit.target_y = target_y
        unit.state = UnitState.MOVING

    # Symulacja 60 klatek gry (1 sekunda)
    dt = 1.0 / 60.0
    for frame in range(60):
        game.update(dt)

    # Weryfikacja, czy jednostki zmieniły pozycję
    for i, unit in enumerate(game.units):
        print(f"Jednostka {i} nowa pozycja: X={unit.x:.2f}, Y={unit.y:.2f}, Stan={unit.state}")
        assert unit.x > 150.0

    print("Demonstracja zakończona sukcesem!")

if __name__ == "__main__":
    run_simulation_demo()