# Практическая работа № 8. Задание 2
# Проектирование сети железных дорог между 11 городами России (алгоритм Краскала)

cities = [
    'SPb', 'Moscow', 'NNovgorod', 'Kazan',
    'Samara', 'Ufa', 'Ekaterinburg', 'Tyumen',
    'Rostov', 'Volgograd', 'Krasnodar'
]

# Рёбра графа (город 1, город 2, расстояние в км)
edges = [
    ('SPb', 'Moscow', 650),
    ('SPb', 'NNovgorod', 1200),
    ('Moscow', 'NNovgorod', 400),
    ('Moscow', 'Kazan', 800),
    ('Moscow', 'Rostov', 1100),
    ('NNovgorod', 'Kazan', 400),
    ('Kazan', 'Samara', 450),
    ('Kazan', 'Ufa', 500),
    ('Samara', 'Ufa', 450),
    ('Ufa', 'Ekaterinburg', 550),
    ('Ekaterinburg', 'Tyumen', 350),
    ('Rostov', 'Krasnodar', 250),
    ('Rostov', 'Volgograd', 400),
    ('Volgograd', 'Samara', 850),
    ('Rostov', 'Samara', 900)
]

# Система непересекающихся множеств (DSU)
parent = {c: c for c in cities}

def find(u):
    if parent[u] == u:
        return u
    parent[u] = find(parent[u])
    return parent[u]

def union(u, v):
    ru, rv = find(u), find(v)
    if ru != rv:
        parent[ru] = rv
        return True
    return False

# 1. Построение минимального остовного дерева алгоритмом Краскала
mst_edges = []
total_length = 0

for u, v, w in sorted(edges, key=lambda x: x[2]):
    if union(u, v):
        mst_edges.append((u, v, w))
        total_length += w

print("=== 1. МИНИМАЛЬНАЯ СЕТЬ ЖЕЛЕЗНЫХ ДОРОГ (MST) ===")
print(f"Всего городов: {len(cities)}, рёбер в остове: {len(mst_edges)}")
print("Выбранные пути:")
for u, v, w in mst_edges:
    print(f"  {u} - {v}: {w} км")
print(f"Общая минимальная длина сети: {total_length} км")

# 2. Определение центральных городов (по числу связей в MST)
degrees = {c: 0 for c in cities}
for u, v, w in mst_edges:
    degrees[u] += 1
    degrees[v] += 1

sorted_degrees = sorted(degrees.items(), key=lambda x: x[1], reverse=True)
print("\n=== 2. СТЕПЕНИ ГОРОДОВ В ОСТОВНОМ ДЕРЕВЕ ===")
for city, deg in sorted_degrees:
    print(f"  {city}: {deg} соединений")

max_deg = sorted_degrees[0][1]
central_cities = [c for c, d in sorted_degrees if d == max_deg]
print(f"Наиболее «центральный» город сети: {', '.join(central_cities)} (степень {max_deg}).")

# 3. Анализ появления новой дороги Москва - Казань длиной 500 км
print("\n=== 3. АНАЛИЗ ПОЯВЛЕНИЯ НОВОЙ ДОРОГИ МОСКВА - КАЗАНЬ (500 км) ===")
print("В текущем дереве Москва и Казань уже соединены через Нижний Новгород:")
print("  Москва -> Н. Новгород (400 км) и Н. Новгород -> Казань (400 км).")
print("Если добавить ребро Москва - Казань (500 км), образуется цикл:")
print("  Москва - Н. Новгород - Казань - Москва с весами рёбер 400, 400 и 500 км.")
print("По свойству циклов минимального остовного дерева, максимальное ребро в цикле (500 км > 400 км)")
print("НЕ может входить в MST. Поэтому новая дорога 500 км НЕ изменит структуру и суммарную длину остова.")
