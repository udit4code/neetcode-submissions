class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        min_jumps_needed = 0
        curr_end = 0
        farthest = 0
        for curr_idx in range(n - 1):
            farthest = max(farthest, curr_idx + nums[curr_idx])
            if curr_idx == curr_end:
                min_jumps_needed += 1
                curr_end = farthest
                if curr_end >= n - 1:
                    break
        return min_jumps_needed