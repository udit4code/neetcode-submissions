class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        def find_ways(idx, remaining):
            nonlocal nums
            if idx >= len(nums):
                # if we are exhausted with nums , with nothing to do -> Then, we have found a valid arrangement
                if remaining == 0:
                    return 1
                return 0 
            # Either, subtract nums[idx] from target
            case_1 = find_ways(idx + 1, remaining - nums[idx])
            # Or, add nums[idx] to target
            case_2 = find_ways(idx + 1, remaining + nums[idx])
            return case_1 + case_2
        return find_ways(0, target)