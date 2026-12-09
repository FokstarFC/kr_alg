# Практическая работа № 13. Задание 2
# Анализ игры с доминирующей стратегией, удаление доминируемых стратегий и Парето-оптимальность

def find_pure_ne(matrix):
    n = len(matrix)
    m = len(matrix[0])
    ne = []
    for i in range(n):
        for j in range(m):
            br1 = all(matrix[i][j][0] >= matrix[k][j][0] for k in range(n))
            br2 = all(matrix[i][j][1] >= matrix[i][k][1] for k in range(m))
            if br1 and br2:
                ne.append((i, j))
    return ne


def is_pareto_optimal(matrix, i, j):
    # Профиль (x, y) Парето-оптимален, если нет другого профиля (x', y'),
    # где x' >= x, y' >= y и хотя бы одно неравенство строгое
    x, y = matrix[i][j]
    dominating = []
    for r in range(len(matrix)):
        for c in range(len(matrix[0])):
            x2, y2 = matrix[r][c]
            if x2 >= x and y2 >= y and (x2 > x or y2 > y):
                dominating.append((r, c, (x2, y2)))
    return len(dominating) == 0, dominating


# Матрица выигрышей из задания 2:
#        B: L     B: R
# A: L | (3, 3)  (0, 5)
# A: R | (5, 0)  (1, 1)
rows = ["L", "R"]
cols = ["L", "R"]
matrix = [
    [(3, 3), (0, 5)],
    [(5, 0), (1, 1)]
]

print("=== 1. ПОИСК ДОМИНИРУЮЩИХ СТРАТЕГИЙ ===")
# Проверка для игрока A
for i in range(2):
    other = 1 - i
    if all(matrix[i][j][0] > matrix[other][j][0] for j in range(2)):
        print(f"  Игрок A: стратегия {rows[i]} строго доминирует {rows[other]} "
              f"({matrix[i][0][0]} > {matrix[other][0][0]} при B:L и "
              f"{matrix[i][1][0]} > {matrix[other][1][0]} при B:R).")

# Проверка для игрока B
for j in range(2):
    other = 1 - j
    if all(matrix[i][j][1] > matrix[i][other][1] for i in range(2)):
        print(f"  Игрок B: стратегия {cols[j]} строго доминирует {cols[other]} "
              f"({matrix[0][j][1]} > {matrix[0][other][1]} при A:L и "
              f"{matrix[1][j][1]} > {matrix[1][other][1]} при A:R).")

print("\n=== 2. УПРОЩЕНИЕ ИГРЫ (УДАЛЕНИЕ ДОМИНИРУЕМЫХ СТРАТЕГИЙ) ===")
# Удаляем строго доминируемые стратегии L у игрока A и L у игрока B
reduced_rows = ["R"]
reduced_cols = ["R"]
reduced_matrix = [[matrix[1][1]]]
print(f"  Удалена строка A: L и столбец B: L.")
print(f"  Упрощённая матрица 1x1: (A:{reduced_rows[0]}, B:{reduced_cols[0]}) = {reduced_matrix[0][0]}")

print("\n=== 3. РАВНОВЕСИЯ НЭША В УПРОЩЁННОЙ И ИСХОДНОЙ ИГРЕ ===")
ne_orig = find_pure_ne(matrix)
ne_red = find_pure_ne(reduced_matrix)
print("  NE в упрощённой игре:", [(reduced_rows[i], reduced_cols[j], reduced_matrix[i][j]) for i, j in ne_red])
print("  NE в исходной игре:  ", [(rows[i], cols[j], matrix[i][j]) for i, j in ne_orig])
print("  Совпадают ли равновесия? Да, (R, R) = (1, 1) — единственное NE обеих игр.")

print("\n=== 4. ПРОВЕРКА ПАРЕТО-ОПТИМАЛЬНОСТИ ===")
for i in range(2):
    for j in range(2):
        ok, dom = is_pareto_optimal(matrix, i, j)
        if ok:
            print(f"  Профиль ({rows[i]}, {cols[j]}) = {matrix[i][j]}: Парето-оптимален")
        else:
            dom_str = ", ".join(f"({rows[r]}, {cols[c]})={val}" for r, c, val in dom)
            print(f"  Профиль ({rows[i]}, {cols[j]}) = {matrix[i][j]}: НЕ Парето-оптимален (лучше для обоих: {dom_str})")

print("\nВывод: данная игра является классической «Дилеммой заключённого».")
print("Равновесие Нэша (R, R) с выигрышем (1, 1) не Парето-оптимально,")
print("поскольку профиль (L, L) даёт (3, 3), что строго лучше для обоих игроков.")
