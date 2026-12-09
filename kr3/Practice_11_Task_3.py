# Практическая работа № 11. Задание 3
# Обычный Ним и Misere Nim для позиции (7, 7, 7) и тестовых позиций

def xor_all(heaps):
    res = 0
    for h in heaps:
        res ^= h
    return res


def normal_nim_analysis(heaps):
    # Обычный Ним (Normal play): выигрывает взявший последний камень
    x = xor_all(heaps)
    if x == 0:
        return "Второй", []
    moves = []
    for i, h in enumerate(heaps):
        target = h ^ x
        if target < h:
            moves.append((i, h - target, target))
    return "Первый", moves


def misere_nim_winner(heaps):
    # Misere Nim: проигрывает тот, кто берёт последний камень
    non_empty = [h for h in heaps if h > 0]
    if not non_empty:
        # Нет камней — ходящий игрок уже выиграл (предыдущий взял последний)
        return "Первый"
    if all(h == 1 for h in non_empty):
        # Все непустые кучки размера 1: чётное число кучек -> выигрывает Первый, нечётное -> Второй
        return "Первый" if len(non_empty) % 2 == 0 else "Второй"
    # Есть хотя бы одна кучка размера > 1: работает обычное правило XOR
    return "Первый" if xor_all(non_empty) != 0 else "Второй"


def misere_winning_move(heaps):
    # Находит выигрышный ход в Misere Nim (если позиция выигрышная для первого)
    if misere_nim_winner(heaps) != "Первый":
        return None
    non_empty = [h for h in heaps if h > 0]
    if all(h == 1 for h in non_empty):
        # Берём 1 камень из любой непустой кучки (оставляем нечётное число единиц)
        for i, h in enumerate(heaps):
            if h == 1:
                return i, 1
    # Считаем кучки размера > 1
    big_indices = [i for i, h in enumerate(heaps) if h > 1]
    if len(big_indices) == 1:
        # Особый переход в эндшпиль Misere: оставляем нечётное число кучек размера 1
        idx = big_indices[0]
        ones_count = sum(1 for h in heaps if h == 1)
        target = 0 if ones_count % 2 == 1 else 1
        return idx, heaps[idx] - target
    # Иначе делаем обычный XOR-ход
    x = xor_all(heaps)
    for i, h in enumerate(heaps):
        target = h ^ x
        if target < h:
            return i, h - target
    return None


pos = [7, 7, 7]
print("=== 1. АНАЛИЗ ПОЗИЦИИ (7, 7, 7) В ОБЫЧНОМ НИМЕ (NORMAL PLAY) ===")
winner_norm, moves_norm = normal_nim_analysis(pos)
print(f"Позиция: {tuple(pos)}, XOR = 7 ^ 7 ^ 7 = {xor_all(pos)} ({xor_all(pos):03b} в двоичной)")
print(f"Победитель в обычном Ниме: {winner_norm} игрок")
print("Возможные выигрышные ходы:")
for idx, take, target in moves_norm:
    new_pos = pos.copy()
    new_pos[idx] = target
    print(f"  Убрать {take} камней из кучки {idx + 1} -> {tuple(new_pos)} (XOR = {xor_all(new_pos)})")

print("\n=== 2. АНАЛИЗ ПОЗИЦИИ (7, 7, 7) В MISERE NIM ===")
winner_mis = misere_nim_winner(pos)
move_mis = misere_winning_move(pos)
print(f"Есть кучки размера > 1 -> действует обычное XOR-правило (XOR = {xor_all(pos)} != 0).")
print(f"Победитель в Misere Nim: {winner_mis} игрок")
if move_mis:
    idx, take = move_mis
    new_pos = pos.copy()
    new_pos[idx] -= take
    print(f"Первый ход по стратегии: убрать {take} из кучки {idx + 1} -> {tuple(new_pos)}")
    print("Далее поддерживать XOR = 0, пока не останется одна кучка > 1,")
    print("после чего оставить противнику нечётное количество кучек размера 1.")

print("\n=== 3. ПРОВЕРКА ФУНКЦИИ misere_nim_winner НА ТЕСТОВЫХ ПОЗИЦИЯХ ===")
test_positions = [
    (1, 1, 1),
    (1, 1),
    (2, 2),
    (3, 4, 5),
    (1, 2, 3),
    (7, 7, 7)
]
for p in test_positions:
    x = xor_all(p)
    all_ones = all(h == 1 for h in p if h > 0)
    rule = "все кучки = 1 (чётность)" if all_ones else "есть кучка > 1 (XOR)"
    print(f"  Позиция {str(p):11s} | XOR = {x} | правило: {rule:25s} -> Победитель: {misere_nim_winner(p)}")
