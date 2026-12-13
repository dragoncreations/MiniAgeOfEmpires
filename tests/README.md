# Dokumentacja Testów - Mini Age of Empires

Projekt posiada zestaw testów jednostkowych i integracyjnych uruchamianych za pomocą `pytest`. Testy sprawdzają poprawność logiki gry, transformacje izometryczne oraz system poruszania się jednostek.

## Uruchamianie testów
Aby uruchomić wszystkie testy, użyj poniższej komendy w głównym katalogu projektu:
```bash
python -m pytest tests/test_game.py
```

## Opis scenariuszy testowych

### 1. `test_entities_creation`
Weryfikuje poprawność inicjalizacji obiektów świata:
- **Unit**: Sprawdza, czy jednostka otrzymuje poprawny typ i domyślne punkty zdrowia.
- **Building**: Sprawdza poprawność przypisania rozmiaru (width/height) dla budynków.
- **TileMap**: Weryfikuje możliwość poprawnego ustawiania typów kafelków na siatce.

### 2. `test_game_state_logic`
Weryfikuje spójność stanu gry:
- **Zasoby**: Czy wartości początkowe złota i jedzenia są zgodne ze specyfikacją.
- **Przeszkody**: Sprawdza, czy `get_obstacles` poprawnie wykrywa wodę oraz zajętość pól przez budynki 2x2.

### 3. `test_pathfinding`
Testuje algorytm A* w rzucie ortogonalnym (4 kierunki):
- Sprawdza, czy algorytm potrafi wyznaczyć ścieżkę omijając dynamicznie zdefiniowane przeszkody.
- Weryfikuje, czy omijanie przeszkód jest logicznie poprawne (ścieżka zawiera przejście przez wolne pole).

### 4. `test_unit_movement`
Testuje mechanikę ruchu jednostek:
- Sprawdza przejście stanu z `MOVING` do `IDLE` po osiągnięciu celu.
- Weryfikuje, czy jednostka przemieszcza się o zadaną odległość w czasie `dt`.

### 5. `test_camera_logic`
Weryfikuje poprawność klasy `Camera`:
- Sprawdza, czy `move()` poprawnie ogranicza ruch kamery (clamping) do granic mapy, zapobiegając ucieczce w pustą przestrzeń.

### 6. `test_renderer_setup`
Weryfikuje konfigurację wizualną:
- Sprawdza, czy `Renderer` poprawnie pobiera paletę kolorów z modułu `theme.py` (np. kolor trawy czy złota).