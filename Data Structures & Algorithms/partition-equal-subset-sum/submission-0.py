class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        n = len(nums)
        total = sum(nums)
        if total % 2 == 1:
            return False
        target = total // 2

        def check_if_possible(curr_idx, remaining):
            nonlocal nums
            if curr_idx >= len(nums):
                if remaining == 0:
                    return True
                return False
            if remaining == 0:
                return True
            if remaining < 0:
                return False
            # case_1 : Either we include nums[curr_idx]
            case_1 = check_if_possible(curr_idx + 1, remaining - nums[curr_idx])
            if case_1:
                return True
            # case_2 : Or, we exclude nums[curr_idx]
            case_2 = check_if_possible(curr_idx + 1, remaining)
            if case_2:
                return True
            return False
        return check_if_possible(0, target)