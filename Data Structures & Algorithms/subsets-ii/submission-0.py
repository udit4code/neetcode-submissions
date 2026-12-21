class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        result = [ ]
        def compute_subsets(curr_idx, subset_so_far):
            nonlocal nums
            if curr_idx >= len(nums):
                subset = [nums[idx] for idx in subset_so_far]
                result.append(subset)
                return
            else:
                # Case 1 : include nums[curr_idx]
                subset_so_far.append(curr_idx)
                compute_subsets(curr_idx + 1, subset_so_far)
                subset_so_far.pop(-1)
                # Now, that we have entered one instance of nums[curr_idx] -> skip other matching instances 
                while curr_idx + 1 < len(nums) and nums[curr_idx + 1] == nums[curr_idx]:
                    curr_idx += 1
                # Case 2 : Exclude nums[curr_idx]
                compute_subsets(curr_idx + 1, subset_so_far)
        compute_subsets(0, [ ])
        return result