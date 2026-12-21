class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        cache = { }
        def get_max_amount(curr_idx):
            nonlocal nums, n, cache
            if curr_idx < 0:
                return 0
            if (curr_idx) not in cache:
                # Case 1 : Either rob the curr_idx house. In this case, we can't rob curr_idx - 1
                case_1 = nums[curr_idx] + get_max_amount(curr_idx - 2)
                # Case 2 : Or, do not rob the curr_idx house. In this case, we can rob curr_idx - 1
                case_2 = 0 + get_max_amount(curr_idx - 1)
                cache[curr_idx] = max(case_1, case_2)
            return cache[curr_idx]
        return get_max_amount(n - 1)