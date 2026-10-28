from collections import deque

graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['E', 'F'],
    'D': ['G'],
    'E': ['G', 'H'],
    'F': ['G'],
    'G': ['H'],
    'H': []
}

def topological_sort(graph):
    visited = set()
    result = []
    
    def dfs(v):
        visited.add(v)
        for nb in graph.get(v, []):
            if nb not in visited:
                dfs(nb)
        result.append(v)
        
    for v in graph:
        if v not in visited:
            dfs(v)
            
    return result[::-1]

def shortest_path_bfs(graph, start, goal):
    queue = deque([start])
    parent = {start: None}
    
    while queue:
        current = queue.popleft()
        if current == goal:
            break
        for nb in graph[current]:
            if nb not in parent:
                parent[nb] = current
                queue.append(nb)
                
    path = []
    curr = goal
    while curr is not None:
        path.append(curr)
        curr = parent.get(curr)
    path.reverse()
    
    return path, len(path) - 1

print("Топологический порядок:", topological_sort(graph))
path, length = shortest_path_bfs(graph, 'A', 'H')
print(f"Кратчайший путь A -> H: {' -> '.join(path)}")
print(f"Длина пути (в рёбрах): {length}")
