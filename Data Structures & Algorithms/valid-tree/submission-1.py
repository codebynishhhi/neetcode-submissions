class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        # 1. check number of edges
        if len(edges) != n - 1:
            return False
        
        # 2. build the adjacency graph 
        graph = [[] for _ in range(n)]

        # 3. create the u, v connections in adjacency graph 
        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)

        # 4. visited set to track already visited nodes
        visited = set()

        # 5. dfs function to recursively check
        def dfs(node, parent):

            # mark node as visited
            visited.add(node)

            # check neighbours
            for neighbour in graph[node]:
                if neighbour == parent:
                    continue

                if neighbour in visited:
                    return False

                if not dfs(neighbour, node):
                    return False

            return True

        # start from node 0
        if dfs(0, -1) == False:
            return False
        if len(visited) != n:
            return False
        
        return True


        

# class Solution:
#     def validTree(self, n: int, edges: List[List[int]]) -> bool:

#         # 1. Check the number of edges
#         if len(edges) != n - 1:
#             return False

#         # 2. Build the adjacency list
#         graph = [[] for _ in range(n)]

#         for u, v in edges:
#             graph[u].append(v)
#             graph[v].append(u)

#         # 3. Create visited set
#         visited = set()

#         # 4. DFS function
#         def dfs(node, parent):
#             visited.add(node)

#             for neighbor in graph[node]:

#                 if neighbor == parent:
#                     continue

#                 if neighbor in visited:
#                     return False

#                 if not dfs(neighbor, node):
#                     return False

#             return True

#         # 5. Start DFS from node 0
#         if dfs(0, -1) == False:
#             return False

#         # 6. Check connectivity
#         if len(visited) != n:
#             return False
#         return True