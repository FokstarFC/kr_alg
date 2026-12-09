# Практическая работа № 14. Задание 2
# Задача торга (Nash Bargaining): аналитический расчёт и построение графика

from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np


def nash_bargaining(M, d):
    # Решение Нэша для линейного переговорного множества u1 + u2 <= M:
    # max (u1 - d1) * (u2 - d2) при u1 + u2 = M
    d1, d2 = d
    u1 = (M + d1 - d2) / 2.0
    u2 = (M - d1 + d2) / 2.0
    product = (u1 - d1) * (u2 - d2)
    return u1, u2, product


M = 8
cases = [
    ("Основная задача: d = (1, 1)", (1, 1)),
    ("Дополнительно 1: d = (2, 2)", (2, 2)),
    ("Дополнительно 2: d = (3, 1)", (3, 1)),
]

print("=== 1. РЕШЕНИЕ ЗАДАЧИ ТОРГА ПО НЭШУ (M = 8) ===")
results = []
for label, d in cases:
    u1, u2, prod = nash_bargaining(M, d)
    results.append((label, d, u1, u2, prod))
    eff_ok = abs((u1 + u2) - M) < 1e-9
    ir_ok = (u1 >= d[0]) and (u2 >= d[1])
    print(f"  {label}:")
    print(f"    u1* = ({M} + {d[0]} - {d[1]}) / 2 = {u1:.2f},  u2* = ({M} - {d[0]} + {d[1]}) / 2 = {u2:.2f}")
    print(f"    Произведение излишков (u1 - d1)*(u2 - d2) = ({u1 - d[0]:.2f})*({u2 - d[1]:.2f}) = {prod:.2f}")
    print(f"    Эффективность (u1+u2={u1 + u2:.2f}=={M}): {'Да' if eff_ok else 'Нет'}; "
          f"Индив. рациональность (u>=d): {'Да' if ir_ok else 'Нет'}")

print("\n=== 2. ПРОВЕРКА МАКСИМУМА ПРОИЗВЕДЕНИЯ ИЗЛИШКОВ ДЛЯ d = (1, 1) ===")
d1, d2 = 1, 1
for u1_test in [1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 7.0]:
    u2_test = M - u1_test
    val = (u1_test - d1) * (u2_test - d2)
    mark = " <-- МАКСИМУМ (решение Нэша)" if u1_test == 4.0 else ""
    print(f"  u1 = {u1_test:.1f}, u2 = {u2_test:.1f} -> (u1-1)(u2-1) = {val:.1f}{mark}")

# Построение графика переговорного множества, границы Парето и решений Нэша
fig, ax = plt.subplots(figsize=(7.2, 5.6), dpi=150)

# Переговорное множество u1 >= 0, u2 >= 0, u1 + u2 <= 8
triangle_x = [0, M, 0]
triangle_y = [0, 0, M]
ax.fill(triangle_x, triangle_y, color='#D6EEF8', alpha=0.75, label='Переговорное множество (u₁ + u₂ ≤ 8)')
ax.plot([0, M, 0, 0], [0, 0, M, 0], color='#555555', linewidth=1.6)

# Граница Парето (индивидуально рациональная часть для d=(1,1): u1 in [1, 7])
ax.plot([1, 7], [7, 1], color='#1B4F9C', linewidth=3.0, label='Граница Парето (u₁ + u₂ = 8, u ≥ d)')

# Гипербола уровня (u1 - 1)(u2 - 1) = 9
u1_curve = np.linspace(1.6, 7.8, 300)
u2_curve = 1.0 + 9.0 / (u1_curve - 1.0)
mask = u2_curve <= 8.5
ax.plot(u1_curve[mask], u2_curve[mask], '--', color='#2E8B57', linewidth=1.5,
        label='Линия уровня (u₁−1)(u₂−1) = 9')

# Точка разногласия d = (1, 1) и решение Нэша (4, 4)
ax.scatter([1], [1], color='#D62728', s=110, zorder=5, label='Точка разногласия d = (1, 1)')
ax.scatter([4], [4], color='#2CA02C', s=130, marker='*', zorder=6, label='Решение Нэша u* = (4, 4)')
ax.annotate('d = (1, 1)', (1, 1), xytext=(1.25, 0.7), fontsize=10, fontweight='bold', color='#B22222')
ax.annotate('u* = (4, 4)', (4, 4), xytext=(4.25, 4.25), fontsize=10, fontweight='bold', color='#1E7A1E')

# Дополнительно отметим несимметричный случай d = (3, 1) -> u* = (5, 3)
ax.scatter([3], [1], color='#FF7F0E', s=75, zorder=5, label='Доп. случай: d = (3, 1) → u* = (5, 3)')
ax.scatter([5], [3], color='#FF7F0E', s=110, marker='*', zorder=6)
ax.plot([3, 5], [1, 3], ':', color='#FF7F0E', linewidth=1.3)
ax.annotate('(3, 1)', (3, 1), xytext=(3.15, 0.65), fontsize=9, color='#CC6600')
ax.annotate('(5, 3)', (5, 3), xytext=(5.2, 3.2), fontsize=9, color='#CC6600')

ax.set_xlim(-0.3, 8.6)
ax.set_ylim(-0.3, 8.6)
ax.set_xlabel('Выигрыш игрока 1 (u₁)', fontsize=11)
ax.set_ylabel('Выигрыш игрока 2 (u₂)', fontsize=11)
ax.set_title('Задача торга: переговорное множество, граница Парето и решение Нэша', fontsize=11, fontweight='bold')
ax.grid(True, linestyle='--', alpha=0.45)
ax.legend(loc='upper right', fontsize=8.5, framealpha=0.95)
plt.tight_layout()

img_dir = Path(__file__).resolve().parent / 'images'
img_dir.mkdir(exist_ok=True)
out_path = img_dir / 'task_14_2_bargaining.png'
plt.savefig(out_path)
plt.close()
print(f"\nГрафик переговорного множества сохранён в файл: {out_path.name}")
