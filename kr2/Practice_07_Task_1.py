# Практическая работа № 7. Задание 1
# Алгоритм A* на взвешенном графе (поиск кратчайшего пути от A до T)

import heapq

# Заданный взвешенный неориентированный граф
graph = {
    'A': [('B', 3), ('C', 5)],
    'B': [('A', 3), ('E', 7), ('D', 4)],
    'C': [('A', 5), ('D', 2), ('F', 6)],
    'D': [('B', 4), ('C', 2), ('E', 3), ('G', 8)],
    'E': [('B', 7), ('D', 3), ('H', 5)],
    'F': [('C', 6), ('G', 4)],
    'G': [('F', 4), ('D', 8), ('H', 2), ('T', 7)],
    'H': [('E', 5), ('G', 2), ('T', 6)],
    'T': [('H', 6), ('G', 7)]
}

# Координаты вершин на схеме для расчёта манхэттенской эвристики h(u, v) = |x1 - x2| + |y1 - y2|
coords = {
    'A': (0, 2),
    'B': (2, 3),
    'C': (2, 1),
    'D': (4, 2),
    'E': (4, 4),
    'F': (4, 0),
    'G': (6, 1),
    'H': (6, 4),
    'T': (8, 2)
}

def heuristic(u, goal):
    x1, y1 = coords[u]
    x2, y2 = coords[goal]
    return abs(x1 - x2) + abs(y1 - y2)

def a_star(start, goal):
    # Приоритетная очередь: кортежи (f(u), g(u), u, path)
    # f(u) = g(u) + h(u)
    pq = [(heuristic(start, goal), 0, start, [start])]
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
                new_f = new_g + heuristic(v, goal)
                heapq.heappush(pq, (new_f, new_g, v, path + [v]))

    return None, float('inf'), explored_nodes

# Запуск поиска от вершины A до вершины T
start_node = 'A'
goal_node = 'T'
path, total_cost, explored = a_star(start_node, goal_node)

print("=== РЕЗУЛЬТАТЫ ПОИСКА КРАТЧАЙШЕГО ПУТИ A* НА ВЗВЕШЕННОМ ГРАФЕ ===")
print(f"Стартовая вершина: {start_node}, Целевая вершина: {goal_node}")
print(f"Найденный кратчайший путь: {' -> '.join(path)}")
print(f"Стоимость кратчайшего пути: {total_cost}")
print(f"Последовательность исследованных вершин: {explored}")
print(f"Всего исследовано вершин: {len(explored)}")
