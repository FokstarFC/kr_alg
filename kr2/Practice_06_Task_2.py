# Практическая работа № 6. Задание 2
# Алгоритм Флойда–Уоршелла: кратчайшие пути между всеми парами вершин

INF = float('inf')

# Матрица смежности для 5 вершин (1=0, 2=1, 3=2, 4=3, 5=4)
# Список рёбер: (1->2: 5), (1->3: 10), (2->3: 3), (3->4: 2), (4->5: 4), (3->5: 7), (5->1: 12), (4->2: -2)
matrix = [
    [0,   5,   10,  INF, INF],  # 1
    [INF, 0,   3,   INF, INF],  # 2
    [INF, INF, 0,   2,   7  ],  # 3
    [INF, -2,  INF, 0,   4  ],  # 4 (отрицательное ребро 4 -> 2 весом -2)
    [12,  INF, INF, INF, 0  ]   # 5
]

n = len(matrix)

# dist[i][j] хранит текущее кратчайшее расстояние между вершинами i и j
dist = [row[:] for row in matrix]

# Основной цикл алгоритма Флойда-Уоршелла (динамическое программирование)
for k in range(n):
    for i in range(n):
        for j in range(n):
            if dist[i][k] != INF and dist[k][j] != INF:
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

# Проверка на наличие отрицательных циклов: если dist[i][i] < 0
has_neg_cycle = False
neg_cycle_nodes = []
for i in range(n):
    if dist[i][i] < 0:
        has_neg_cycle = True
        neg_cycle_nodes.append(i + 1)

print("=== РЕЗУЛЬТАТЫ РАБОТЫ АЛГОРИТМА ФЛОЙДА-УОРШЕЛЛА ===")
print("1. Исходная матрица смежности:")
header = "    " + "".join([f"{i+1:>6}" for i in range(n)])
print(header)
for i in range(n):
    row_str = f"{i+1}: " + "".join([f"{val:>6}" if val != INF else "   INF" for val in matrix[i]])
    print(row_str)

print("\n2. Итоговая матрица кратчайших расстояний между всеми парами вершин:")
print(header)
for i in range(n):
    row_str = f"{i+1}: " + "".join([f"{val:>6}" if val != INF else "   INF" for val in dist[i]])
    print(row_str)

print("\n3. Проверка наличия отрицательных циклов:")
if has_neg_cycle:
    print(f"  Внимание: обнаружен отрицательный цикл, проходящий через вершины: {neg_cycle_nodes}!")
else:
    print("  Отрицательные циклы отсутствуют (все элементы главной диагонали dist[i][i] >= 0).")
    print("  Все найденные кратчайшие расстояния корректны.")
