class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:

        # to track if new node has been visited or not
        visited = set()

        # min heap to return the smallest time 
        # heap will contain (time, node), initialize with (0,k), 0s and k is start mentioned in que
        min_h = [(0,k)]

        # var to track minimum tme & return it
        min_time = 0

        # create adjacemcy graph to create node -> neighbours mapping,
        graph = [[] for _ in range(n+1)]
        for u, v, w in times:
            graph[u].append([v,w])

        # while my heap has nodes to explore 
        while min_h:
            
            # extract curr_time & curr_node from heap
            curr_time, curr_node = heapq.heappop(min_h)

            # if my curr node is in visited continue the explore neighbours operation
            if curr_node in visited:
                continue

            # if curr_node not in visited - new node found add to visited & explore neighbours
            visited.add(curr_node)

            # as soo as new node added to visited update min_time with curr_node's time
            min_time = curr_time

            # now explore neighbours using adjacency graph
            for neighbours, time in graph[curr_node]:
                if neighbours not in visited:
                    new_time = min_time + time
                    heapq.heappush(min_h, (new_time, neighbours))

        return min_time if len(visited) == n else -1


