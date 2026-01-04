def dfs_graph(graph, start):
    visited = set()

    def dfs(node):
        if node in visited:
            return
        visited.add(node)
        print(node, end=" ")
        for neighbor in graph[node]:
            dfs(neighbor)
    dfs(start)

graph = {
    1: [2, 3],
    2: [4],
    3: [],
    4: []
}

dfs_graph(graph, 1) # 1 2 4 3