class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        results = [ ]
        def compute_subsets(curr_idx, subset_so_far):
            nonlocal nums
            if curr_idx >= len(nums):
                subset = [nums[idx] for idx in subset_so_far]
                results.append(subset)
                return
            else:
                # Two choics : Either include nums[curr_idx] in subset or exclude
                # Case 1 : include
                subset_so_far.append(curr_idx)
                compute_subsets(curr_idx + 1, subset_so_far)
                subset_so_far.pop(-1)
                # Case 2 : exclude
                compute_subsets(curr_idx + 1, subset_so_far)
        compute_subsets(0, [ ])
        return results

