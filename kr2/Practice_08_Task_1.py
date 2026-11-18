# Практическая работа № 8. Задание 1
# Минимальное остовное дерево (MST) двумя способами: Краскал и Прим

import heapq

# 8 вершин: A, B, C, D, E, F, G, H и 15 рёбер
nodes = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
edges = [
    ('A', 'B', 6), ('A', 'C', 4), ('A', 'D', 8),
    ('B', 'C', 2), ('B', 'E', 7), ('B', 'F', 5),
    ('C', 'D', 3), ('D', 'E', 5), ('D', 'F', 5),
    ('D', 'G', 6), ('E', 'F', 4), ('E', 'H', 3),
    ('F', 'G', 2), ('F', 'H', 8), ('G', 'H', 5)
]

# 1. Алгоритм Краскала с системой непересекающихся множеств (DSU)
parent = {u: u for u in nodes}

def find(u):
    if parent[u] == u:
        return u
    parent[u] = find(parent[u])
    return parent[u]

def union(u, v):
    root_u = find(u)
    root_v = find(v)
    if root_u != root_v:
        parent[root_u] = root_v
        return True
    return False

mst_kruskal = []
total_weight_kruskal = 0
for u, v, w in sorted(edges, key=lambda x: x[2]):
    if union(u, v):
        mst_kruskal.append((u, v, w))
        total_weight_kruskal += w

# 2. Алгоритм Прима со стартовой вершиной A
adj = {u: [] for u in nodes}
for u, v, w in edges:
    adj[u].append((v, w))
    adj[v].append((u, w))

visited = {'A'}
pq = []
for v, w in adj['A']:
    heapq.heappush(pq, (w, 'A', v))

mst_prim = []
total_weight_prim = 0
while pq and len(visited) < len(nodes):
    w, u, v = heapq.heappop(pq)
    if v in visited:
        continue
    visited.add(v)
    mst_prim.append((u, v, w))
    total_weight_prim += w
    for to_node, weight in adj[v]:
        if to_node not in visited:
            heapq.heappush(pq, (weight, v, to_node))

print("=== РЕЗУЛЬТАТЫ ПОСТРОЕНИЯ МИНИМАЛЬНОГО ОСТОВНОГО ДЕРЕВА ===")
print("1. Алгоритм Краскала:")
for u, v, w in mst_kruskal:
    print(f"  Ребро ({u} - {v}), вес = {w}")
print(f"  Суммарный вес MST (Краскал): {total_weight_kruskal}")

print("\n2. Алгоритм Прима (старт из A):")
for u, v, w in mst_prim:
    print(f"  Ребро ({u} - {v}), вес = {w}")
print(f"  Суммарный вес MST (Прим): {total_weight_prim}")

print("\n3. Сравнение и лемма о безопасном ребре:")
print(f"Суммарные веса остовов совпадают: {total_weight_kruskal == total_weight_prim} (вес = {total_weight_kruskal}).")
print("Для ребра (B - C) весом 2: рассмотрим разрез S = {B}, V \\ S = {A, C, D, E, F, G, H}.")
print("Рёбра, пересекающие этот разрез: (B-A, 6), (B-C, 2), (B-E, 7), (B-F, 5).")
print("Минимальным из них является ребро (B-C) весом 2 — оно является безопасным ребром по лемме о разрезе!")
