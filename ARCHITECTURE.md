# MiniAgeOfEmpires - Architektura Systemu

## 1. Struktura katalogów (`src/`)
```text
src/
├── __init__.py
├── main.py              # Główna pętla gry, obsługa zdarzeń Pygame
├── config.py            # Stałe globalne (FPS, kolory, rozdzielczość)
├── game_state.py        # Centralny stan gry (zasoby, listy encji)
├── camera.py            # Kamera 2D (przesuwanie, zoom, culling)
├── world/
│   ├── __init__.py
│   ├── tilemap.py       # Siatka świata i dane kafelków
│   └── chunk.py         # Buforowanie powierzchni chunków (Intel HD 6000)
├── entities/
│   ├── __init__.py
│   ├── states.py        # Enum stanów (IDLE, MOVE, ATTACK, GATHER)
│   ├── unit.py          # Klasa jednostki
│   └── building.py      # Klasa budynku
├── systems/
│   ├── __init__.py
│   ├── pathfinding.py   # Budżetowany czasowo A* w kolejce
│   └── selection.py     # Obsługa zaznaczania jednostek
└── rendering/
    ├── __init__.py
    └── renderer.py      # WYŁĄCZNIE rysowanie (brak logiki gry)
```

## 2. Odpowiedzialność Klas
- **`GameState`**: Przechowuje dane sesji (`units`, `buildings`, `resources`).
- **`TileMap` & `Chunk`**: Zarządzają mapą i cache'owaniem powierzchni (`pygame.Surface`).
- **`Camera`**: Oblicza widoczny zakres kafelków (Camera Culling).
- **`Renderer`**: Pobiera `GameState` i `Camera`, rysuje elementy na ekranie (brak `pygame.draw` w encjach!).
- **`PathfindingSystem`**: Przetwarza A* z limitem milisekund na klatkę.

## 3. Przepływ Danych (Data Flow)
1. `main.py` pobiera input gracza i aktualizuje `GameState` oraz `Systems`.
2. `Systems` (np. ruch, pathfinding) modyfikują pozycje w `Unit`.
3. `Renderer` pyta `Camera` o widoczne granice, pobiera wycinek z `TileMap`/`Chunk` i rysuje jednostki z `GameState`.

## 4. Zasady Optymalizacji (Intel HD 6000)
- **Camera Culling**: Rysowanie tylko obiektów mieszczących się we współrzędnych kamery.
- **Static Chunking**: Podłoże renderowane raz do powierzchni chunków (`.convert()`), brak rysowania kafelków w każdej klatce.
- **Time-sliced A***: Podział obliczeń ścieżek na wiele klatek (brak spadków FPS).
