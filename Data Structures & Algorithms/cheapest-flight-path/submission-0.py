import heapq as hq 

class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        graph = {u: [] for u in range(n)}
        for u, v, cost in flights:
            graph[u].append((v, cost))

        priority_queue = []
        hq.heappush(priority_queue, (0, src, 0))  # (curr_cost, curr_node, curr_level)
        # optional optimization: we can track min cost to a node at a given number of stops
        visited = { }

        while priority_queue:
            curr_cost, curr_node, curr_level = hq.heappop(priority_queue)
            # if destination reached
            if curr_node == dst:
                return curr_cost
            # If we already used up k stops, can't proceed
            if curr_level > k:
                continue
            for next_node, cost in graph[curr_node]:
                new_cost = curr_cost + cost
                # Only proceed if either this node at this level is unseen or we found a cheaper path to it
                if (next_node, curr_level) not in visited or new_cost < visited[(next_node, curr_level)]:
                    visited[(next_node, curr_level)] = new_cost
                    hq.heappush(priority_queue, (new_cost, next_node, curr_level + 1))

        return -1