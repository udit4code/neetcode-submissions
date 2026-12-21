class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 1:
            return nums[0]
        running_sum = 0
        w_start = 0
        w_end = 0
        max_subarray_sum = -sys.maxsize
        n = len(nums)
        while w_end < n:
            if running_sum + nums[w_end] > nums[w_end]:
                running_sum = running_sum + nums[w_end]
                w_end += 1
            else:
                print(f"{nums[w_start : w_end]} with sum {running_sum}")
                running_sum = nums[w_end]
                w_start = w_end
                w_end += 1
            max_subarray_sum = max(max_subarray_sum, running_sum)
        if running_sum > max_subarray_sum:
            max_subarray_sum = running_sum
        return max_subarray_sum
        