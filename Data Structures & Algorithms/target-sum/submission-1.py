class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        # With Vanilla Recursion, Time Complexity : O(2 ^ n), where n = length of nums -> each nums[idx] has 2 choices - either + or -
        # There are repeated subproblems -> We can memoize
        # After memoization, no of unique subproblems = O(n x t) , where t is target
        # In each subproblem, we do O(1) work. So, Time Complexity = O(n x t)
        cache = { }
        def find_ways(idx, remaining):
            nonlocal nums, cache
            if idx >= len(nums):
                # if we are exhausted with nums , with nothing to do -> Then, we have found a valid arrangement
                if remaining == 0:
                    return 1
                return 0 
            if (idx, remaining) not in cache:
                # Either, subtract nums[idx] from target
                case_1 = find_ways(idx + 1, remaining - nums[idx])
                # Or, add nums[idx] to target
                case_2 = find_ways(idx + 1, remaining + nums[idx])
                cache[(idx, remaining)] = case_1 + case_2
            return cache[(idx, remaining)]
        return find_ways(0, target)