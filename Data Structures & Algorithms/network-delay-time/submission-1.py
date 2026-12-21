import heapq as hq

class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, source: int) -> int:
        graph = {u : [ ] for u in range(1, n + 1, 1)}
        distance = {u : float('inf') for u in range(1, n + 1, 1)}
        for u, v, cost in times:
            graph[u].append((v, cost))
        distance[source] = 0
        priority_queue = [ ]
        hq.heappush(priority_queue, (distance[source], source))
        while priority_queue:
            curr_distance, curr_node = hq.heappop(priority_queue)
            for next_node, cost in graph[curr_node]:
                if distance[next_node] > curr_distance + cost:
                    distance[next_node] = curr_distance + cost
                    hq.heappush(priority_queue, (distance[next_node], next_node))
        # print(f"distance_map : {distance}")
        minimum_time = -float('inf')
        nodes_covered = 0
        for node in distance:
            if distance[node] != float('inf'):
                nodes_covered += 1
                minimum_time = max(minimum_time, distance[node])
        return minimum_time if nodes_covered == n else -1
        