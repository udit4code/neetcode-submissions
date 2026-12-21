class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        # Time Complexity : With Plain vanilla recursion, time complexity = O(2^n) 
        # f(i, t) = f(i + 1, t - nums[i]) or f(i + 1, t) 
        # There is repeated subproblem -> So, why not leverage memoization ?
        # With Memoization, no of unique subproblems = O(n x t) and in each state we do O(1) work
        # Time Complexity : O(n x t)
        n = len(nums)
        total = sum(nums)
        if total % 2 == 1:
            return False
        target = total // 2
        cache = { }
        def check_if_possible(curr_idx, remaining):
            nonlocal nums, cache
            if curr_idx >= len(nums):
                if remaining == 0:
                    return True
                return False
            if remaining == 0:
                return True
            if remaining < 0:
                return False
            if(curr_idx, remaining) not in cache:
                # case_1 : Either we include nums[curr_idx]
                case_1 = check_if_possible(curr_idx + 1, remaining - nums[curr_idx])
                if case_1:
                    cache[(curr_idx, remaining)] = True
                    return True
                # case_2 : Or, we exclude nums[curr_idx]
                case_2 = check_if_possible(curr_idx + 1, remaining)
                if case_2:
                    cache[(curr_idx, remaining)] = True 
                    return True
                cache[(curr_idx, remaining)] =  False
            return cache[(curr_idx, remaining)] 
        return check_if_possible(0, target)