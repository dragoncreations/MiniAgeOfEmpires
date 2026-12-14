# Dokumentacja Testów - Mini Age of Empires

Projekt posiada zestaw testów jednostkowych i integracyjnych uruchamianych za pomocą `pytest`. Testy sprawdzają poprawność logiki gry, transformacje izometryczne, system poruszania się jednostek oraz poprawność renderowania.

## Uruchamianie testów
Aby uruchomić pełny zestaw testów, użyj komendy:
```bash
python -m pytest tests/
```

## Opis scenariuszy testowych

### 1. Testy jednostkowe (`test_game.py`)
Weryfikują fundamenty logiki gry:
- **`test_entities_creation`**: Sprawdza inicjalizację `Unit`, `Building` oraz `TileMap`.
- **`test_game_state_logic`**: Sprawdza zasoby startowe oraz poprawne wykrywanie przeszkód (woda/budynki).
- **`test_pathfinding`**: Weryfikuje algorytm A* pod kątem omijania przeszkód.
- **`test_unit_movement`**: Testuje przejścia stanów jednostek (`IDLE` -> `MOVING` -> `IDLE`).
- **`test_camera_logic`**: Weryfikuje ograniczenia kamery (clamping) do granic mapy.
- **`test_renderer_setup`**: Sprawdza poprawność ładowania palety kolorów z `theme.py`.

### 2. Testy integracyjne (`test_integration.py`)
Weryfikują współpracę modułów w środowisku "headless" (bez okna GUI):
- **`test_renderer_headless`**: Sprawdza, czy system renderowania działa poprawnie bez fizycznego wyświetlacza.
- **`test_input_handler_quit_event`**: Weryfikuje obsługę zdarzeń systemowych (QUIT).
- **`test_camera_edge_scrolling_simulation`**: Sprawdza poprawność przesuwania kamery w przestrzeni świata gry.