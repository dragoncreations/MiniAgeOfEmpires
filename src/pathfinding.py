import heapq

CARDINAL_DIRECTIONS: list[tuple[int, int]] = [(0, 1), (0, -1), (1, 0), (-1, 0)]


def find_path(start_x: int, start_y: int, goal_x: int, goal_y: int, width: int, height: int, obstacles: set[tuple[int, int]]) -> list[tuple[int, int]]:
    """Algorytm A* wyznaczający najkrótszą ścieżkę omijającą przeszkody."""
    start = (start_x, start_y)
    goal = (goal_x, goal_y)

    if goal in obstacles or not (0 <= goal_x < width and 0 <= goal_y < height):
        return []

    # Kolejka priorytetowa: (f_score, x, y)
    open_set: list[tuple[float, int, int]] = []
    heapq.heappush(open_set, (0.0, start_x, start_y))

    came_from: dict[tuple[int, int], tuple[int, int]] = {}
    g_score: dict[tuple[int, int], float] = {start: 0.0}
    f_score: dict[tuple[int, int], float] = {start: float(abs(goal_x - start_x) + abs(goal_y - start_y))}
    open_hash: set[tuple[int, int]] = {start}

    while open_set:
        _, current_x, current_y = heapq.heappop(open_set)
        current = (current_x, current_y)

        if current == goal:
            path: list[tuple[int, int]] = []
            while current in came_from:
                path.append(current)
                current = came_from[current]
            path.reverse()
            return path

        open_hash.discard(current)

        for dx, dy in CARDINAL_DIRECTIONS:
            nx, ny = current_x + dx, current_y + dy
            neighbor = (nx, ny)

            if not (0 <= nx < width and 0 <= ny < height) or neighbor in obstacles:
                continue

            tentative_g = g_score[current] + 1.0

            if tentative_g < g_score.get(neighbor, float("inf")):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                h = float(abs(goal_x - nx) + abs(goal_y - ny))
                f_score[neighbor] = tentative_g + h

                if neighbor not in open_hash:
                    heapq.heappush(open_set, (f_score[neighbor], nx, ny))
                    open_hash.add(neighbor)

    return []
