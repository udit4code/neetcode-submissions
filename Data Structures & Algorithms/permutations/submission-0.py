class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = [ ]
        def generate_permutations(curr_idx, curr_config):
            nonlocal nums
            if curr_idx >= len(nums):
                result.append(list(curr_config))
                return
            else:
                for jdx in range(curr_idx, len(nums), 1):
                    if jdx != curr_idx:
                        curr_config[jdx], curr_config[curr_idx] = curr_config[curr_idx], curr_config[jdx]
                    generate_permutations(curr_idx + 1, curr_config)
                    if jdx != curr_idx: # backtrack and restore 
                        curr_config[jdx], curr_config[curr_idx] = curr_config[curr_idx], curr_config[jdx]
        curr_config = nums.copy() # Create a copy 
        generate_permutations(0, curr_config)
        return result