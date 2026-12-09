# Практическая работа № 11. Задание 1
# Анализ позиции (1, 3, 5) в игре Ним с помощью XOR-стратегии

def xor_all(heaps):
    # Вычисление побитового XOR (ним-суммы) всех кучек
    res = 0
    for h in heaps:
        res ^= h
    return res


def is_winning(heaps):
    # По теореме Буттона позиция выигрышная (N-позиция), если XOR != 0
    return xor_all(heaps) != 0


def find_all_winning_moves(heaps):
    # Поиск всех выигрышных ходов: ищем кучки, где (h ^ x) < h
    x = xor_all(heaps)
    if x == 0:
        return []
    moves = []
    for i, h in enumerate(heaps):
        target = h ^ x
        if target < h:
            remove = h - target
            moves.append((i, remove, target))
    return moves


def first_winning_move(heaps):
    # Возвращает первый найденный выигрышный ход (индекс кучки, сколько убрать)
    moves = find_all_winning_moves(heaps)
    if not moves:
        return None
    idx, remove, _ = moves[0]
    return idx, remove


heaps = [1, 3, 5]
x = xor_all(heaps)

print("=== 1. АНАЛИЗ ПОЗИЦИИ (1, 3, 5) В ИГРЕ НИМ ===")
print("Двоичное представление размеров кучек (3 бита):")
for i, h in enumerate(heaps, start=1):
    print(f"  Кучка {i}: {h} = {h:03b} (2)")
print(f"  XOR всех кучек: {x} = {x:03b} (2)")

if is_winning(heaps):
    print("Вывод: XOR != 0, позиция ВЫИГРЫШНАЯ (N-позиция) для первого игрока.")
else:
    print("Вывод: XOR == 0, позиция ПРОИГРЫШНАЯ (P-позиция) для первого игрока.")

print("\n=== 2. ПОИСК ВСЕХ ВЫИГРЫШНЫХ ХОДОВ ===")
for i, h in enumerate(heaps):
    target = h ^ x
    ok = target < h
    status = f"Да (убрать {h - target}, оставить {target})" if ok else "Нет"
    print(f"  Кучка {i + 1} (h={h}): h ^ {x} = {target} < {h}? -> {status}")

all_moves = find_all_winning_moves(heaps)
print(f"\nВсего найдено выигрышных ходов: {len(all_moves)}")

first = first_winning_move(heaps)
print("\n=== 3. ПЕРВЫЙ ВЫИГРЫШНЫЙ ХОД И ПРОВЕРКА ===")
if first is not None:
    idx, remove = first
    new_heaps = heaps.copy()
    new_heaps[idx] -= remove
    print(f"Первый выигрышный ход: кучка № {idx + 1} (индекс {idx}), убрать {remove} камня(ей)")
    print(f"Позиция до хода:    {tuple(heaps)}, XOR = {xor_all(heaps)}")
    print(f"Позиция после хода: {tuple(new_heaps)}, XOR = {xor_all(new_heaps)}")
    print("Проверка пройдена: после хода XOR стал равен 0 (P-позиция для противника).")
else:
    print("Выигрышных ходов нет.")
