# Практическая работа № 14. Задание 3
# Кооперативная игра с 4 игроками: вычисление значения Шепли, проверка ядра и диаграмма

from itertools import combinations
from math import factorial
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt


def shapley_value(players, v):
    # Формула Шепли: phi_i = sum_{S subset N\{i}} |S|!(n-|S|-1)!/n! * (v(S U {i}) - v(S))
    n = len(players)
    phi = {p: 0.0 for p in players}
    for p in players:
        others = [q for q in players if q != p]
        for k in range(n):
            coef = factorial(k) * factorial(n - k - 1) / factorial(n)
            for subset in combinations(others, k):
                S = frozenset(subset)
                marginal = v[S | {p}] - v[S]
                phi[p] += coef * marginal
    return phi


def check_core(phi, v):
    # Проверка принадлежности распределения ядру игры:
    # 1) Эффективность: sum(phi) == v(N)
    # 2) Коалиционная рациональность: для всех непустых S, sum_{i in S} phi_i >= v(S)
    violations = []
    checks = []
    for S, val in v.items():
        if not S:
            continue
        s_sum = sum(phi[p] for p in S)
        ok = s_sum >= val - 1e-9
        checks.append((sorted(S), s_sum, val, ok))
        if not ok:
            violations.append((sorted(S), s_sum, val))
    return len(violations) == 0, checks, violations


players = ['A', 'B', 'C', 'D']
v = {
    frozenset(): 0,
    frozenset(['A']): 5,
    frozenset(['B']): 3,
    frozenset(['C']): 2,
    frozenset(['D']): 1,
    frozenset(['A', 'B']): 10,
    frozenset(['A', 'C']): 9,
    frozenset(['A', 'D']): 8,
    frozenset(['B', 'C']): 6,
    frozenset(['B', 'D']): 5,
    frozenset(['C', 'D']): 4,
    frozenset(['A', 'B', 'C']): 14,
    frozenset(['A', 'B', 'D']): 13,
    frozenset(['A', 'C', 'D']): 12,
    frozenset(['B', 'C', 'D']): 11,
    frozenset(['A', 'B', 'C', 'D']): 20,
}

phi = shapley_value(players, v)
total_phi = sum(phi.values())
v_grand = v[frozenset(players)]

print("=== 1. ВЫЧИСЛЕНИЕ ЗНАЧЕНИЙ ШЕПЛИ ДЛЯ 4 ИГРОКОВ ===")
for p in players:
    print(f"  phi({p}) = {phi[p]:.2f} ({phi[p] / v_grand * 100:.2f}% от общего выигрыша)")

print("\n=== 2. ПРОВЕРКА АКСИОМЫ ЭФФЕКТИВНОСТИ ===")
print(f"  Сумма значений Шепли: {' + '.join(f'{phi[p]:.2f}' for p in players)} = {total_phi:.2f}")
print(f"  Выигрыш большой коалиции v(A,B,C,D) = {v_grand}")
print(f"  Эффективность выполняется? {'Да' if abs(total_phi - v_grand) < 1e-9 else 'Нет'}")

print("\n=== 3. ПРОВЕРКА ПРИНАДЛЕЖНОСТИ РАСПРЕДЕЛЕНИЯ ШЕПЛИ ЯДРУ ИГРЫ ===")
in_core, checks, violations = check_core(phi, v)
for coal, s_sum, val, ok in checks:
    c_str = '{' + ','.join(coal) + '}'
    margin = s_sum - val
    print(f"  Коалиция {c_str:9s}: сумма phi = {s_sum:5.2f} >= v(S) = {val:2d} "
          f"(запас = {margin:+5.2f}) -> {'OK' if ok else 'НАРУШЕНО'}")

if in_core:
    print("\nИтог: распределение Шепли (7.25, 5.25, 4.25, 3.25) ЛЕЖИТ В ЯДРЕ игры!")
    print("Ни одна коалиция не может улучшить свой результат, выйдя из большой коалиции.")
else:
    print("\nИтог: распределение Шепли НЕ лежит в ядре. Нарушения:", violations)

# Построение столбчатой диаграммы распределения Шепли
fig, ax = plt.subplots(figsize=(6.8, 4.6), dpi=150)
colors = ['#E76F51', '#2A9D8F', '#457B9D', '#E9C46A']
vals = [phi[p] for p in players]
bars = ax.bar([f'Игрок {p}' for p in players], vals, color=colors, edgecolor='#222222', linewidth=1.3, width=0.55)

for bar, val in zip(bars, vals):
    ax.text(bar.get_x() + bar.get_width() / 2, val + 0.25, f'{val:.2f}',
            ha='center', va='bottom', fontsize=11, fontweight='bold', color='#1B365D')

ax.set_ylim(0, max(vals) + 1.5)
ax.set_ylabel('Значение Шепли φᵢ', fontsize=11)
ax.set_title('Распределение общего выигрыша (v(N) = 20) по значению Шепли', fontsize=11, fontweight='bold')
ax.grid(axis='y', linestyle='--', alpha=0.45)
plt.tight_layout()

img_dir = Path(__file__).resolve().parent / 'images'
img_dir.mkdir(exist_ok=True)
out_path = img_dir / 'task_14_3_shapley.png'
plt.savefig(out_path)
plt.close()
print(f"\nСтолбчатая диаграмма сохранена в файл: {out_path.name}")
