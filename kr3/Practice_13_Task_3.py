# Практическая работа № 13. Задание 3
# Игра 3x3: поиск чистых NE, проверка доминирования и смешанные равновесия Нэша

import numpy as np


def find_pure_ne(matrix):
    # Поиск всех чистых равновесий Нэша перебором клеток n x m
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


def find_strictly_dominated(matrix, row_names, col_names):
    # Проверка существования строго доминируемых чистых стратегий
    n = len(matrix)
    m = len(matrix[0])
    dom_rows = []
    for j in range(n):
        for i in range(n):
            if i != j and all(matrix[i][c][0] > matrix[j][c][0] for c in range(m)):
                dom_rows.append((row_names[j], row_names[i]))
    dom_cols = []
    for j in range(m):
        for i in range(m):
            if i != j and all(matrix[r][i][1] > matrix[r][j][1] for r in range(n)):
                dom_cols.append((col_names[j], col_names[i]))
    return dom_rows, dom_cols


def find_mixed_ne_2x2(A, B=None):
    # Вычисление смешанного NE для игры 2x2 по принципу безразличия
    if B is None:
        B = [[A[0][0], A[1][0]], [A[0][1], A[1][1]]]
    a, b = A[0]
    c, d = A[1]
    denom_q = (b - d) + (c - a)

    a2, b2 = B[0]
    c2, d2 = B[1]
    denom_p = (a2 - b2) + (d2 - c2)

    if denom_q == 0 or denom_p == 0:
        return None
    q = (b - d) / denom_q
    p = (d2 - c2) / denom_p
    if 0 < p < 1 and 0 < q < 1:
        return (p, 1 - p), (q, 1 - q)
    return None


def expected_payoffs(matrix, p_vec, q_vec):
    # Ожидаемый выигрыш обоих игроков для произвольных смешанных стратегий p и q
    u1 = 0.0
    u2 = 0.0
    for i, pi in enumerate(p_vec):
        for j, qj in enumerate(q_vec):
            u1 += pi * qj * matrix[i][j][0]
            u2 += pi * qj * matrix[i][j][1]
    return u1, u2


# Матрица 3x3 из задания 3:
#            Left     Center   Right
# Top    |  (5, 5)    (0, 3)   (4, 2)
# Middle |  (3, 0)    (4, 4)   (1, 5)
# Bottom |  (2, 4)    (5, 1)   (3, 3)
row_names = ["Top", "Middle", "Bottom"]
col_names = ["Left", "Center", "Right"]
matrix = [
    [(5, 5), (0, 3), (4, 2)],
    [(3, 0), (4, 4), (1, 5)],
    [(2, 4), (5, 1), (3, 3)]
]

print("=== 1. ПОИСК ЧИСТЫХ РАВНОВЕСИЙ НЭША (3x3) ===")
pure_ne = find_pure_ne(matrix)
for i in range(3):
    for j in range(3):
        br1 = all(matrix[i][j][0] >= matrix[k][j][0] for k in range(3))
        br2 = all(matrix[i][j][1] >= matrix[i][k][1] for k in range(3))
        if br1 or br2:
            mark = " <-- ЧИСТОЕ NE" if (br1 and br2) else ""
            print(f"  ({row_names[i]:6s}, {col_names[j]:6s}) = {matrix[i][j]} | "
                  f"BR_A={str(br1):5s}, BR_B={str(br2):5s}{mark}")
print("Итог по чистым NE:", [(row_names[i], col_names[j], matrix[i][j]) for i, j in pure_ne])

print("\n=== 2. ПРОВЕРКА СТРОГО ДОМИНИРУЕМЫХ СТРАТЕГИЙ ===")
dom_r, dom_c = find_strictly_dominated(matrix, row_names, col_names)
print("  Строго доминируемые строки (игрок A):", dom_r if dom_r else "отсутствуют")
print("  Строго доминируемые столбцы (игрок B):", dom_c if dom_c else "отсутствуют")
print("  Замечание: ни одна чистая стратегия не доминируется строго другой.")
print("  Тем не менее, можно рассмотреть подматрицу 2x2 {Top, Middle} x {Left, Center}")
print("  (при нулевой вероятности для Bottom и Right) и проверить, является ли её")
print("  смешанное равновесие устойчивым во всей игре 3x3.")

print("\n=== 3. СМЕШАННОЕ РАВНОВЕСИЕ НА ПОДМАТРИЦЕ 2x2 {Top, Middle} x {Left, Center} ===")
A_sub = [[matrix[0][0][0], matrix[0][1][0]], [matrix[1][0][0], matrix[1][1][0]]]
B_sub = [[matrix[0][0][1], matrix[0][1][1]], [matrix[1][0][1], matrix[1][1][1]]]
res_2x2 = find_mixed_ne_2x2(A_sub, B_sub)
if res_2x2:
    (p1, p2), (q1, q2) = res_2x2
    p_full = [p1, p2, 0.0]
    q_full = [q1, q2, 0.0]
    u1, u2 = expected_payoffs(matrix, p_full, q_full)
    print(f"  Стратегия игрока A: Top = {p1:.4f} (2/3), Middle = {p2:.4f} (1/3), Bottom = 0")
    print(f"  Стратегия игрока B: Left = {q1:.4f} (2/3), Center = {q2:.4f} (1/3), Right = 0")
    print(f"  Ожидаемые выигрыши: u_A = {u1:.4f} (10/3), u_B = {u2:.4f} (10/3)")

    # Проверка, не выгодно ли отклониться в 3-ю стратегию Bottom / Right
    u_bottom = sum(q_full[j] * matrix[2][j][0] for j in range(3))
    u_right = sum(p_full[i] * matrix[i][2][1] for i in range(3))
    print(f"  Проверка отклонения: u_A(Bottom) = {u_bottom:.4f} <= {u1:.4f}; "
          f"u_B(Right) = {u_right:.4f} <= {u2:.4f}")
    print("  Вывод: отклонение невыгодно -> это настоящее смешанное NE всей игры 3x3!")

print("\n=== 4. ДОПОЛНИТЕЛЬНО: ПОЛНОСТЬЮ СМЕШАННОЕ РАВНОВЕСИЕ 3x3 ===")
# Решаем систему уравнений безразличия для всех трёх стратегий
A_np = np.array([[c[0] for c in row] for row in matrix], dtype=float)
B_np = np.array([[c[1] for c in row] for row in matrix], dtype=float)
M_q = np.vstack([A_np[0] - A_np[2], A_np[1] - A_np[2], np.ones(3)])
M_p = np.vstack([B_np[:, 0] - B_np[:, 2], B_np[:, 1] - B_np[:, 2], np.ones(3)])
q3 = np.linalg.solve(M_q, [0.0, 0.0, 1.0])
p3 = np.linalg.solve(M_p, [0.0, 0.0, 1.0])
u1_3, u2_3 = expected_payoffs(matrix, p3, q3)
print(f"  Стратегия игрока A: ({p3[0]:.2f}, {p3[1]:.2f}, {p3[2]:.2f})")
print(f"  Стратегия игрока B: ({q3[0]:.2f}, {q3[1]:.2f}, {q3[2]:.2f})")
print(f"  Ожидаемые выигрыши: u_A = {u1_3:.2f}, u_B = {u2_3:.2f}")
