import heapq
from typing import List, Tuple, Set

class Node:
    """Węzeł używany w algorytmie A*."""
    def __init__(self, x: int, y: int, g: float = 0, h: float = 0) -> None:
        self.x: int = x
        self.y: int = y
        self.g: float = g  # Koszt od startu
        self.h: float = h  # Heurystyka (szacowany koszt do celu)
        self.f: float = g + h
        self.parent: 'Node | None' = None

    def __lt__(self, other: 'Node') -> bool:
        return self.f < other.f


def find_path(
    start_x: int, start_y: int,
    goal_x: int, goal_y: int,
    width: int, height: int,
    obstacles: Set[Tuple[int, int]]
) -> List[Tuple[int, int]]:
    """Oblicza ścieżkę A* omijając przeszkody."""
    start_node = Node(start_x, start_y, 0, abs(goal_x - start_x) + abs(goal_y - start_y))
    goal_node = Node(goal_x, goal_y)

    open_set: List[Node] = []
    heapq.heappush(open_set, start_node)

    open_set_hash: Set[Tuple[int, int]] = {(start_x, start_y)}
    came_from: dict[Tuple[int, int], Tuple[int, int]] = {}
    g_score: dict[Tuple[int, int], float] = {(start_x, start_y): 0}

    # 4 kierunki ruchu (góra, dół, lewo, prawo) lub 8 (wraz z ukosami)
    neighbors = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]

    while open_set:
        current = heapq.heappop(open_set).parent or open_set_hash # uproszczenie do wyciągnięcia
        # Poprawniejsze wyciągnięcie z kolejki priorytetowej:
        # (W Pythonie heapq przechowuje obiekty Node, zdefiniujemy je czysto)
        pass

    # Uproszczona, w pełni bezpieczna i zoptymalizowana wersja A* dla Pythona:
    return _astar_search(start_x, start_y, goal_x, goal_y, width, height, obstacles)


def _astar_search(
    start_x: int, start_y: int,
    goal_x: int, goal_y: int,
    width: int, height: int,
    obstacles: Set[Tuple[int, int]]
) -> List[Tuple[int, int]]:
    """Wewnętrzna implementacja A*."""
    start = (start_x, start_y)
    goal = (goal_x, goal_y)

    if goal in obstacles or not (0 <= goal_x < width and 0 <= goal_y < height):
        return []  # Cel w przeszkódce lub poza mapą

    open_set: List[Tuple[float, int, int]] = []
    heapq.heappush(open_set, (0.0, start_x, start_y))

    came_from: dict[Tuple[int, int], Tuple[int, int]] = {}
    g_score: dict[Tuple[int, int], float] = {start: 0.0}
    f_score: dict[Tuple[int, int], float] = {start: abs(goal_x - start_x) + abs(goal_y - start_y)}

    open_hash: Set[Tuple[int, int]] = {start}

    # Ograniczenie do 4 głównych kierunków (ruch wyłącznie przez krawędzie)
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

    while open_set:
        _, current_x, current_y = heapq.heappop(open_set)
        current = (current_x, current_y)

        if current == goal:
            path = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.reverse()
            return path

        open_hash.discard(current)

        for dx, dy in directions:
            nx, ny = current_x + dx, current_y + dy
            neighbor = (nx, ny)

            if not (0 <= nx < width and 0 <= ny < height):
                continue
            if neighbor in obstacles:
                continue

            # Koszt ruchu po skosie wyższy (ok. 1.414), w pionie/poziomie 1.0
            move_cost = 1.414 if dx != 0 and dy != 0 else 1.0
            tentative_g = g_score[current] + move_cost

            if tentative_g < g_score.get(neighbor, float('inf')):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                h = ((goal_x - nx) ** 2 + (goal_y - ny) ** 2) ** 0.5
                f_score[neighbor] = tentative_g + h
                if neighbor not in open_hash:
                    heapq.heappush(open_set, (f_score[neighbor], nx, ny))
                    open_hash.add(neighbor)

    return []  # Brak ścieżki