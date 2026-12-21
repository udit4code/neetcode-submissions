class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = [ ]
        def generate_combinations(curr_idx, combination_so_far, remaining):
            if curr_idx >= len(nums):
                if remaining == 0:
                    result.append(list(combination_so_far))
                return 
            else:
                # case 1 : Either include nums[curr_idx]
                if remaining - nums[curr_idx] >= 0:
                    # Note : We can infinite occurrences of nums[curr_idx] in the combination -> That's why, we recurse again on curr_idx on inclusion
                    combination_so_far.append(nums[curr_idx])
                    generate_combinations(curr_idx, combination_so_far, remaining - nums[curr_idx])
                    combination_so_far.pop(-1)
                # case 2 : Or, exclude nums[curr_idx]
                generate_combinations(curr_idx + 1, combination_so_far, remaining)
        generate_combinations(0, [ ], target)
        return result