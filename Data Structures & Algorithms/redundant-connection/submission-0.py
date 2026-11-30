class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges)

        # parent initialization for each node - [0,1,2...n]
        parent = list(range(n+1))

        # size initialization for each group
        size = [1] * (n+1)

        # funtion to find the root
        def find(x):
            # if x is not the root then find the parent of x
            if parent[x] != x:
                parent[x] = find(parent[x])
            
            return parent[x]

        # union to for groups of set
        def union(a, b):
            rootA = find(a)
            rootB = find(b)

            # cycle detected
            if rootA == rootB:
                return False

            # Merge smaller group into larger group & make rootA the leader
            if size[rootA] < size[rootB]:
                rootA, rootB = rootB, rootA

            parent[rootB] = rootA
            size[rootA] += size[rootB]
            return True

        for u,v in edges:
            if not union(u,v):
                return [u,v]
            
        return []

            

             
