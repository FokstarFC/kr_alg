# Практическая работа № 12. Задание 1
# Алгоритм минимакс на дереве игры глубины 2

class Node:
    def __init__(self, name, value=None, children=None):
        self.name = name
        self.value = value
        self.children = children or []


def minimax(node, depth, maximizing):
    # Базовый случай: достигнута максимальная глубина или листовой узел
    if depth == 0 or not node.children:
        return node.value, [node.name]

    if maximizing:
        best_val = -float('inf')
        best_path = []
        for child in node.children:
            val, path = minimax(child, depth - 1, False)
            if val > best_val:
                best_val = val
                best_path = [node.name] + path
        return best_val, best_path
    else:
        best_val = float('inf')
        best_path = []
        for child in node.children:
            val, path = minimax(child, depth - 1, True)
            if val < best_val:
                best_val = val
                best_path = [node.name] + path
        return best_val, best_path


# Построение дерева игры из задания 1:
# MAX -> MIN1([5, 7, 2]), MIN2([9, 4, 6]), MIN3([3, 8, 1])
branches = [
    ("MIN1", [5, 7, 2]),
    ("MIN2", [9, 4, 6]),
    ("MIN3", [3, 8, 1])
]

min_nodes = []
for b_name, leaves in branches:
    leaf_nodes = [Node(f"Лист({v})", value=v) for v in leaves]
    min_nodes.append(Node(b_name, children=leaf_nodes))

root = Node("MAX (корень)", children=min_nodes)

print("=== 1. ОЦЕНКА УЗЛОВ MIN (УРОВЕНЬ 1) ===")
min_values = []
for node, (b_name, leaves) in zip(min_nodes, branches):
    val, path = minimax(node, depth=1, maximizing=False)
    min_values.append((b_name, val))
    print(f"  Узел {b_name}: листья {leaves} -> min = {val} (выбор MIN: {' -> '.join(path)})")

print("\n=== 2. ОЦЕНКА КОРНЯ MAX И ОПТИМАЛЬНЫЙ ХОД ===")
root_val, opt_path = minimax(root, depth=2, maximizing=True)
print(f"  Доступные значения от детей MIN: {[v for _, v in min_values]}")
print(f"  Значение корня MAX = max({', '.join(str(v) for _, v in min_values)}) = {root_val}")
print(f"  Оптимальный ход MAX: выбрать поддерево {opt_path[1]}")
print(f"  Последовательность оптимального выбора: {' -> '.join(opt_path)}")
print("\nПояснение: MAX выбирает MIN2, так как даже при наилучшем ответе противника (MIN)")
print(f"гарантированная оценка в MIN2 равна {root_val}, что выше, чем в MIN1 (2) и MIN3 (1).")
