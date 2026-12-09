# Практическая работа № 11. Задание 2
# Игра Ним с четырьмя кучками (2, 3, 4, 5): проверка всех ходов и симуляция

def xor_all(heaps):
    res = 0
    for h in heaps:
        res ^= h
    return res


def optimal_move(heaps):
    # Если позиция выигрышная (XOR != 0), делаем выигрышный ход (сводим XOR к 0).
    # Если проигрышная (XOR == 0), выигрышного хода нет — берём 1 камень из первой непустой кучки.
    x = xor_all(heaps)
    if x != 0:
        for i, h in enumerate(heaps):
            target = h ^ x
            if target < h:
                return i, h - target, True
    # Проигрышная позиция: вынужденный ход
    for i, h in enumerate(heaps):
        if h > 0:
            return i, 1, False
    return None


heaps = [2, 3, 4, 5]
x0 = xor_all(heaps)

print("=== 1. АНАЛИЗ ИСХОДНОЙ ПОЗИЦИИ (2, 3, 4, 5) ===")
for i, h in enumerate(heaps, start=1):
    print(f"  Кучка {i}: {h} = {h:03b} (2)")
print(f"  XOR = {x0} = {x0:03b} (2)")
print("Позиция ПРОИГРЫШНАЯ (P-позиция) для первого игрока (выигрывает второй)."
      if x0 == 0 else "Позиция ВЫИГРЫШНАЯ для первого игрока.")

print("\n=== 2. ПРОВЕРКА ВСЕХ ВОЗМОЖНЫХ ХОДОВ ПЕРВОГО ИГРОКА ===")
all_lead_to_win = True
total_moves = 0

for i, h in enumerate(heaps):
    for take in range(1, h + 1):
        total_moves += 1
        after = heaps.copy()
        after[i] -= take
        x_after = xor_all(after)
        is_win_for_second = (x_after != 0)
        if not is_win_for_second:
            all_lead_to_win = False
        reply_idx, reply_take, _ = optimal_move(after)
        print(f"  Ход {total_moves:2d}: взять {take} из кучки {i + 1} -> {tuple(after)}, "
              f"XOR={x_after} (выигрыш для 2-го: {'Да' if is_win_for_second else 'Нет'}, "
              f"ответ: -{reply_take} из кучки {reply_idx + 1})")

print(f"\nПроверено ходов: {total_moves}.")
print("Подтверждение:", "ВСЕ ходы первого игрока ведут в выигрышную позицию для второго!"
      if all_lead_to_win else "Найден ход с XOR = 0.")

print("\n=== 3. СИМУЛЯЦИЯ ИГРЫ (КОМПЬЮТЕР ПРОТИВ КОМПЬЮТЕРА) ===")
state = heaps.copy()
turn = 1  # 1 — первый игрок, 2 — второй игрок
step = 0
print(f"Начальная позиция: {tuple(state)}, XOR = {xor_all(state)}")

while any(h > 0 for h in state):
    step += 1
    idx, take, is_opt = optimal_move(state)
    state[idx] -= take
    move_type = "оптимальный XOR-ход" if is_opt else "вынужденный ход (XOR=0)"
    print(f"  Шаг {step:2d} | Игрок {turn} берёт {take} из кучки {idx + 1} ({move_type}) "
          f"-> {tuple(state)}, XOR = {xor_all(state)}")
    if all(h == 0 for h in state):
        winner = turn
        break
    turn = 2 if turn == 1 else 1

print(f"\nИтог симуляции: победил Игрок {winner} за {step} ходов!")
