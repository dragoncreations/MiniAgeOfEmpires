import json

from src.entities import Building, TileMap, Unit


def load_game_data(filename: str, tile_size: int) -> dict:
    with open(filename, "r") as f:
        data = json.load(f)

    tile_map = TileMap(data["width"], data["height"], tile_size)
    for y in range(data["height"]):
        for x in range(data["width"]):
            tile_map.set_tile(x, y, data["tiles"][y][x])

    buildings = [Building(b["x"], b["y"], b["type"], b["w"], b["h"]) for b in data["buildings"]]
    units = [Unit(u["x"], u["y"], u["type"]) for u in data["units"]]

    return {"tile_map": tile_map, "buildings": buildings, "units": units}
