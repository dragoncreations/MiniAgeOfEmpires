# MiniAgeOfEmpires - Architektura Systemu

## 1. Cel i założenia techniczne
Stworzenie wydajnej gry RTS 2D w technologii Python + `pygame-ce`, w pełni zoptymalizowanej pod słabszy sprzęt (np. Intel HD Graphics 6000, procesory dwurdzeniowe, ograniczenia zasobów pamięciowych i procesora).

## 2. Główne zasady projektowe
- **Modularność**: Podział projektu na małe pliki (100–180 linii) unikające cyklicznych importów.
- **Rozdzielenie logiki od renderowania**: Żadna encja ani klasa świata nie wykonuje operacji rysujących (`pygame.draw` / `surface.blit`). Rysowaniem zajmuje się wyłącznie dedykowany moduł `Renderer`.
- **Wydajność**: Agresywne buforowanie, Camera Culling oraz ograniczenia budżetu czasowego dla algorytmów pathfinding.

## 3. Struktura katalogów (`src/`)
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

## 4. Odpowiedzialność Klas
- **`GameState`**: Przechowuje dane sesji (`units`, `buildings`, `resources`).
- **`TileMap` & `Chunk`**: Zarządzają mapą i cache'owaniem powierzchni (`pygame.Surface`).
- **`Camera`**: Oblicza widoczny zakres kafelków (Camera Culling).
- **`Renderer`**: Pobiera `GameState` i `Camera`, rysuje elementy na ekranie (brak `pygame.draw` w encjach!).
- **`PathfindingSystem`**: Przetwarza A* z limitem milisekund na klatkę.

## 5. Przepływ Danych (Data Flow)
1. **Inicjalizacja i pętla (`main.py`)**: `main.py` inicjalizuje `pygame`, zarządza główną pętlą gry oraz pobiera zdarzenia wejścia od gracza (klawiatura, mysz).
2. **Aktualizacja stanu (`GameState` i `Systems`)**: Input gracza modyfikuje `GameState` oraz uruchamia systemy (`selection`, `pathfinding`, logika jednostek w `unit.py`), które aktualizują pozycje oraz stany encji.
3. **Renderowanie (`Camera` -> `TileMap`/`Chunk` -> `Renderer`)**: W każdej klatce `Renderer` odpytuje `Camera` o widoczne granice, pobiera pre-renderowane powierzchnie chunków mapy (`Chunk`) oraz kolekcje widocznych encji z `GameState`, a następnie rysuje je na głównym buforze ekranu.

## 6. Zasady Optymalizacji (Intel HD 6000)
- **Camera Culling**: Rysowanie tylko obiektów mieszczących się we współrzędnych kamery.
- **Static Chunking**: Podłoże renderowane raz do powierzchni chunków (`.convert()`), brak rysowania kafelków w każdej klatce.
- **Time-sliced A***: Podział obliczeń ścieżek na wiele klatek (brak spadków FPS).

## 7. Konwencje kodu
- Ścisłe typowanie (`type hints`) we wszystkich metodach i funkcjach.
- Zgodność ze standardem PEP 8 oraz zwięzłe docstringi w języku polskim.
- Ograniczenie długości plików do maksymalnie 150-200 linii.
- Unikanie cyklicznych importów poprzez zachowanie jednokierunkowych zależności między pakietami (`systems` / `rendering` -> `entities` / `world` -> `config`).
