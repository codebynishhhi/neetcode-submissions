class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # min_cost = 0
        # visited = set()
        # min_h = [(0,0)]
        # n = len(points)

        # graph = [[] for _ in range(n)]

        # for i in range(n):
        #     x1, y1 = points[i]

        #     for j in range(i+1, n):
        #         x2, y2 = points[j]

        #         cost = abs(x1 - x2) + abs(y1 - y2)

        #         graph[i].append((j, cost))
        #         graph[j].append((i, cost))
        
        # # iterate till all nodes are visited
        # while len(visited) < n:
        #     cost, node = heapq.heappop(min_h)

        #     if node in visited:
        #         continue

        #     visited.add(node)

        #     # add all nodes weight as they keep connecting
        #     min_cost += cost

        #     # explore neighbours - they have 2 field node & edge_cost
        #     for neighbour, edge_cost in graph[node]:
        #         if neighbour not in visited:
        #             heapq.heappush(min_h, (edge_cost, neighbour))
        # return min_cost


        min_cost = 0
        visited = set()
        min_h = [(0,0)]
        n = len(points)

        graph = [[] for _ in range(n)]

        for i in range(n):
            x1, y1 = points[i]
            for j in range(i+1, n):
                x2, y2 = points[j]

                cost = abs(x1-x2) + abs(y1-y2)
                

                graph[i].append((j, cost))
                graph[j].append((i, cost))
        
        while len(visited) < n:
            # pick up cost and node from heap
            cost, node = heapq.heappop(min_h)
            if node in visited:
                continue
            
            visited.add(node)
            min_cost += cost

            # explore neighbours
            for neighbour, edge_cost in graph[node]:
                if neighbour not in visited:
                    heapq.heappush(min_h, (edge_cost, neighbour))

        return min_cost

