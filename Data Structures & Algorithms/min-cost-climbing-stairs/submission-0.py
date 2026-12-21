class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        def compute(u):
            nonlocal cost
            if u == 1:
                return 0
            if u == 0:
                return 0
            from_prev = compute(u - 1) + cost[u - 1]
            from_prev_of_prev = compute(u - 2) + cost[u - 2]
            return min(from_prev, from_prev_of_prev)
        return compute(n)
        