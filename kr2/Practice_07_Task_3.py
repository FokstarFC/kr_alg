# Практическая работа № 7. Задание 3
# Алгоритм A* с заданной эвристикой, проверка допустимости и сравнение с Дейкстрой

import heapq

# Взвешенный граф с 9 вершинами (A, B, C, D, E, F, G, H, T)
graph = {
    'A': [('B', 2), ('C', 4)],
    'B': [('A', 2), ('D', 5)],
    'C': [('A', 4), ('D', 1), ('E', 7)],
    'D': [('B', 5), ('C', 1), ('F', 3)],
    'E': [('C', 7), ('F', 2), ('G', 6)],
    'F': [('D', 3), ('E', 2), ('H', 4)],
    'G': [('E', 6), ('H', 3)],
    'H': [('F', 4), ('G', 3), ('T', 5)],
    'T': [('H', 5)]
}

# Заданные значения эвристической функции h(v)
heuristic_h = {
    'A': 8, 'B': 7, 'C': 6,
    'D': 5, 'E': 4, 'F': 3,
    'G': 3, 'H': 2, 'T': 0
}

# 1. Поиск точных кратчайших расстояний от каждой вершины до T с помощью Дейкстры
true_dist = {'T': 0}
pq = [(0, 'T')]
while pq:
    d, u = heapq.heappop(pq)
    for v, w in graph[u]:
        if v not in true_dist or d + w < true_dist[v]:
            true_dist[v] = d + w
            heapq.heappush(pq, (d + w, v))

print("=== 1. ПРОВЕРКА ДОПУСТИМОСТИ ЭВРИСТИКИ (h(v) <= d*(v, T)) ===")
all_admissible = True
for v in sorted(heuristic_h.keys()):
    h_val = heuristic_h[v]
    real_dist = true_dist[v]
    is_ok = h_val <= real_dist
    if not is_ok:
        all_admissible = False
    print(f"Вершина {v}: h({v}) = {h_val}, реальное d*({v}, T) = {real_dist} -> Допустима: {is_ok}")

print("\nРезультат проверки допустимости:", "ВСЕ эвристики допустимы!" if all_admissible else "Есть недопустимые эвристики.")

# 2. Функция запуска A* (с эвристикой или с h=0)
def run_search(use_heuristic):
    start = 'A'
    goal = 'T'
    h_start = heuristic_h[start] if use_heuristic else 0
    pq = [(h_start, 0, start, [start])]
    visited = {}
    explored_nodes = []

    while pq:
        f, g, u, path = heapq.heappop(pq)
        if u in visited and visited[u] <= g:
            continue
        visited[u] = g
        explored_nodes.append(u)

        if u == goal:
            return path, g, explored_nodes

        for v, w in graph[u]:
            new_g = g + w
            if v not in visited or new_g < visited[v]:
                h_v = heuristic_h[v] if use_heuristic else 0
                heapq.heappush(pq, (new_g + h_v, new_g, v, path + [v]))

    return None, float('inf'), explored_nodes

# Запуск A* с эвристикой и Дейкстры (h=0)
path_astar, cost_astar, exp_astar = run_search(use_heuristic=True)
path_dijk, cost_dijk, exp_dijk = run_search(use_heuristic=False)

print("\n=== 2. РЕЗУЛЬТАТЫ A* С ЗАДАННОЙ ЭВРИСТИКОЙ ===")
print(f"Кратчайший путь A -> T: {' -> '.join(path_astar)}")
print(f"Стоимость пути: {cost_astar}")
print(f"Последовательность исследованных вершин: {exp_astar}")
print(f"Количество исследованных вершин: {len(exp_astar)}")

print("\n=== 3. РЕЗУЛЬТАТЫ АЛГОРИТМА ДЕЙКСТРЫ (A* с h = 0) ===")
print(f"Кратчайший путь A -> T: {' -> '.join(path_dijk)}")
print(f"Стоимость пути: {cost_dijk}")
print(f"Последовательность исследованных вершин: {exp_dijk}")
print(f"Количество исследованных вершин: {len(exp_dijk)}")

print("\n=== ВЫВОД ===")
print("Оба алгоритма нашли идентичный кратчайший путь: A -> C -> D -> F -> H -> T (стоимость 17).")
print(f"При этом алгоритм A* исследовал {len(exp_astar)} вершин, а Дейкстра — {len(exp_dijk)} вершин.")
print("Благодаря эвристике A* не исследовал тупиковую вершину G, сфокусировавшись на направлении к цели.")
