class Solution:
    def combinationSum2(self, nums: List[int], target: int) -> List[List[int]]:
        # Time Complexity : O(2^n)
        result = [ ]
        nums = sorted(nums)
        def generate_combinations(curr_idx, combination_so_far, remaining):
            if curr_idx >= len(nums):
                if remaining == 0:
                    result.append(list(combination_so_far))
                return 
            else:
                # case 1 : Either include nums[curr_idx]
                if remaining - nums[curr_idx] >= 0:
                    # Note : We can have at most 1 occurrence of nums[curr_idx] in the combination -> That's why, we recurse on curr_idx + 1 on inclusion
                    combination_so_far.append(nums[curr_idx])
                    generate_combinations(curr_idx + 1, combination_so_far, remaining - nums[curr_idx])
                    combination_so_far.pop(-1)
                # case 2 : Or, exclude nums[curr_idx]
                while curr_idx + 1 < len(nums) and nums[curr_idx] == nums[curr_idx + 1]:
                    curr_idx += 1
                generate_combinations(curr_idx + 1, combination_so_far, remaining)
        generate_combinations(0, [ ], target)
        return result