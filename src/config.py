"""
Globalne stałe konfiguracyjne dla MiniAgeOfEmpires.
Zawiera parametry okna, siatki świata, prędkości kamery oraz paletę kolorów.
"""

# Ustawienia Okna i Gry
SCREEN_WIDTH: int = 1280
SCREEN_HEIGHT: int = 720
WINDOW_TITLE: str = "MiniAgeOfEmpires"
TARGET_FPS: int = 60

# Ustawienia Świata i Siatki
TILE_SIZE: int = 32
MAP_WIDTH: int = 50
MAP_HEIGHT: int = 50
CHUNK_SIZE: int = 16

# Ustawienia Kamery
CAMERA_SPEED: float = 500.0
CAMERA_EDGE_SCROLL_MARGIN: int = 20

# Paleta Kolorów RGB
COLORS: dict[str, tuple[int, int, int]] = {
    "BLACK": (0, 0, 0),
    "WHITE": (255, 255, 255),
    "GRASS": (34, 139, 34),
    "WATER": (65, 105, 225),
    "FOREST": (0, 100, 0),
    "DIRT": (139, 69, 19),
    "UI_BG": (50, 50, 50),
    "UI_BORDER": (200, 200, 200),
    "SELECTION_BOX": (0, 255, 0),
}
