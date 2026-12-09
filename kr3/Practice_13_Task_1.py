# Практическая работа № 13. Задание 1
# Поиск чистых и смешанных равновесий Нэша в игре 2x2

def find_pure_ne(matrix):
    # matrix[i][j] = (u1, u2) — выигрыши игроков A и B
    n = len(matrix)
    m = len(matrix[0])
    ne_list = []
    for i in range(n):
        for j in range(m):
            br1 = all(matrix[i][j][0] >= matrix[k][j][0] for k in range(n))
            br2 = all(matrix[i][j][1] >= matrix[i][k][1] for k in range(m))
            if br1 and br2:
                ne_list.append((i, j))
    return ne_list


def find_dominant_strategies(matrix, row_names, col_names):
    # Поиск строго доминирующих стратегий для игроков A и B
    n = len(matrix)
    m = len(matrix[0])
    dom_a = []
    for i in range(n):
        for k in range(n):
            if i != k and all(matrix[i][j][0] > matrix[k][j][0] for j in range(m)):
                dom_a.append((row_names[i], row_names[k]))
    dom_b = []
    for j in range(m):
        for k in range(m):
            if j != k and all(matrix[i][j][1] > matrix[i][k][1] for i in range(n)):
                dom_b.append((col_names[j], col_names[k]))
    return dom_a, dom_b


def find_mixed_ne_2x2(A, B=None):
    # Принцип безразличия для игры 2x2.
    # Если B не передана, предполагается симметричная игра (B = A^T).
    # q — вероятность 1-й стратегии игрока B (делает безразличным игрока A)
    # p — вероятность 1-й стратегии игрока A (делает безразличным игрока B)
    if B is None:
        B = [[A[0][0], A[1][0]], [A[0][1], A[1][1]]]

    a, b = A[0]
    c, d = A[1]
    denom_q = (b - d) + (c - a)

    a2, b2 = B[0]
    c2, d2 = B[1]
    # Безразличие B: p*a2 + (1-p)*c2 = p*b2 + (1-p)*d2 -> p*(a2 - b2 - c2 + d2) = d2 - c2
    denom_p = (a2 - b2) + (d2 - c2)

    q = (b - d) / denom_q if denom_q != 0 else None
    p = (d2 - c2) / denom_p if denom_p != 0 else None

    if p is not None and q is not None and 0 < p < 1 and 0 < q < 1:
        return (p, 1 - p), (q, 1 - q), (p, q)
    return None, None, (p, q)


# Матрица выигрышей из задания 1:
#          B1        B2
# A1 |   (4, 3)    (1, 4)
# A2 |   (3, 1)    (2, 2)
row_names = ["A1 (стратегия 1)", "A2 (стратегия 2)"]
col_names = ["B1 (стратегия 1)", "B2 (стратегия 2)"]
matrix = [
    [(4, 3), (1, 4)],
    [(3, 1), (2, 2)]
]

print("=== 1. ПРОВЕРКА ВСЕХ КЛЕТОК НА ЛУЧШИЕ ОТВЕТЫ И ЧИСТЫЕ NE ===")
for i in range(2):
    for j in range(2):
        br1 = all(matrix[i][j][0] >= matrix[k][j][0] for k in range(2))
        br2 = all(matrix[i][j][1] >= matrix[i][k][1] for k in range(2))
        status = "ЧИСТОЕ NE" if (br1 and br2) else "не NE"
        print(f"  ({row_names[i]}, {col_names[j]}) = {matrix[i][j]} | "
              f"BR для A: {'Да' if br1 else 'Нет'}, BR для B: {'Да' if br2 else 'Нет'} -> {status}")

pure_ne = find_pure_ne(matrix)
print("Найденные чистые NE:", [(row_names[i], col_names[j], matrix[i][j]) for i, j in pure_ne])

print("\n=== 2. ПРОВЕРКА ДОМИНИРУЮЩИХ СТРАТЕГИЙ ===")
dom_a, dom_b = find_dominant_strategies(matrix, row_names, col_names)
print("  Игрок A:", dom_a if dom_a else "строго доминирующих стратегий нет")
print("  Игрок B:", dom_b if dom_b else "строго доминирующих стратегий нет")
if dom_b:
    print("  Упрощение игры: удаляем строго доминируемую стратегию B1.")
    print("  Остаётся столбец B2: (A1, B2)=(1, 4) и (A2, B2)=(2, 2).")
    print("  В упрощённой игре A выбирает A2 (2 > 1) -> единственное решение (A2, B2) = (2, 2).")

print("\n=== 3. ПРОВЕРКА СМЕШАННОГО РАВНОВЕСИЯ (ПРИНЦИП БЕЗРАЗЛИЧИЯ) ===")
A_mat = [[cell[0] for cell in row] for row in matrix]
B_mat = [[cell[1] for cell in row] for row in matrix]
sigma_a, sigma_b, (p_raw, q_raw) = find_mixed_ne_2x2(A_mat, B_mat)

print(f"  Из безразличия игрока A: q = (1 - 2) / ((1 - 2) + (3 - 4)) = -1 / -2 = {q_raw}")
print(f"  Из безразличия игрока B: 3p + 1(1-p) = 4p + 2(1-p) -> 2p + 1 = 2p + 2 -> решений нет (p = {p_raw})")
if sigma_a is None:
    print("  Итог: полностью смешанного NE в игре НЕ существует, так как B2 строго доминирует B1.")
    print("  Единственное равновесие Нэша — чистое: (A2, B2) с выигрышами (2, 2).")
else:
    print(f"  Смешанное NE: sigma_A = {sigma_a}, sigma_B = {sigma_b}")
