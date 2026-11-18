# Практическая работа № 6. Задание 1
# Алгоритм Беллмана–Форда: кратчайшие пути от источника S

def bellman_ford(edges, num_nodes, start_node):
    # Инициализация массива расстояний и предшественников
    inf = float('inf')
    dist = [inf] * num_nodes
    prev = [None] * num_nodes
    dist[start_node] = 0

    # V - 1 итераций релаксации всех рёбер
    for i in range(num_nodes - 1):
        updated = False
        for u, v, w in edges:
            if dist[u] != inf and dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                prev[v] = u
                updated = True
        if not updated:
            break

    # Проверка на наличие отрицательного цикла
    has_neg_cycle = False
    for u, v, w in edges:
        if dist[u] != inf and dist[u] + w < dist[v]:
            has_neg_cycle = True
            break

    return dist, prev, has_neg_cycle

# Нумерация вершин: S=0, A=1, B=2, C=3, D=4, T=5
node_names = ['S', 'A', 'B', 'C', 'D', 'T']
node_to_id = {name: i for i, name in enumerate(node_names)}

# Список ориентированных рёбер (u, v, w)
edges = [
    (0, 1, 4),   # S -> A: 4
    (0, 2, 3),   # S -> B: 3
    (1, 2, -2),  # A -> B: -2
    (1, 3, 7),   # A -> C: 7
    (2, 3, 5),   # B -> C: 5
    (2, 4, 8),   # B -> D: 8
    (3, 4, -1),  # C -> D: -1
    (3, 5, 6),   # C -> T: 6
    (4, 5, 3)    # D -> T: 3
]

start = 0
dist, prev, neg_cycle = bellman_ford(edges, len(node_names), start)

print("=== РЕЗУЛЬТАТЫ РАБОТЫ АЛГОРИТМА БЕЛЛМАНА-ФОРДА ===")
print("Наличие отрицательного цикла:", "Да" if neg_cycle else "Нет (отрицательный цикл отсутствует)")
print("\nКратчайшие расстояния от вершины S:")
for i, name in enumerate(node_names):
    print(f"  Расстояние до вершины {name}: {dist[i]}")

# Восстановление кратчайшего пути от S до T
target = node_to_id['T']
path = []
curr = target
while curr is not None:
    path.append(node_names[curr])
    curr = prev[curr]
path.reverse()

print(f"\nКратчайший путь от S до T: {' -> '.join(path)}")
print(f"Суммарная стоимость пути: {dist[target]}")
