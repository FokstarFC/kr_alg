import random

def barabasi_albert_simulation(m0=3, N=1000, m=2):
    degrees = {i: m0 - 1 for i in range(m0)}
    edges_list = []
    
    for i in range(m0):
        for j in range(i + 1, m0):
            edges_list.append(i)
            edges_list.append(j)
            
    for new_node in range(m0, m0 + N):
        targets = set()
        while len(targets) < m:
            chosen = random.choice(edges_list)
            targets.add(chosen)
            
        degrees[new_node] = m
        for t in targets:
            degrees[t] += 1
            edges_list.append(new_node)
            edges_list.append(t)
            
    sorted_hubs = sorted(degrees.items(), key=lambda x: x[1], reverse=True)
    return sorted_hubs[:5]

top_5_hubs = barabasi_albert_simulation()
print("Топ-5 крупнейших узлов-концентраторов (хабов):")
for node, degree in top_5_hubs:
    print(f"Узел ID {node}: степень (количество связей) = {degree}")
