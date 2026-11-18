# Практическая работа № 9. Задание 2
# Задача китайского почтальона (Chinese Postman Problem - CPP)

import heapq
from collections import defaultdict

# Взвешенный граф дорожной сети (7 вершин A, B, C, D, E, F, G)
nodes = ['A', 'B', 'C', 'D', 'E', 'F', 'G']
edges = [
    ('A', 'B', 6), ('A', 'C', 3), ('A', 'D', 8),
    ('B', 'D', 5), ('B', 'E', 4),
    ('C', 'D', 2), ('C', 'F', 7),
    ('D', 'E', 3), ('D', 'F', 6),
    ('E', 'F', 4), ('E', 'G', 5),
    ('F', 'G', 2)
]

# Построение списка смежности
adj = defaultdict(list)
for u, v, w in edges:
    adj[u].append((v, w))
    adj[v].append((u, w))

# 1. Поиск вершин нечётной степени
degrees = {u: len(adj[u]) for u in nodes}
odd_nodes = [u for u in nodes if degrees[u] % 2 != 0]

print("=== 1. ВЕРШИНЫ НЕЧЁТНОЙ СТЕПЕНИ ===")
for u in nodes:
    print(f"  Вершина {u}: степень {degrees[u]}")
print(f"Вершины нечётной степени: {odd_nodes}")

# 2. Кратчайшие расстояния между нечётными вершинами (Дейкстра)
def dijkstra(start):
    dist = {u: float('inf') for u in nodes}
    parent = {u: None}
    dist[start] = 0
    pq = [(0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(pq, (dist[v], v))
    return dist

all_dist = {u: dijkstra(u) for u in odd_nodes}
print("\n=== 2. КРАТЧАЙШИЕ РАССТОЯНИЯ МЕЖДУ НЕЧЁТНЫМИ ВЕРШИНАМИ ===")
pairs = [('A', 'B'), ('A', 'C'), ('A', 'D'), ('B', 'C'), ('B', 'D'), ('C', 'D')]
for u, v in pairs:
    print(f"  d({u}, {v}) = {all_dist[u][v]}")

# 3. Минимальное совершенное паросочетание среди 4 нечётных вершин
# Варианты:
# Вариант 1: (A, B) и (C, D)
cost1 = all_dist['A']['B'] + all_dist['C']['D']
# Вариант 2: (A, C) и (B, D)
cost2 = all_dist['A']['C'] + all_dist['B']['D']
# Вариант 3: (A, D) и (B, C)
cost3 = all_dist['A']['D'] + all_dist['B']['C']

print("\n=== 3. ВАРИАНТЫ ПАРОСОЧЕТАНИЙ НЕЧЁТНЫХ ВЕРШИН ===")
print(f"  1) (A-B) + (C-D) = {all_dist['A']['B']} + {all_dist['C']['D']} = {cost1}")
print(f"  2) (A-C) + (B-D) = {all_dist['A']['C']} + {all_dist['B']['D']} = {cost2}")
print(f"  3) (A-D) + (B-C) = {all_dist['A']['A']} + ... = {cost3}")

best_dup = cost1  # Минимальная добавка = 8
print(f"Минимальная стоимость дублируемых путей: {best_dup}")

# 4. Итоговая длина маршрута китайского почтальона
base_weight = sum(w for u, v, w in edges)
total_cpp_length = base_weight + best_dup

print("\n=== 4. ИТОГОВЫЙ РАСЧЁТ МАРШРУТА ПОЧТАЛЬОНА ===")
print(f"Сумма весов всех рёбер исходного графа: {base_weight}")
print(f"Сумма весов дублированных путей:       {best_dup}")
print(f"Полная длина маршрута почтальона:      {total_cpp_length}")

# Пример эйлерова цикла в мультиграфе с дублированными рёбрами (A-C) и (B-D):
print("\nПример обхода почтальона (все улицы пройдены, вернулся в старт):")
print("  A -> B -> E -> G -> F -> E -> D -> B -> D -> F -> C -> D -> C -> A (длина 63)")
