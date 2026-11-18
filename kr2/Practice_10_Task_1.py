# Практическая работа № 10. Задание 1
# Раскраска графа: простой жадный алгоритм и метод Вельша–Пауэлла

# Граф с 8 вершинами (A–H)
nodes = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H']
edges = [
    ('A', 'E'), ('A', 'B'), ('A', 'C'), ('A', 'D'),
    ('B', 'C'), ('B', 'F'),
    ('C', 'D'), ('C', 'F'), ('C', 'G'),
    ('D', 'E'), ('D', 'G'),
    ('E', 'H'),
    ('F', 'G'), ('F', 'H'),
    ('G', 'H')
]

adj = {u: set() for u in nodes}
for u, v in edges:
    adj[u].add(v)
    adj[v].add(u)

# 1. Простой жадный алгоритм в алфавитном порядке
def greedy_coloring(order):
    colors = {}
    for u in order:
        # Находим цвета соседей
        used_colors = {colors[v] for v in adj[u] if v in colors}
        # Выбираем минимальный свободный цвет (начиная с 1)
        c = 1
        while c in used_colors:
            c += 1
        colors[u] = c
    return colors

alpha_order = sorted(nodes)
colors_greedy = greedy_coloring(alpha_order)
num_colors_greedy = max(colors_greedy.values())

# 2. Метод Вельша-Пауэлла (сортировка по убыванию степени)
degrees = {u: len(adj[u]) for u in nodes}
wp_order = sorted(nodes, key=lambda x: degrees[x], reverse=True)
colors_wp = greedy_coloring(wp_order)
num_colors_wp = max(colors_wp.values())

print("=== 1. ПРОСТОЙ ЖАДНЫЙ АЛГОРИТМ (алфавитный порядок) ===")
print("Порядок вершин:", alpha_order)
for u in alpha_order:
    print(f"  Вершина {u}: Цвет {colors_greedy[u]}")
print(f"Использовано цветов простым жадным алгоритмом: {num_colors_greedy}")

print("\n=== 2. МЕТОД ВЕЛЬША-ПАУЭЛЛА (по убыванию степеней) ===")
print("Порядок вершин (по степеням):", [(u, degrees[u]) for u in wp_order])
for u in wp_order:
    print(f"  Вершина {u}: Цвет {colors_wp[u]}")
print(f"Использовано цветов методом Вельша-Пауэлла: {num_colors_wp}")

# Группировка по цветам (букеты)
print("\nБукеты (независимые множества одного цвета) по Вельшу-Пауэллу:")
bouquets = {}
for u, c in colors_wp.items():
    bouquets.setdefault(c, []).append(u)
for c in sorted(bouquets.keys()):
    print(f"  Цвет {c}: {bouquets[c]}")

print("\n=== 3. ОЦЕНКА ХРОМАТИЧЕСКОГО ЧИСЛА CHI(G) ===")
print("1) Нижняя оценка: граф содержит треугольники (клики размера 3), например {A, B, C} и {F, G, H}.")
print("   Следовательно, chi(G) >= 3.")
print(f"2) Верхняя оценка: правильная раскраска получена за {num_colors_wp} цвета, следовательно chi(G) <= 4.")
print("   С учётом структуры нечётных циклов и связности, точное хроматическое число chi(G) = 4.")
