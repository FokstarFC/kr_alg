# Практическая работа № 6. Задание 3
# Арбитраж валют с помощью алгоритма Беллмана–Форда

import math

currencies = ['USD', 'EUR', 'GBP', 'JPY']
n = len(currencies)
curr_to_id = {c: i for i, c in enumerate(currencies)}

# Заданные курсы обмена валют (u -> v, rate)
rates = [
    ('USD', 'EUR', 0.85),
    ('EUR', 'GBP', 1.15),
    ('USD', 'JPY', 145.0),
    ('JPY', 'GBP', 0.0075),
    ('GBP', 'USD', 1.05)
]

# Преобразуем курсы в веса рёбер: weight = -log(rate)
# Произведение курсов > 1 превращается в сумму весов < 0 (отрицательный цикл)
edges = []
for u, v, rate in rates:
    u_id = curr_to_id[u]
    v_id = curr_to_id[v]
    w = -math.log(rate)
    edges.append((u_id, v_id, w, rate))

# Инициализация для Беллмана-Форда с нулевыми весами (поиск цикла в любой компоненте)
dist = [0.0] * n
prev = [None] * n

# n - 1 итераций релаксации
for _ in range(n - 1):
    for u, v, w, _ in edges:
        if dist[u] + w < dist[v]:
            dist[v] = dist[u] + w
            prev[v] = u

# Проверка n-й итерации на наличие отрицательного цикла
neg_node = None
for u, v, w, _ in edges:
    if dist[u] + w < dist[v]:
        neg_node = v
        break

print("=== РЕЗУЛЬТАТЫ ПОИСКА ВАЛЮТНОГО АРБИТРАЖА ===")
if neg_node is not None:
    print("Обнаружена арбитражная возможность (найден отрицательный цикл в логарифмических весах)!")
    
    # Чтобы гарантированно оказаться внутри цикла, отматываем n шагов назад
    curr = neg_node
    for _ in range(n):
        curr = prev[curr]
    
    # Восстанавливаем вершины цикла
    cycle = [curr]
    p = prev[curr]
    while p != curr:
        cycle.append(p)
        p = prev[p]
    cycle.append(curr)
    cycle.reverse()
    
    cycle_names = [currencies[idx] for idx in cycle]
    print(f"\nНайденный арбитражный цикл: {' -> '.join(cycle_names)}")
    
    # Расчёт итоговой прибыли при стартовом капитале 1000 единиц
    start_capital = 1000.0
    mult = 1.0
    print("\nПошаговый обмен валюты:")
    current_amount = start_capital
    for i in range(len(cycle) - 1):
        u_name, v_name = cycle_names[i], cycle_names[i+1]
        step_rate = 1.0
        for u_r, v_r, r in rates:
            if u_r == u_name and v_r == v_name:
                step_rate = r
                break
        current_amount *= step_rate
        mult *= step_rate
        print(f"  {u_name} -> {v_name}: курс {step_rate}, сумма после конвертации = {current_amount:.4f} {v_name}")
        
    final_capital = start_capital * mult
    profit = final_capital - start_capital
    print(f"\nСтартовый капитал:  {start_capital:.2f} {cycle_names[0]}")
    print(f"Итоговый капитал:   {final_capital:.2f} {cycle_names[0]}")
    print(f"Чистая прибыль:     {profit:.2f} {cycle_names[0]} (+{(mult - 1.0) * 100:.2f}%)")
else:
    print("Арбитражных возможностей не найдено.")
