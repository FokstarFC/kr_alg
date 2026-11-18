from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'C'],
    'C': ['A', 'B', 'D'],
    'D': ['C'],
    'E': ['F'],
    'F': ['E', 'G'],
    'G': ['F'],
    'H': [],
    'I': ['J', 'L'],
    'J': ['I', 'K'],
    'K': ['J', 'L'],
    'L': ['I', 'K']
}

def find_components(graph):
    visited = set()
    components = []
    for vertex in graph:
        if vertex not in visited:
            component = set()
            stack = [vertex]
            while stack:
                v = stack.pop()
                if v not in visited:
                    visited.add(v)
                    component.add(v)
                    for nb in graph[v]:
                        if nb not in visited:
                            stack.append(nb)
            components.append(component)
    return components

def is_bipartite_component(graph, start_vertex):
    color = {start_vertex: 0}
    queue = deque([start_vertex])
    while queue:
        v = queue.popleft()
        for nb in graph[v]:
            if nb not in color:
                color[nb] = 1 - color[v]
                queue.append(nb)
            elif color[nb] == color[v]:
                return False
    return True

comps = find_components(graph)
print("Найденные компоненты связности:", comps)
for i, comp in enumerate(comps, 1):
    start = list(comp)[0]
    res = is_bipartite_component(graph, start)
    status = "Двудольный" if res else "НЕ двудольный (содержит нечётный цикл)"
    print(f"Компонента {i} ({comp}): {status}")
