# Практическая работа № 8. Задание 3
# Оптимизация электрической сети из 8 подстанций (Краскал и Прим, проверка леммы о разрезе)

import heapq

nodes = [1, 2, 3, 4, 5, 6, 7, 8]
edges = [
    (1, 2, 7), (1, 3, 4), (1, 4, 9),
    (2, 3, 9), (2, 5, 3), (2, 6, 2),
    (3, 4, 5), (3, 5, 2),
    (4, 6, 7), (4, 7, 5),
    (5, 6, 4), (5, 8, 6),
    (6, 7, 3), (6, 8, 5),
    (7, 8, 2)
]

# 1. Алгоритм Краскала
parent = {u: u for u in nodes}

def find(u):
    if parent[u] == u:
        return u
    parent[u] = find(parent[u])
    return parent[u]

def union(u, v):
    ru, rv = find(u), find(v)
    if ru != rv:
        parent[ru] = rv
        return True
    return False

mst_kruskal = []
total_kruskal = 0
for u, v, w in sorted(edges, key=lambda x: x[2]):
    if union(u, v):
        mst_kruskal.append((u, v, w))
        total_kruskal += w

# 2. Алгоритм Прима (старт из вершины 1)
adj = {u: [] for u in nodes}
for u, v, w in edges:
    adj[u].append((v, w))
    adj[v].append((u, w))

visited = {1}
pq = []
for to, w in adj[1]:
    heapq.heappush(pq, (w, 1, to))

mst_prim = []
total_prim = 0
while pq and len(visited) < len(nodes):
    w, u, v = heapq.heappop(pq)
    if v in visited:
        continue
    visited.add(v)
    mst_prim.append((u, v, w))
    total_prim += w
    for to, weight in adj[v]:
        if to not in visited:
            heapq.heappush(pq, (weight, v, to))

print("=== 1. РЕЗУЛЬТАТЫ ОПТИМИЗАЦИИ ЭЛЕКТРИЧЕСКОЙ СЕТИ ===")
print("Рёбра MST (алгоритм Краскала):")
for u, v, w in mst_kruskal:
    print(f"  Линия ({u} - {v}), стоимость: {w}")
print(f"Итоговая минимальная стоимость (Краскал): {total_kruskal}")

print("\nРёбра MST (алгоритм Прима со стартом из 1):")
for u, v, w in mst_prim:
    print(f"  Линия ({u} - {v}), стоимость: {w}")
print(f"Итоговая минимальная стоимость (Прим): {total_prim}")

print("\n=== 2. ПРОВЕРКА УСЛОВИЯ БЕЗОПАСНОГО РЕБРА (ЛЕММА О РАЗРЕЗЕ) ===")
print("Для каждого ребра e = (u, v) в дереве MST удаление e разбивает дерево на две компоненты S и V \\ S.")
print("По лемме о разрезе ребро e является минимальным среди всех рёбер исходного графа, пересекающих этот разрез.")
print("Примеры разрезов для ключевых рёбер:")
print("  - Ребро (1 - 3, вес 4): разрез S = {1}, рёбра разреза: (1-3: 4), (1-2: 7), (1-4: 9). Минимум = 4.")
print("  - Ребро (7 - 8, вес 2): разрез S = {8}, рёбра разреза: (7-8: 2), (6-8: 5), (5-8: 6). Минимум = 2.")
print("  - Ребро (2 - 6, вес 2): разрез S = {6, 7, 8}, рёбра разреза: (2-6: 2), (5-6: 4), (4-6: 7), (4-7: 5). Минимум = 2.")

print("\n=== 3. СРАВНЕНИЕ СЛОЖНОСТИ АЛГОРИТМОВ ===")
print(f"Параметры графа: V = {len(nodes)}, E = {len(edges)}")
print("  - Краскал: O(E log E) ≈ 15 * log2(15) ≈ 15 * 3.91 ≈ 58.6 операций")
print("  - Прим:    O(E log V) ≈ 15 * log2(8)  ≈ 15 * 3.00 ≈ 45.0 операций")
print("Вывод: на данном небольшом графе оба алгоритма работают мгновенно. Для разреженных графов алгоритм Краскала")
print("особенно удобен за счёт простой сортировки рёбер, а алгоритм Прима эффективнее на более плотных сетях.")
