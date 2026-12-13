"""
Globalne stałe konfiguracyjne dla MiniAgeOfEmpires.
Zawiera parametry okna, siatki świata, prędkości kamery oraz paletę kolorów.
"""

from typing import Dict, Tuple

# Ustawienia ekranu i wyświetlania
SCREEN_WIDTH: int = 1024
SCREEN_HEIGHT: int = 768
WINDOW_TITLE: str = "Mini Age of Empires - Izometria"
TARGET_FPS: int = 60

# Parametry świata gry
TILE_SIZE: int = 32
MAP_WIDTH: int = 50
MAP_HEIGHT: int = 50

# Ustawienia Okna i Gry
SCREEN_WIDTH: int = 1280
SCREEN_HEIGHT: int = 720
FPS: int = 60
TITLE: str = "MiniAgeOfEmpires"

# Ustawienia Świata i Siatki
TILE_SIZE: int = 32
MAP_WIDTH: int = 100
MAP_HEIGHT: int = 100
CHUNK_SIZE: int = 16

# Ustawienia Kamery
CAMERA_SPEED: float = 500.0  # pikseli na sekundę
CAMERA_EDGE_SCROLL_MARGIN: int = 20  # grubość marginesu do przesuwania myszką

# Paleta Kolorów RGB
COLORS: Dict[str, Tuple[int, int, int]] = {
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
