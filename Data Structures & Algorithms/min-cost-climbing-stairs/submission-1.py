class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        cache = { }
        def compute(u):
            nonlocal cost, n
            if u == 1:
                return 0
            if u == 0:
                return 0
            if u not in cache.keys():
                from_prev = compute(u - 1) + cost[u - 1]
                from_prev_of_prev = compute(u - 2) + cost[u - 2]
                cache[u] = min(from_prev, from_prev_of_prev)
            return cache[u]
        return compute(n)
        