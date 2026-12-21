class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        n = len(nums)
        # Using Kadane's Algorithm
        curr_max = -sys.maxsize
        curr_min = sys.maxsize
        max_product = curr_max
        for idx in range(n):
            if idx == 0:
                curr_max = nums[idx]
                curr_min = nums[idx]
            else:
                old_curr_max = curr_max
                curr_max = max(nums[idx], curr_min * nums[idx], curr_max * nums[idx])
                curr_min = min(nums[idx], curr_min * nums[idx], old_curr_max * nums[idx])
            print(f"At idx {idx}, curr_max : {curr_max} curr_min : {curr_min}")
            max_product = max(max_product, curr_max)
        return max_product