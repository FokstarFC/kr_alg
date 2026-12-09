# Практическая работа № 12. Задание 2
# Альфа-бета-отсечение на дереве игры и сравнение с обычным минимаксом

def minimax_count(tree):
    # Обычный минимакс с подсчётом просмотренных листьев
    visited = 0
    best = -float('inf')
    best_branch = -1
    for i, branch in enumerate(tree):
        min_val = float('inf')
        for leaf in branch:
            visited += 1
            if leaf < min_val:
                min_val = leaf
        if min_val > best:
            best = min_val
            best_branch = i + 1
    return best, best_branch, visited


def alphabeta_trace(tree):
    # Альфа-бета-отсечение (обход слева направо) с подробной трассировкой
    alpha = -float('inf')
    beta = float('inf')
    best = -float('inf')
    best_branch = -1
    visited = 0
    pruned_leaves = []

    print(f"Старт в корне MAX: alpha = -inf, beta = +inf")

    for i, branch in enumerate(tree, start=1):
        print(f"\nВход в узел MIN{i} (листья {branch}) с alpha = {alpha}, beta = +inf:")
        local_beta = beta
        val = float('inf')

        for j, leaf in enumerate(branch):
            visited += 1
            val = min(val, leaf)
            local_beta = min(local_beta, val)
            print(f"  Лист {leaf}: value = {val}, beta = {local_beta} (alpha = {alpha})")
            if alpha >= local_beta:
                skipped = branch[j + 1:]
                if skipped:
                    pruned_leaves.extend([(f"MIN{i}", s) for s in skipped])
                    print(f"  >>> ОТСЕЧЕНИЕ (alpha={alpha} >= beta={local_beta})! "
                          f"Отброшены листья: {skipped}")
                else:
                    print(f"  >>> Условие отсечения (alpha={alpha} >= beta={local_beta}) на последнем листе.")
                break

        if val > best:
            best = val
            best_branch = i
        alpha = max(alpha, best)
        print(f"Выход из MIN{i}: возвращено {val}. В корне MAX обновлено: best = {best}, alpha = {alpha}")

    return best, best_branch, visited, pruned_leaves


# Дерево игры из задания 2:
# MAX -> MIN1([4, 8, 6]), MIN2([2, 9, 5]), MIN3([7, 3, 8])
tree = [
    [4, 8, 6],
    [2, 9, 5],
    [7, 3, 8]
]

total_leaves = sum(len(b) for b in tree)

print("=== 1. ПОШАГОВОЕ АЛЬФА-БЕТА-ОТСЕЧЕНИЕ ===")
ab_val, ab_branch, ab_visited, pruned = alphabeta_trace(tree)

print("\n=== 2. СРАВНЕНИЕ С ОБЫЧНЫМ МИНИМАКСОМ ===")
mm_val, mm_branch, mm_visited = minimax_count(tree)
saved = mm_visited - ab_visited
saved_pct = (saved / total_leaves) * 100

print(f"  Обычный минимакс:     значение корня = {mm_val}, оптимальная ветвь = MIN{mm_branch}, просмотрено листьев = {mm_visited}/{total_leaves}")
print(f"  Альфа-бета-отсечение: значение корня = {ab_val}, оптимальная ветвь = MIN{ab_branch}, просмотрено листьев = {ab_visited}/{total_leaves}")
print(f"  Значения корня совпадают? {'Да' if mm_val == ab_val else 'Нет'}")
print(f"  Отсечено листьев: {len(pruned)} ({saved_pct:.1f}% экономии)")
print(f"  Список отсечённых листьев: {pruned}")

# Проверка влияния порядка обхода листьев (например, если в MIN3 порядок [3, 7, 8])
print("\n=== 3. ВЛИЯНИЕ ПОРЯДКА ОБХОДА ЛИСТЬЕВ ===")
best_order_tree = [[4, 8, 6], [2, 9, 5], [3, 7, 8]]
# Тихий подсчёт для переупорядоченного дерева
alpha = -float('inf')
v_reordered = 0
for branch in best_order_tree:
    val = float('inf')
    for leaf in branch:
        v_reordered += 1
        val = min(val, leaf)
        if alpha >= val:
            break
    alpha = max(alpha, val)
print(f"  При перестановке в MIN3 на [3, 7, 8]: просмотрено всего {v_reordered}/{total_leaves} листьев (отсечено {total_leaves - v_reordered}).")
print("  Чем раньше встречаются плохие для MAX листья в узлах MIN, тем быстрее срабатывает alpha >= beta.")
