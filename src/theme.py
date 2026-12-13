from typing import Dict, Tuple
from src.enums import TileType, UnitType, BuildingType

# Paleta kolorów terenu (docelowo zastępowana przez tekstury kafelków)
TILE_COLORS: Dict[int, Tuple[int, int, int]] = {
    TileType.GRASS.value: (34, 139, 34),     # Forest Green
    TileType.WATER.value: (30, 144, 255),    # Dodger Blue
    TileType.GOLD.value: (218, 165, 32),     # Goldenrod
    TileType.WOOD.value: (10, 100, 10),      # Dark Green
    TileType.STONE.value: (128, 128, 128),   # Gray
}

# Kolory jednostek (docelowo sprajty postaci)
UNIT_COLORS: Dict[str, Tuple[int, int, int]] = {
    UnitType.WORKER.value: (255, 255, 0),    # Żółty robotnik
    UnitType.SOLDIER.value: (255, 100, 100),  # Czerwony żołnierz
}

# Kolory budynków (docelowo sprajty budynków)
BUILDING_COLORS: Dict[str, Tuple[int, int, int]] = {
    BuildingType.TOWN_CENTER.value: (139, 69, 19),  # Brązowa baza
    BuildingType.BARRACKS.value: (100, 100, 100),    # Koszary
    BuildingType.HOUSE.value: (160, 82, 45),        # Dom
}

# Kolory elementów interfejsu i nakładek graficznych
UI_COLORS: Dict[str, Tuple[int, int, int]] = {
    "background": (20, 20, 30),
    "grid_outline": (60, 60, 60),
    "building_border": (200, 150, 50),
    "selection_ring": (0, 255, 0),
    "selection_border": (255, 255, 255),
    "box_border": (100, 255, 100),
    "minimap_bg": (20, 20, 25),
    "minimap_border": (100, 100, 120),
    "minimap_water": (40, 90, 180),
    "minimap_gold": (255, 215, 0),
    "minimap_grass": (50, 110, 45),
    "minimap_building": (230, 180, 50),
    "minimap_viewport": (240, 240, 240),
    "fallback_tile": (50, 50, 50),
}

# Wypełnienie ramki zaznaczenia z kanałem Alpha (RGBA)
SELECTION_BOX_FILL: Tuple[int, int, int, int] = (50, 200, 50, 40)

# Stałe wymiarowe dla interfejsu i elementów świata
MINIMAP_SIZE: int = 150
MINIMAP_MARGIN: int = 15
UNIT_BASE_RADIUS: int = 8
UNIT_MIN_RADIUS: int = 4