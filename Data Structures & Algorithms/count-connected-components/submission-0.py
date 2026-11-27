class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        if len(edges) <= 0:
            return -1
        
        # 1. Building the adjacency list
        graph = [[] for _ in range(n)]

        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        # 2. a visted set to track new components
        visited = set()

        # 3. dfs function to explore the new node
        def dfs(node):
            visited.add(node)

            for neighbour in graph[node]:
                if neighbour not in visited:
                    dfs(neighbour)   


               
        components = 0

        for node in range(n):
            if node not in visited:
                components += 1
                dfs(node)

        return components


