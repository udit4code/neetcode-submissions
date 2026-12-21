class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # This is an example of Unbounded Knapsack : We do not have restrictions on the number of items we can pick up for a given type.
        n = len(coins)
        cache = { }
        def compute_combination_count(curr_idx, target):
            # Returns the number of distinct combinations out of nums[0 to curr_idx] that sum up to target
            nonlocal n, coins, cache
            # Base case:
            if curr_idx == n - 1: # if we have reached our last coin, then there is only 1 way if it divides our target else 0
                if target % coins[curr_idx] == 0:
                    return 1
                return 0
    
            if (curr_idx, target) not in cache:
                # Either we pick up coins[curr_idx] or we do not pick up
                # We do not pick up
                case_1 = compute_combination_count(curr_idx + 1, target)
                # We do pick up if possible
                case_2 = 0
                if target - coins[curr_idx] >= 0:
                    case_2 = compute_combination_count(curr_idx, target - coins[curr_idx])
                cache[(curr_idx, target)] = case_1 + case_2
            return cache[(curr_idx, target)]

        result = compute_combination_count(0, amount)
        return result