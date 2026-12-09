# Практическая работа № 14. Задание 1
# Анализ четырёх типов аукционов, свойства аукциона Викри и теорема об эквивалентности доходов

import random


def english_auction(valuations):
    # Открытый аукцион с повышением цены: побеждает максимальная оценка,
    # цена останавливается на уровне второй по величине оценки
    ordered = sorted(valuations.items(), key=lambda x: -x[1])
    winner, top_v = ordered[0]
    price = ordered[1][1]
    return winner, price, top_v - price


def dutch_auction(valuations, start_price=200, step=25, strategic=False):
    # Открытый аукцион с понижением цены с заданным шагом
    n = len(valuations)
    # При стратегической игре (SIPV, равномерное распр.) порог готовности b_i = (n-1)/n * v_i
    thresholds = {k: (v * (n - 1) / n if strategic else v) for k, v in valuations.items()}
    price = start_price
    while price >= 0:
        buyers = [p for p, th in thresholds.items() if th >= price]
        if buyers:
            winner = max(buyers, key=lambda p: thresholds[p])
            return winner, price, valuations[winner] - price
        price -= step
    return None, 0, 0


def first_price_sealed_bid(valuations, strategic=False):
    # Закрытый аукцион первой цены
    n = len(valuations)
    bids = {k: (v * (n - 1) / n if strategic else v) for k, v in valuations.items()}
    ordered = sorted(bids.items(), key=lambda x: -x[1])
    winner, price = ordered[0]
    return winner, price, valuations[winner] - price


def vickrey_auction(valuations, bids=None):
    # Аукцион Викри (закрытый второй цены): побеждает макс. ставка, платит 2-ю ставку
    if bids is None:
        bids = valuations
    ordered = sorted(bids.items(), key=lambda x: -x[1])
    winner, _ = ordered[0]
    price = ordered[1][1]
    surplus = valuations[winner] - price
    return winner, price, surplus


valuations = {'A': 120, 'B': 150, 'C': 90, 'D': 175}

print("=== 1. АНАЛИЗ ЧЕТЫРЁХ ТИПОВ АУКЦИОНОВ (ОЦЕНКИ: A=120, B=150, C=90, D=175) ===")
w, p, s = english_auction(valuations)
print(f"  1) Английский аукцион:               Победитель = {w}, Цена = {p} тыс. руб., Излишек = {s} тыс. руб.")

w, p, s = dutch_auction(valuations, start_price=200, step=25, strategic=False)
print(f"  2) Голландский (шаг 25, по оценке):  Победитель = {w}, Цена = {p} тыс. руб., Излишек = {s} тыс. руб.")
w2, p2, s2 = dutch_auction(valuations, start_price=200, step=25, strategic=True)
print(f"     Голландский (шаг 25, стратег.):   Победитель = {w2}, Цена = {p2} тыс. руб., Излишек = {s2} тыс. руб.")

w, p, s = first_price_sealed_bid(valuations, strategic=False)
print(f"  3) Закрытый 1-й цены (правдиво):     Победитель = {w}, Цена = {p} тыс. руб., Излишек = {s} тыс. руб.")
w2, p2, s2 = first_price_sealed_bid(valuations, strategic=True)
print(f"     Закрытый 1-й цены (SIPV 3/4*v):   Победитель = {w2}, Цена = {p2:.2f} тыс. руб., Излишек = {s2:.2f} тыс. руб.")

w, p, s = vickrey_auction(valuations)
print(f"  4) Аукцион Викри (2-й цены):         Победитель = {w}, Цена = {p} тыс. руб., Излишек = {s} тыс. руб.")

print("\n=== 2. АНАЛИЗ СТРАТЕГИИ ИГРОКА B (v_B = 150) В АУКЦИОНЕ ВИКРИ ===")
# Случай 1: B объявляет правдивую ставку 150
w1, p1, _ = vickrey_auction(valuations, {'A': 120, 'B': 150, 'C': 90, 'D': 175})
surplus_b_truth = (valuations['B'] - p1) if w1 == 'B' else 0
print(f"  Ставка B = 150 (правдиво): победитель = {w1}, цена = {p1}, излишек B = {surplus_b_truth} (>= 0)")

# Случай 2: B завышает ставку до 200
w2, p2, _ = vickrey_auction(valuations, {'A': 120, 'B': 200, 'C': 90, 'D': 175})
surplus_b_over = (valuations['B'] - p2) if w2 == 'B' else 0
print(f"  Ставка B = 200 (завышена): победитель = {w2}, цена = {p2}, излишек B = {surplus_b_over} (УБЫТОК!)")
print("  Общее свойство: при b_B = v_B = 150 для любой макс. ставки других p:")
print("    если p < 150 -> B побеждает с излишком 150 - p > 0;")
print("    если p >= 150 -> B проигрывает с излишком 0. Значит излишек всегда >= 0.")

print("\n=== 3. ПРОВЕРКА ТЕОРЕМЫ ОБ ЭКВИВАЛЕНТНОСТИ ДОХОДОВ (SIPV, U[0, 200], n=4) ===")
n = 4
V_max = 200.0
# Теоретический ожидаемый доход продавца для всех 4 типов аукционов:
# Викри / Английский: E[V_(n-1)] = (n - 1) / (n + 1) * V_max
# Закрытый 1-й / Голландский: E[(n-1)/n * V_(n)] = ((n-1)/n) * (n/(n+1)) * V_max = (n-1)/(n+1) * V_max
theo_rev = (n - 1) / (n + 1) * V_max
print(f"  Теоретический ожидаемый доход продавца: (n-1)/(n+1) * V = 3/5 * 200 = {theo_rev:.2f} тыс. руб.")

# Симуляция Монте-Карло для численной проверки
random.seed(42)
trials = 100000
rev_english = 0.0
rev_vickrey = 0.0
rev_first = 0.0
rev_dutch = 0.0

for _ in range(trials):
    vals = sorted([random.uniform(0, V_max) for _ in range(n)], reverse=True)
    # Английский и Викри приносят 2-ю по величине оценку
    rev_english += vals[1]
    rev_vickrey += vals[1]
    # Закрытый 1-й и непрерывный Голландский: ставка b(v) = (n-1)/n * v от макс. оценки
    b_top = (n - 1) / n * vals[0]
    rev_first += b_top
    rev_dutch += b_top

print(f"  Симуляция Монте-Карло ({trials} аукционов):")
print(f"    Английский аукцион:     {rev_english / trials:.2f} тыс. руб.")
print(f"    Голландский (непрер.):  {rev_dutch / trials:.2f} тыс. руб.")
print(f"    Закрытый 1-й цены:      {rev_first / trials:.2f} тыс. руб.")
print(f"    Аукцион Викри:          {rev_vickrey / trials:.2f} тыс. руб.")
print("  Вывод: ожидаемые доходы продавца во всех четырёх типах аукционов совпадают (~120.0 тыс. руб.).")
