# Практическая работа № 9. Задание 3
# Гамильтонов цикл: поиск с возвратом (backtracking) и теорема Дирака

# Граф с 6 вершинами (A, B, C, D, E, F)
nodes = ['A', 'B', 'C', 'D', 'E', 'F']
edges = [
    ('A', 'B'), ('A', 'C'), ('A', 'F'),
    ('B', 'C'), ('B', 'D'),
    ('C', 'D'), ('C', 'E'),
    ('D', 'E'), ('D', 'F'),
    ('E', 'F')
]

adj = {u: set() for u in nodes}
for u, v in edges:
    adj[u].add(v)
    adj[v].add(u)

# 1. Проверка теоремы Дирака (достаточное условие гамильтоновости)
# Если n >= 3 и для всех v: deg(v) >= n / 2, то граф гамильтонов.
n = len(nodes)
dirac_threshold = n / 2.0
dirac_holds = True

print("=== 1. ПРОВЕРКА УСЛОВИЯ ТЕОРЕМЫ ДИРАКА ===")
print(f"Число вершин n = {n}. Порог Дирака n / 2 = {dirac_threshold}")
for u in sorted(nodes):
    deg = len(adj[u])
    check = deg >= dirac_threshold
    if not check:
        dirac_holds = False
    print(f"  Вершина {u}: deg({u}) = {deg} >= {dirac_threshold} -> {check}")

if dirac_holds:
    print(f"\nТеорема Дирака ВЫПОЛНЕНА (все deg(v) >= {dirac_threshold})!")
    print("Граф ГАРАНТИРОВАННО является гамильтоновым.")
else:
    print("\nУсловие Дирака не выполнено (но цикл всё равно может существовать).")

# 2. Поиск гамильтонова цикла алгоритмом с возвратом (backtracking)
def find_hamiltonian_cycle(current_path):
    if len(current_path) == n:
        # Проверяем, есть ли ребро из последней вершины в стартовую
        if current_path[0] in adj[current_path[-1]]:
            return current_path + [current_path[0]]
        return None

    last_node = current_path[-1]
    for neighbor in sorted(adj[last_node]):
        if neighbor not in current_path:
            res = find_hamiltonian_cycle(current_path + [neighbor])
            if res is not None:
                return res
    return None

ham_cycle = find_hamiltonian_cycle(['A'])

print("\n=== 2. РЕЗУЛЬТАТЫ ПОИСКА ГАМИЛЬТОНОВА ЦИКЛА ===")
if ham_cycle:
    print(f"Гамильтонов цикл НАЙДЕН: {' -> '.join(ham_cycle)}")
    print("Каждая вершина графа посещена ровно один раз, и маршрут замкнут в начальную вершину.")
else:
    print("Гамильтонов цикл не существует.")

print("\n=== 3. СЛОЖНОСТЬ И NP-ПОЛНОТА ЗАДАЧИ ===")
print("Задача о гамильтоновом цикле входит в число классических NP-полных задач (Карп, 1972).")
print("Для графа с n вершинами число возможных перестановок вершин равно n!.")
print(f"В общем случае для неориентированного графа сложность полного перебора составляет O((n-1)! / 2).")
print(f"Для n = {n}: (6-1)! / 2 = 120 / 2 = 60 вариантов, что легко перебирается, однако")
print("при росте n задача требует экспоненциального времени в худшем случае.")
