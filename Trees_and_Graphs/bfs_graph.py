from collections import deque

def bfs_graph(graph, start):
    visited = set([start])
    queue = deque([start])

    while queue:
        node = queue.popleft()
        print(node, end= " ")

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

graph = {
    1: [2, 3],
    2: [4],
    3: [],
    4: []
}

bfs_graph(graph,1) # 1 2 3 4