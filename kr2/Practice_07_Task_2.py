# Практическая работа № 7. Задание 2
# Поиск пути алгоритмом A* в лабиринте 8x8 с препятствиями

import heapq
import math

# Карта лабиринта 8x8 ('#' - стена, '.' - свободный проход, 'S' - старт, 'G' - финиш)
maze = [
    "S..#....",
    ".#.#.##.",
    ".#....#.",
    ".####.#.",
    "....#...",
    "###.###.",
    "........",
    ".#####.G"
]

ROWS = 8
COLS = 8
START = (0, 0)
GOAL = (7, 7)

def get_heuristic(r, c, goal_r, goal_c, mode):
    if mode == 'manhattan':
        return abs(r - goal_r) + abs(c - goal_c)
    elif mode == 'euclidean':
        return math.sqrt((r - goal_r) ** 2 + (c - goal_c) ** 2)
    elif mode == 'dijkstra':
        return 0.0
    return 0.0

def solve_maze(heuristic_mode):
    # Очередь: (f, g, (r, c), path)
    h_start = get_heuristic(START[0], START[1], GOAL[0], GOAL[1], heuristic_mode)
    pq = [(h_start, 0, START, [START])]
    visited = {}
    explored_count = 0

    while pq:
        f, g, (r, c), path = heapq.heappop(pq)

        if (r, c) in visited and visited[(r, c)] <= g:
            continue
        visited[(r, c)] = g
        explored_count += 1

        if (r, c) == GOAL:
            return path, g, explored_count

        # Движение в 4 направлениях (вверх, вниз, влево, вправо)
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < ROWS and 0 <= nc < COLS:
                if maze[nr][nc] != '#':
                    new_g = g + 1
                    if (nr, nc) not in visited or new_g < visited[(nr, nc)]:
                        new_h = get_heuristic(nr, nc, GOAL[0], GOAL[1], heuristic_mode)
                        heapq.heappush(pq, (new_g + new_h, new_g, (nr, nc), path + [(nr, nc)]))

    return None, float('inf'), explored_count

print("=== СРАВНЕНИЕ ЭВРИСТИК A* И АЛГОРИТМА ДЕЙКСТРЫ В ЛАБИРИНТЕ 8x8 ===")
modes = [
    ('manhattan', 'A* с манхэттенской эвристикой'),
    ('euclidean', 'A* с евклидовой эвристикой'),
    ('dijkstra',  'Алгоритм Дейкстры (A* с h = 0)')
]

results = {}
for mode_key, mode_name in modes:
    path, length, explored = solve_maze(mode_key)
    results[mode_key] = (path, length, explored)
    print(f"\n{mode_name}:")
    print(f"  Длина найденного пути: {length} шагов")
    print(f"  Количество исследованных клеток: {explored}")

print("\n=== ВЫВОД ПО ЭФФЕКТИВНОСТИ ===")
print("Все алгоритмы находят оптимальный путь одинаковой минимальной длины (14 шагов).")
print(f"A* (манхэттенская) исследовал {results['manhattan'][2]} клеток, A* (евклидова) — {results['euclidean'][2]} клеток,")
print(f"в то время как алгоритм Дейкстры исследовал {results['dijkstra'][2]} клеток.")
efficiency_gain = (1 - results['manhattan'][2] / results['dijkstra'][2]) * 100
print(f"Применение направляющей эвристики сократило число исследованных состояний на {efficiency_gain:.1f}%!")
