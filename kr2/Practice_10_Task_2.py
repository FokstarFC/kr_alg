# Практическая работа № 10. Задание 2
# Поиск клик и независимых множеств: алгоритм Брона–Кербоша и дополнение графа

# Граф с 8 вершинами (A–H)
nodes = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
edges = [
    ('A', 'B'), ('A', 'C'), ('A', 'D'),
    ('B', 'C'), ('B', 'D'),
    ('C', 'D'), ('C', 'E'),
    ('D', 'F'),
    ('E', 'F'), ('E', 'G'),
    ('F', 'G'), ('F', 'H'),
    ('G', 'H')
]

adj = {u: set() for u in nodes}
for u, v in edges:
    adj[u].add(v)
    adj[v].add(u)

# 1. Алгоритм Брона-Кербоша для поиска всех максимальных клик
# R - текущая клика, P - кандидаты, X - уже обработанные
def bron_kerbosch(R, P, X, graph_adj, cliques):
    if not P and not X:
        cliques.append(sorted(list(R)))
        return
    for v in list(P):
        bron_kerbosch(
            R | {v},
            P & graph_adj[v],
            X & graph_adj[v],
            graph_adj,
            cliques
        )
        P.remove(v)
        X.add(v)

cliques = []
bron_kerbosch(set(), set(nodes), set(), adj, cliques)
cliques.sort(key=lambda c: (-len(c), c))

print("=== 1. ВСЕ МАКСИМАЛЬНЫЕ КЛИКИ ИСХОДНОГО ГРАФА ===")
for c in cliques:
    print(f"  Клика размера {len(c)}: {c}")

max_clique = cliques[0]
omega_G = len(max_clique)
print(f"\nНаибольшая клика (клик-число omega(G)): {max_clique}, размер = {omega_G}")

# 2. Построение дополнения графа
comp_adj = {u: set() for u in nodes}
comp_edges = []
for i in range(len(nodes)):
    for j in range(i + 1, len(nodes)):
        u, v = nodes[i], nodes[j]
        if v not in adj[u]:
            comp_adj[u].add(v)
            comp_adj[v].add(u)
            comp_edges.append((u, v))

print(f"\n=== 2. ДОПОЛНЕНИЕ ГРАФА ===")
print(f"Число рёбер в исходном графе: {len(edges)}")
print(f"Число рёбер в дополнении графа: {len(comp_edges)}")
print("Рёбра дополнения (пары несмежных вершин в исходном):")
print(" ", comp_edges[:8], "...")

# 3. Поиск максимальных независимых множеств через клики дополнения
indep_sets = []
bron_kerbosch(set(), set(nodes), set(), comp_adj, indep_sets)
indep_sets.sort(key=lambda s: (-len(s), s))

print("\n=== 3. МАКСИМАЛЬНЫЕ НЕЗАВИСИМЫЕ МНОЖЕСТВА ===")
print("Связь: независимое множество в G в точности является кликой в дополнении G!")
for s in indep_sets:
    print(f"  Независимое множество размера {len(s)}: {s}")

alpha_G = len(indep_sets[0])
print(f"\nЧисло независимости alpha(G) = {alpha_G}")

# 4. Оценка хроматического числа снизу
print("\n=== 4. НИЖНЯЯ ОЦЕНКА ХРОМАТИЧЕСКОГО ЧИСЛА ===")
print(f"Теоретическое свойство: chi(G) >= omega(G) (размер максимальной клики).")
print(f"Поскольку подграф {max_clique} является полным (K4), все его 4 вершины обязаны")
print(f"быть окрашены в попарно различные цвета.")
print(f"Следовательно, chi(G) >= {omega_G} (хроматическое число не менее 4).")
